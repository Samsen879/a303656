#!/usr/bin/env python3
"""Execute and fold a disjoint native j=10 packed/eight-gate batch."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
import os
from pathlib import Path
import resource
import runpy
import signal
import subprocess
import sys
from time import monotonic, sleep
from zipfile import ZipFile

DRIVER="f91038147bd12b4572702e46295c0fc56b6b30eb2748db94cd8c148fa0ec7d6a"
PRIOR="05697830e8bf1ee2c00f222c4a544f39fc024427ffda6a0d6a120e76e3287242"
WORKER_MIB=112
PARENT_MIB=40
FOLD_MIB=256
WORKER_DEADLINE=670

def load(a):
    assert sha256(a.driver.read_bytes()).hexdigest()==DRIVER
    assert sha256(a.prior.read_bytes()).hexdigest()==PRIOR
    k=runpy.run_path(str(a.driver))
    plan,source,budget=k["frozen"](a)
    prior=k["read_raw"](a.prior.read_bytes())
    completed={tuple(w["key"]) for w in prior["whole_windows"] if w["status"]=="excluded"}
    assert completed==set(k["KEYS"]) and len(completed)==8
    exact=k["read_raw"]((a.archive/"exact.json").read_bytes())
    control=[w for w in exact["controls"] if w["complete"]]
    assert len(control)==1 and control[0]["key"]==[1326817,17] and control[0]["gcd"]=="1"
    completed.add((1326817,17))
    jobs=[[],[]]
    charges=[40000,40000]
    def cost(w):
        return w["clips"]*(1850 if w["cover"]["modulus_bits"]>10000 else 1700)
    choices=sorted((w for w in exact["windows"] if w["terminal"]>0 and
                   w["key"][0]!=1 and tuple(w["key"]) not in completed),
                   key=lambda w:(cost(w),w["key"]))
    for w in choices:
        lane=min(range(2),key=lambda i:charges[i])
        if charges[lane]+cost(w)<=625000:
            jobs[lane].append(w)
            charges[lane]+=cost(w)
    plan.update(kind="disjoint j10 native packed and standard eight-gate batch",
                whole_windows=sorted(jobs[0]+jobs[1],key=lambda w:w["key"]),reference_only=[])
    selection=dict(prior_result_sha256=PRIOR,excluded_prior_keys=sorted(map(list,completed)),
                   plan_sha256=k["digest"](k["canonical"](plan)),
                   workers=[[[*w["key"],w["clips"]] for w in j] for j in jobs],
                   projected_ms=charges,worker_deadline_seconds=WORKER_DEADLINE,
                   worker_address_space_mib=WORKER_MIB,parent_address_space_mib=PARENT_MIB)
    return k,plan,source,budget,jobs,selection

def pin(a,k,plan,selection):
    for filename,value in (("plan.json",plan),("selection.json",selection)):
        assert (a.out/filename).read_bytes()==k["canonical"](value)

def worker(a,k,plan,source,budget,jobs,selection):
    pin(a,k,plan,selection)
    started=monotonic()
    wdir=a.out/f"worker-{a.lane}"
    wdir.mkdir(exist_ok=True)
    # There is at most one native child per worker at a time.
    k["native"].__globals__["AS_CAP"]=WORKER_MIB*1024**2
    helpers,inherited,g,products,blocks=k["native"](a,plan,source,budget)
    k["immutable"](wdir/"stocks.json",k["canonical"](blocks))
    actual={(r["s"],r["phase"]):r for r in g["windows"]}
    visits=0
    engine_seconds=[0.0,0.0]
    for row in jobs[a.lane]:
        key=tuple(row["key"])
        model=k["row_model"](g,inherited,actual[key],row,products)
        modulus=products[tuple(row["cover"]["blocks"])]
        for i in range(row["clips"]):
            if monotonic()-started>=WORKER_DEADLINE:
                break
            target=wdir/k["tag_name"]("whole",key,i)
            if a.resume and target.is_file():
                continue
            r,dt=k["calculate"](a,selection["plan_sha256"],row,i,"whole",
                                model,helpers,inherited,g,modulus)
            boxed=dict(receipt=r,sha256=k["digest"](k["canonical"](r)))
            k["immutable"](target,k["canonical"](boxed))
            visits+=1
            engine_seconds=[x+y for x,y in zip(engine_seconds,dt,strict=True)]
            if i==row["clips"]-1 or i%20==0:
                print("DUAL",a.lane,key,i,row["clips"],r["terminal"],boxed["sha256"],flush=True)
        if monotonic()-started>=WORKER_DEADLINE:
            break
    peak=[resource.getrusage(who).ru_maxrss for who in
          (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN)]
    print("METRICS",a.lane,visits,monotonic()-started,engine_seconds,peak,flush=True)
    k["immutable"](wdir/(f"metrics-resume-{os.getpid()}.json" if a.resume else "metrics.json"),k["canonical"](dict(clips=visits,
        worker_seconds=monotonic()-started,engine_seconds=engine_seconds,rss_kib=peak)))

def merge(a,k,plan,jobs,selection):
    # The paired coordinator has reaped both engines before merging.
    _,hard=resource.getrlimit(resource.RLIMIT_AS)
    fold_cap=FOLD_MIB*1024**2
    resource.setrlimit(resource.RLIMIT_AS,(fold_cap if hard<0 else min(hard,fold_cap),hard))
    pin(a,k,plan,selection)
    a.out.joinpath("spool").mkdir(exist_ok=True)
    for lane,rows in enumerate(jobs):
        d=a.out/f"worker-{lane}"
        expected={k["tag_name"]("whole",w["key"],i) for w in rows for i in range(w["clips"])}
        actual={f.name for f in d.glob("whole-*.json")}
        assert actual<=expected
        if (d/"stocks.json").is_file():
            k["immutable"](a.out/"stocks.json",(d/"stocks.json").read_bytes())
        for name in sorted(actual):
            f=a.out/"spool"/name
            if not f.exists():
                os.link(d/name,f)
            assert (d/name).read_bytes()==f.read_bytes()
    if (a.out/"stocks.json").is_file():
        k["fold"](a,plan)
    else:
        print("No completed worker initialization; every declared clip is open.",flush=True)

def paired(a,k,plan,jobs,selection):
    pin(a,k,plan,selection)
    clock=monotonic()
    current,hard=resource.getrlimit(resource.RLIMIT_AS)
    resource.setrlimit(resource.RLIMIT_AS,(PARENT_MIB*1024**2,hard))
    allowed=sorted(os.sched_getaffinity(0))
    assert len(allowed)>=2
    children=[]
    label="resume" if a.resume else "worker"
    with open(a.out/f"{label}-0.log","a" if a.resume else "x") as log0, open(a.out/f"{label}-1.log","a" if a.resume else "x") as log1:
        try:
            for i,log in enumerate((log0,log1)):
                command=[sys.executable,"-IB",__file__,"worker",*sys.argv[2:],"--lane",str(i)]
                proc=subprocess.Popen(["taskset","-c",str(allowed[i]),*command],
                                      stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
                children.append(proc)
            while any(p.poll() is None for p in children):
                if monotonic()-clock>=WORKER_DEADLINE+8:
                    break
                sleep(0.25)
        finally:
            for p in children:
                if p.poll() is None:
                    os.killpg(p.pid,signal.SIGTERM)
            for p in children:
                try:
                    p.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    os.killpg(p.pid,signal.SIGKILL)
                    p.wait()
    print("WORKER exits",[(i,p.returncode) for i,p in enumerate(children)],flush=True)
    merge(a,k,plan,jobs,selection)
    print("PAIRED_SECONDS",monotonic()-clock,flush=True)

def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("freeze","worker","paired","merge"))
    for n in ("driver","prior","archive","out"):
        p.add_argument("--"+n,type=Path,required=True)
    for n in ("native-source","packed-source","band-source","budget","antecedent"):
        p.add_argument("--"+n,type=Path)
    for n in ("legacy","packed","bands"):
        p.add_argument("--"+n)
    p.add_argument("--lane",type=int,choices=(0,1))
    p.add_argument("--resume",action="store_true")
    a=p.parse_args()
    if a.action=="worker":
        resource.setrlimit(resource.RLIMIT_AS,(WORKER_MIB*1024**2,)*2)
    k,plan,source,budget,jobs,selection=load(a)
    if a.action=="freeze":
        a.out.mkdir(exist_ok=True)
        for filename,value in (("plan.json",plan),("selection.json",selection)):
            k["immutable"](a.out/filename,k["canonical"](value))
        print(selection,flush=True)
    elif a.action=="worker":
        worker(a,k,plan,source,budget,jobs,selection)
    elif a.action=="paired":
        paired(a,k,plan,jobs,selection)
    else:
        merge(a,k,plan,jobs,selection)

if __name__=="__main__":
    main()

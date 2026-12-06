#!/usr/bin/env python3
"""Three predeclared j=10 signed windows with disjoint resumable spools."""
from argparse import ArgumentParser
from hashlib import sha256
from fcntl import LOCK_EX, LOCK_NB, flock
from pathlib import Path
import os
import resource
import runpy
import signal
import subprocess
import sys
from time import monotonic, sleep
from zipfile import ZipFile

DRIVER="c4b4a4d11b7a31dcb13ac1b17caa65e47a5d7118074c43c883dc8665749ede6f"
PUBLIC_DRIVER="f91038147bd12b4572702e46295c0fc56b6b30eb2748db94cd8c148fa0ec7d6a"
INITIAL="05697830e8bf1ee2c00f222c4a544f39fc024427ffda6a0d6a120e76e3287242"
ADVANCE="7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258"
KEYS=((769,1),(97,1),(97,17))
CLIPS=(266,395,395)
WORKER_MIB=112
PARENT_MIB=40
OFFLINE_MIB=256
STOP_JOB=938
STOP_CLIPS=930

def sha(path):
    return sha256(path.read_bytes()).hexdigest()

def context(a):
    assert sha(a.driver)==(PUBLIC_DRIVER if a.archive.is_dir() else DRIVER)
    assert (sha(a.initial),sha(a.advance))==(INITIAL,ADVANCE)
    d=runpy.run_path(str(a.driver))
    plan,source,budget=d["frozen"](a)
    if a.archive.is_dir():
        rank_raw=(a.archive/"exact.json").read_bytes()
    else:
        with ZipFile(a.archive) as z:
            rank_raw=z.read("exact.json")
    rank=d["read_raw"](rank_raw)
    old=d["read_raw"](a.initial.read_bytes())
    other=d["read_raw"](a.advance.read_bytes())
    prior=set()
    for result,count in ((old,8),(other,52)):
        assert result["phase"]==10 and result["whole_excluded"]==count
        keys={tuple(w["key"]) for w in result["whole_windows"]
              if w["status"]=="excluded" and w["gcd"]=="1" and w["missing"]==[]}
        assert len(keys)==count and not prior&keys
        prior.update(keys)
    control=[w for w in rank["controls"] if w["complete"]]
    assert len(control)==1 and control[0]["key"]==[1326817,17] and control[0]["gcd"]=="1"
    prior.add((1326817,17))
    assert len(prior)==61
    rows={tuple(w["key"]):w for w in rank["windows"]}
    assert len(rows)==74
    live=sorted(set(rows)-prior-set(KEYS))
    assert {k for k in live if rows[k]["terminal"]}=={(1,1),(1,17),(17,1),(17,17),(193,1)}
    assert [rows[k]["clips"] for k in KEYS]==list(CLIPS)
    assert not set(KEYS)&prior and all(rows[k]["terminal"]>0 for k in KEYS)
    plan.update(kind="j10 three light whole signed windows, direct packed and standard eight-gate",
                whole_windows=[rows[k] for k in KEYS],reference_only=[],
                excluded_antecedents=[INITIAL,ADVANCE],declared_jobs=[[0,1],[2]],
                worker_address_space_mib=WORKER_MIB,coordinator_address_space_mib=PARENT_MIB,
                job_stop_seconds=STOP_JOB,clip_start_stop_seconds=STOP_CLIPS)
    return d,plan,source,budget

def pin(a,d,plan):
    raw=d["canonical"](plan)
    assert (a.out/"plan.json").read_bytes()==raw
    return d["digest"](raw)

def limit_mib(n,hard=False):
    _,ceiling=resource.getrlimit(resource.RLIMIT_AS)
    soft=n*1024**2
    assert ceiling<0 or ceiling>=soft
    resource.setrlimit(resource.RLIMIT_AS,(soft,soft if hard else ceiling))

def worker(a,d,plan,source,budget):
    start=monotonic()
    plan_sha=pin(a,d,plan)
    spool=a.out/f"worker-{a.lane}"
    spool.mkdir(exist_ok=True)
    d["native"].__globals__["AS_CAP"]=WORKER_MIB*1024**2
    helpers,k,g,products,blocks=d["native"](a,plan,source,budget)
    d["immutable"](spool/"stocks.json",d["canonical"](blocks))
    stock=d["validate_stocks"](blocks,plan)
    row=plan["whole_windows"][a.lane]
    key=tuple(row["key"])
    actual=next(r for r in g["windows"] if (r["s"],r["phase"])==key)
    model=d["row_model"](g,k,actual,row,products)
    modulus=products[tuple(row["cover"]["blocks"])]
    expected={d["tag_name"]("whole",key,i) for i in range(row["clips"])}
    assert {p.name for p in spool.glob("whole-*.json")}<=expected
    resumed=made=0
    costs=[0.0,0.0]
    for clip in range(row["clips"]):
        path=spool/d["tag_name"]("whole",key,clip)
        if path.is_file():
            d["verify_record"](path,plan_sha,row,clip,"whole",stock)
            resumed+=1
            continue
        if monotonic()-start>=STOP_CLIPS:
            break
        r,seconds=d["calculate"](a,plan_sha,row,clip,"whole",model,helpers,k,g,modulus)
        boxed=dict(receipt=r,sha256=d["digest"](d["canonical"](r)))
        d["immutable"](path,d["canonical"](boxed))
        costs=[x+y for x,y in zip(costs,seconds,strict=True)]
        made+=1
        if clip%25==0 or clip+1==row["clips"]:
            print("DUAL",key,clip+1,row["clips"],r["terminal"],boxed["sha256"],flush=True)
    rss=[resource.getrusage(q).ru_maxrss for q in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN)]
    metrics=dict(key=list(key),new_clips=made,resumed_clips=resumed,engine_seconds=costs,
                 wall_seconds=monotonic()-start,rss_kib=rss)
    d["immutable"](spool/f"metrics-{a.attempt:03d}.json",d["canonical"](metrics))
    print("METRICS",metrics,flush=True)

def fold(a,d,plan):
    limit_mib(OFFLINE_MIB)
    plan_sha=pin(a,d,plan)
    # Build an isolated fold so that an earlier partial result stays immutable.
    evidence=a.fold_out if a.fold_out is not None else a.out/"fold"
    evidence.mkdir(exist_ok=True)
    copies=evidence/"spool"
    copies.mkdir(exist_ok=True)
    d["immutable"](evidence/"plan.json",d["canonical"](plan))
    names=set()
    for i,row in enumerate(plan["whole_windows"]):
        src=a.out/f"worker-{i}"
        allowed={d["tag_name"]("whole",row["key"],j) for j in range(row["clips"])}
        actual={p.name for p in src.glob("whole-*.json")}
        assert actual<=allowed and not names&actual
        names.update(actual)
        if (src/"stocks.json").is_file():
            d["immutable"](evidence/"stocks.json",(src/"stocks.json").read_bytes())
        for name in sorted(actual):
            dst=copies/name
            if not dst.exists():
                os.link(src/name,dst)
            assert dst.read_bytes()==(src/name).read_bytes()
    assert {p.name for p in copies.glob("whole-*.json")}==names
    if not (evidence/"stocks.json").is_file():
        print("NO_NATIVE_STOCKS",plan_sha,flush=True)
        return
    a.out=evidence
    d["fold"](a,plan)

def launch(a,d,plan):
    pin(a,d,plan)
    # The separate signed jobs never share a spool. The next wave starts after
    # both children (and their native kernels) from the first have been reaped.
    limit_mib(PARENT_MIB)
    cpus=sorted(os.sched_getaffinity(0))
    assert len(cpus)>=2
    options=["--archive","--driver","--initial","--advance","--out","--native-source","--packed-source",
             "--band-source","--budget","--antecedent","--legacy","--packed","--bands"]
    base=[]
    for opt in options:
        value=getattr(a,opt[2:].replace("-","_"))
        assert value is not None
        base.extend((opt,str(value)))
    if a.action=="run-bc":
        assert a.attempt>0 and (a.out/"wave-0-000.json").is_file()
        completed=[]
        for lane,row in enumerate(plan["whole_windows"]):
            spool=a.out/f"worker-{lane}"
            index=[i for i in range(row["clips"])
                   if (spool/d["tag_name"]("whole",row["key"],i)).is_file()]
            completed.append(index)
        assert completed[0]==list(range(CLIPS[0]))
        assert 0<len(completed[1])<CLIPS[1]
        snapshot=dict(plan_sha256=pin(a,d,plan),present_checkpoint_indices=completed,
                      next_workers=[1,2],attempt=a.attempt)
        d["immutable"](a.out/f"recovery-{a.attempt:03d}.json",d["canonical"](snapshot))
        waves=[[1,2]]
    else:
        waves=[[0,1],[2]] if a.action=="run-all" else ([[0,1]] if a.action=="run-ab" else [[2]])
    for wave in waves:
        procs=[]
        start=monotonic()
        try:
            for i,lane in enumerate(wave):
                log=a.out/f"worker-{lane}-{a.attempt:03d}.log"
                with log.open("x") as out:
                    args=[sys.executable,"-IB",__file__,"worker",*base,"--lane",str(lane),"--attempt",str(a.attempt)]
                    procs.append(subprocess.Popen(["taskset","-c",str(cpus[i]),*args],
                                 stdout=out,stderr=subprocess.STDOUT,start_new_session=True))
            while any(p.poll() is None for p in procs) and monotonic()-start<STOP_JOB:
                sleep(0.25)
        finally:
            for p in procs:
                if p.poll() is None:
                    os.killpg(p.pid,signal.SIGTERM)
            for p in procs:
                try:
                    p.wait(timeout=1)
                except subprocess.TimeoutExpired:
                    os.killpg(p.pid,signal.SIGKILL)
                    p.wait()
        codes=[p.returncode for p in procs]
        rec=dict(workers=wave,return_codes=codes,wall_seconds=monotonic()-start)
        d["immutable"](a.out/f"wave-{wave[0]}-{a.attempt:03d}.json",d["canonical"](rec))
        print("WAVE",rec,flush=True)
        if any(codes):
            break

if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("freeze","run-ab","run-c","run-bc","run-all","worker","fold"))
    for n in ("archive","driver","initial","advance","out"):
        parser.add_argument("--"+n,type=Path,required=True)
    for n in ("native-source","packed-source","band-source","budget","antecedent","fold-out"):
        parser.add_argument("--"+n,type=Path)
    for n in ("legacy","packed","bands"):
        parser.add_argument("--"+n)
    parser.add_argument("--lane",type=int,choices=(0,1,2))
    parser.add_argument("--attempt",type=int,default=0)
    a=parser.parse_args()
    if a.action=="worker":
        limit_mib(WORKER_MIB,hard=True)
    d,plan,source,budget=context(a)
    if a.action=="freeze":
        a.out.mkdir(exist_ok=True)
        d["immutable"](a.out/"plan.json",d["canonical"](plan))
        print("FROZEN",pin(a,d,plan),list(zip(KEYS,CLIPS)),flush=True)
    elif a.action=="worker":
        worker(a,d,plan,source,budget)
    elif a.action=="fold":
        fold(a,d,plan)
    else:
        with (a.out/".native-lock").open("a") as lock:
            flock(lock,LOCK_EX|LOCK_NB)
            launch(a,d,plan)

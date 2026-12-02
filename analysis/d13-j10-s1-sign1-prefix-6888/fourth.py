#!/usr/bin/env python3
"""Serial continuation of the original (1,1) lane, with one gated later block."""
from argparse import ArgumentParser
from fcntl import LOCK_EX,LOCK_NB,flock
from hashlib import sha256
from math import ceil
from pathlib import Path
from resource import RUSAGE_CHILDREN,RUSAGE_SELF,getrusage
from subprocess import Popen,TimeoutExpired
from time import monotonic_ns,sleep
from zipfile import ZipFile
import os,runpy,signal,sys

PRIOR="e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf"
PRIOR_CERT="ddb637e95e496661b07d71c5932625a55e35015d31918f171b379b6d37a11bbd"
PLAN="ef5ea1cff8f1b908919aeac1d19a2e3d8c77b6686f303b38f3d3c7664c1ba0b8"
NS=1_000_000_000
HARD=900
FORECAST=840
RESERVE=30
OPTIONS=("prior","extract","sample","mount","archive","budget","driver","previous","prior-sign1","prior-sign17",
         "predecessor","out","antecedent","native-source","legacy","legacy-source","packed","packed-source",
         "eight","band-source","six","six-source","six-scan","six-scan-source")

def sha(raw):
    return sha256(raw).hexdigest()

def context(a):
    assert sha(a.prior.read_bytes())==PRIOR
    with ZipFile(a.prior) as z:
        raw=z.read("range_certificate.json")
        assert sha(raw)==PRIOR_CERT and raw==(a.extract/"range_certificate.json").read_bytes()
        for f in ("third_block.py","evidence/plan.json"):
            assert z.read(f)==(a.extract/f).read_bytes()
    upstream=runpy.run_path(str(a.extract/"third_block.py"))
    d,h,plan,source,budget,saved=upstream["context"](a)
    assert sha(d["canonical"](plan))==PLAN
    p=d["read_raw"](raw)
    assert (p["key"],p["sealed_ranges"],p["verified_clips"],p["verified_terminal"],p["whole_gcd"],
            p["whole_missing_ranges"])==([1,1],[[0,5312]],5312,928882898,None,[[5312,16001]])
    assert [x["verified_clips"] for x in p["next_ranges"]]==[1440,32]
    return upstream,d,h,plan,source,budget,saved

def elapsed(a):
    return (monotonic_ns()-a.clock_ns)/NS

def complete_names(folder):
    return {f.name for f in folder.glob("whole-*.json")}

def write(a,d,name,value):
    d["immutable"](a.out/name,d["canonical"](value))

def stage_info(a,d,old):
    if a.stage=="resume":
        return old,5312,6720,a.out/"resumed"
    option=d["read_raw"]((a.out/"optional_plan.json").read_bytes())
    lo,hi=option["admitted_range"]
    assert option["whole_windows"]==old["whole_windows"] and option["parent_plan_sha256"]==PLAN
    assert option["prior_sha256"]==PRIOR and lo==6720 and 32<=hi-lo<=480 and (hi-lo)%8==0
    assert option["packed_reference_clips"]==[lo,hi-1]
    return option,lo,hi,a.out/"optional"

def worker(a,u,d,h,old,source,budget,saved):
    plan,lo,hi,folder=stage_info(a,d,old)
    folder.mkdir(exist_ok=True)
    digest=sha(d["canonical"](plan))
    row=plan["whole_windows"][0]
    assert row["key"]==[1,1] and row["clips"]==16001 and len(range(lo,hi))%8==0
    assert not complete_names(folder)
    d["native"].__globals__["AS_CAP"]=112*1024**2
    helper,k,g,products,blocks=d["native"](a,plan,source,budget)
    assert blocks==saved["stock"]
    stock=d["validate_stocks"](blocks,plan)
    d["immutable"](folder/"stocks.json",d["canonical"](blocks))
    actual=next(x for x in g["windows"] if (x["s"],x["phase"])==(1,1))
    model=d["row_model"](g,k,actual,row,products)
    M=products[(31,)]
    assert M.bit_length()==3635
    packed=set(plan["packed_reference_clips"])
    skipped=[]
    if a.stage=="resume":
        seed=a.extract/"evidence/worker-1"
        assert complete_names(seed)=={d["tag_name"]("whole",[1,1],i) for i in range(5280,5312)}
        for i in range(5280,5312):
            f=seed/d["tag_name"]("whole",[1,1],i)
            d["verify_record"](f,PLAN,row,i,"whole",stock)
            skipped.append([i,sha(f.read_bytes())])
    write(a,d,f"{a.stage}_seed.json",dict(stage=a.stage,skipped=skipped,
                                         old_plan_sha256=PLAN,prior_archive_sha256=PRIOR))
    timings=[]
    cal=None
    new=0
    stopped="finished"
    totals=[0,0,0,0]
    for i in range(lo,hi,8):
        if elapsed(a)>=HARD-RESERVE:
            stopped="deadline_admission"
            break
        begin=monotonic_ns()
        indices=list(range(i,i+8))
        receipts,phase=u["compare"](a,d,h,helper,k,g,row,model,M,indices,digest,[31],packed)
        assert [r["clip"] for r in receipts]==indices
        for r in receipts:
            box=dict(receipt=r,sha256=sha(d["canonical"](r)))
            name=d["tag_name"]("whole",[1,1],r["clip"])
            d["immutable"](folder/name,d["canonical"](box))
        dt=(monotonic_ns()-begin+999)//1000
        timings.append(dt)
        totals=[x+y for x,y in zip(totals,phase,strict=True)]
        new+=8
        if new==32:
            current=ceil(elapsed(a)*1_000_000)
            forecast=current+((hi-lo-32)//8)*max(timings)
            cal=dict(stage=a.stage,range=[lo,lo+32],batch_us=timings[:],
                     elapsed_us=current,projected_us=forecast,passes=forecast<FORECAST*1_000_000)
            write(a,d,f"{a.stage}_calibration.json",cal)
            print("CALIBRATION",cal,flush=True)
            if not cal["passes"]:
                stopped="forecast_840_at_first_32"
                break
        if new%128==0 or i+8==hi:
            print("SEALED",a.stage,i+8,new,round(elapsed(a),3),flush=True)
    rss=[getrusage(x).ru_maxrss for x in (RUSAGE_SELF,RUSAGE_CHILDREN)]
    metric=dict(stage=a.stage,range=[lo,hi],new_clips=new,skipped_clips=len(skipped),
                elapsed_s=elapsed(a),max_batch_us=max(timings,default=0),
                phase_us=totals,rss_kib=rss,stop=stopped,calibration=cal)
    write(a,d,f"{a.stage}_metrics.json",metric)
    print("WORKER",metric,flush=True)

def child(a,d,stage):
    args=[]
    for key in OPTIONS:
        args.extend(("--"+key,str(getattr(a,key.replace("-","_")))))
    with (a.out/f"{stage}.log").open("x") as log:
        proc=Popen([sys.executable,"-IB",__file__,"worker",*args,"--stage",stage,
                    "--clock-ns",str(a.clock_ns)],stdout=log,stderr=log,start_new_session=True)
        try:
            while proc.poll() is None and elapsed(a)<HARD-2:
                sleep(0.2)
        finally:
            if proc.poll() is None:
                os.killpg(proc.pid,signal.SIGTERM)
            try:
                proc.wait(timeout=.5)
            except TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL)
                proc.wait()
    info=dict(stage=stage,return_code=proc.returncode,elapsed_s=elapsed(a))
    write(a,d,f"{stage}_wave.json",info)
    print("WAVE",info,flush=True)
    return info

def launch(a,u,d,old):
    u["limit"](40)
    info=child(a,d,"resume")
    mpath=a.out/"resume_metrics.json"
    if info["return_code"] or not mpath.is_file():
        return
    m=d["read_raw"](mpath.read_bytes())
    if m["new_clips"]!=1408:
        return
    # Reserve 60 seconds for a fresh setup, two sparse packed calls and
    # sealing. Charge the slowest measured batch for every new batch.
    now=ceil(elapsed(a)*1_000_000)
    allowance=FORECAST*1_000_000-now-60_000_000
    batches=min(60,max(0,allowance//m["max_batch_us"]))
    decision=dict(elapsed_us=now,remaining_before_840_us=max(0,FORECAST*1_000_000-now),
                  fresh_setup_reserve_us=60_000_000,max_batch_us=m["max_batch_us"],admitted_batches=batches)
    write(a,d,"optional_decision.json",decision)
    if batches<4:
        print("OPTIONAL_NOT_ADMITTED",decision,flush=True)
        return
    lo,hi=6720,6720+8*batches
    p=dict(old)
    p.update(kind="one disjoint fourth-wave optional range",parent_plan_sha256=PLAN,prior_sha256=PRIOR,
             admitted_range=[lo,hi],clip_ranges=[[lo,hi]],packed_reference_clips=[lo,hi-1],
             decision_sha256=sha(d["canonical"](decision)))
    write(a,d,"optional_plan.json",p)
    print("OPTIONAL_ADMITTED",lo,hi,decision,flush=True)
    child(a,d,"optional")

def main():
    assert __debug__
    started=monotonic_ns()
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("run","worker"))
    for n in OPTIONS:
        p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--stage",choices=("resume","optional"))
    p.add_argument("--clock-ns",type=int)
    a=p.parse_args()
    if a.action=="worker":
        import resource
        cap=112*1024**2
        resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
    u,d,h,plan,source,budget,saved=context(a)
    if a.action=="worker":
        assert a.stage and a.clock_ns
        worker(a,u,d,h,plan,source,budget,saved)
    else:
        assert a.stage is None and a.clock_ns is None
        a.clock_ns=started
        a.out.mkdir(exist_ok=True)
        with (a.out/".run-lock").open("a") as lock:
            flock(lock,LOCK_EX|LOCK_NB)
            assert not (a.out/"run_start.json").exists()
            write(a,d,"run_start.json",dict(prior_sha256=PRIOR,prior_certificate_sha256=PRIOR_CERT,
                                           resume_plan_sha256=PLAN,hard_budget_s=HARD,
                                           forecast_limit_s=FORECAST,serial_workers=1))
            launch(a,u,d,plan)

if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Seal the fixed [2336,2400) tail, then conditionally run [2400,3440)."""
from argparse import ArgumentParser
from pathlib import Path
from resource import RLIMIT_AS, getrlimit, setrlimit
from runpy import run_path
from subprocess import Popen, TimeoutExpired
from time import monotonic_ns, sleep
import os
import signal
import sys
from zipfile import ZipFile

A = run_path(str(Path(__file__).with_name("archive17.py")))
C,P = A["C"],A["P"]
canonical,decode,sha = A["canonical"],A["decode"],A["sha"]
KEY,HARD,TARGET,STOP,BATCH,WORKER_MIB,PARENT_MIB = (
    P[k] for k in ("KEY","HARD","TARGET","STOP_ADMISSION","BATCH","WORKER_MIB","PARENT_MIB"))
TAIL, NEXT = [2336,2400], [2400,3440]
CAL_CLIPS, PACKED_US, RESERVE_US = 40, P["PACKED_US"], 60_000_000
OPTIONS = (*P["OPTIONS"],"prior","second")


def project(spent,slow,remaining,reserve):
    assert 0<=remaining<=NEXT[1]-NEXT[0] and slow>0
    return spent+((remaining+BATCH-1)//BATCH)*slow+reserve


def decision(spent,metrics):
    slow = metrics["max_batch_us"]
    predicted = project(spent,slow,NEXT[1]-NEXT[0],RESERVE_US)
    return dict(elapsed_us=spent,max_tail_batch_us=slow,reserve_us=RESERVE_US,
                projected_us=predicted,rss_kib=metrics["rss_kib"],assigned_range=NEXT,
                admitted=predicted<TARGET*10**6 and P["fits_rss"](metrics["rss_kib"]))


def next_plan(frozen):
    plan = dict(frozen)
    row = plan["whole_windows"][0]
    lo,hi = NEXT
    endpoints = [P["named_bounds"](row,i) for i in (lo,lo+CAL_CLIPS-1,hi-1,hi,row["clips"]-1)]
    left = P["named_bounds"](row,lo-1)
    assert left["index"][1]+1==endpoints[0]["index"][0]
    assert left["e"][1]+plan["route"]["exponent_stride"]==endpoints[0]["e"][0]
    plan.update(kind="original j10 (1,17) guarded adjacent continuation",clip_ranges=[NEXT],
                packed_reference_clips=[lo,hi-1],endpoints=endpoints,left_seam=left,
                admission_stage="next",resumed_plan_sha256=A["PLAN"],
                predecessor_sha256=A["SECOND"],predecessor_certificate_sha256=A["CERT"])
    return plan


def seal(d,path,value):
    P["seal"](d,path,value)


def clock(a):
    return P["clock_us"](a)


def context(a):
    assert sha(a.second.read_bytes()) == A["SECOND"]
    with ZipFile(a.second) as z:
        p = z.read("evidence/main/plan.json")
        c = z.read("range_certificate.json")
        assert sha(p)==A["PLAN"] and sha(c)==A["CERT"]
        stock,route = (decode(z.read(f"evidence/main/{n}.json")) for n in ("stocks","signed_route"))
    old,frozen = decode(c),decode(p)
    u,d,h,base,source,budget = P["context"](a)
    assert frozen["whole_windows"]==base["whole_windows"] and frozen["stock_blocks"]==base["stock_blocks"]
    assert frozen["route"]==base["route"] and frozen["clip_ranges"]==[[960,2400]]
    assert old["last_included"]==P["named_bounds"](base["whole_windows"][0],TAIL[0]-1)
    return u,d,h,frozen,source,budget,old,stock,route


def scan(a,u,d,h,helper,k,g,row,model,M,plan,span,name):
    root = a.out/name
    root.mkdir()
    spool = root/"clips"
    spool.mkdir()
    seal(d,root/"plan.json",plan)
    packed = set(plan["packed_reference_clips"])
    ph = sha(canonical(plan))
    if name=="tail":
        assert ph==A["PLAN"]
    lo,hi = span
    times,counts,total,stop = [],[0]*4,0,"finished"
    for i in range(lo,hi,BATCH):
        if clock(a)+max(PACKED_US,max(times,default=0))>=STOP*10**6 or not P["fits_rss"](P["rss"]()):
            stop="deadline_or_rss"
            break
        begin=monotonic_ns()
        inds=list(range(i,i+BATCH))
        recs,work=u["compare"](a,d,h,helper,k,g,row,model,M,inds,ph,[31],packed)
        assert [r["clip"] for r in recs]==inds and all(r["key"]==KEY for r in recs)
        for r in recs:
            P["seal_receipt"](d,spool,r)
        total+=len(recs)
        times.append((monotonic_ns()-begin+999)//1000)
        counts=[x+y for x,y in zip(counts,work,strict=True)]
        if name=="next" and total==CAL_CLIPS:
            spent,peaks=clock(a),P["rss"]()
            pred=project(spent,max(times[1:]),hi-lo-CAL_CLIPS,PACKED_US)
            cal=dict(range=[lo,lo+CAL_CLIPS],elapsed_us=spent,projected_us=pred,batch_us=times[:],
                     rss_kib=peaks,admitted=pred<TARGET*10**6 and P["fits_rss"](peaks))
            seal(d,root/"calibration.json",cal)
            print("CALIBRATION",cal,flush=True)
            if not cal["admitted"]:
                stop="forecast_or_rss"
                break
        if total%128==0 or total==hi-lo:
            print("SEALED",name,i+BATCH,total,clock(a),flush=True)
    result=dict(verified=total,elapsed_us=clock(a),rss_kib=P["rss"](),batch_us=times,
                max_batch_us=max(times,default=0),phase_us=counts,stop=stop)
    seal(d,root/"metrics.json",result)
    return result


def worker(a,u,d,h,frozen,source,budget,old,stocks,expected_route):
    proof=decode((a.out/"archive_authentication.json").read_bytes())
    assert (proof["archive_sha256"],proof["plan_sha256"],proof["archived_range"],proof["archived_receipts"])==(
        A["SECOND"],A["PLAN"],[960,2336],1376)
    row=frozen["whole_windows"][0]
    assert row["key"]==KEY 
    d["native"].__globals__["AS_CAP"]=WORKER_MIB*1024**2
    helper,k,g,products,blocks=d["native"](a,frozen,source,budget)
    assert blocks==stocks
    stock=d["validate_stocks"](blocks,frozen)
    M=products[(31,)]
    assert M==stock[31] and M.bit_length()==3635 and g["ALIGNED"]==P["WORD"]
    actual=next(w for w in g["windows"] if [w["s"],w["phase"]]==KEY)
    model=d["row_model"](g,k,actual,row,products)
    route=dict(route=frozen["route"],native=model["native"],physical=model["physical"],
          starts=len(model["starts"]),starts_sha256=sha(canonical(model["starts"])),
          gate_data=[[p,sorted(model["gates"][p])] for p in sorted(model["gates"])],
          tags=sorted(model["tags"].items()),stock31_sha256=sha(format(M,"x").encode()),
          prefix_visits=model["after_prefix"])
    assert canonical(route)==canonical(expected_route) and model["stage"].keys()=={32}
    for i in (2335,2336,2399,2400,3439,3440):
        assert d["endpoints"](row,i)==P["bounds"](row,i)
    seam = [old["last_included"],*[P["named_bounds"](row,i) for i in (2336,2399,2400,3439,3440)]]
    for left,right in zip(seam[::2],seam[1::2],strict=True):
        assert left["index"][1]+1==right["index"][0]
        assert left["e"][1]+frozen["route"]["exponent_stride"]==right["e"][0]
    seal(d,a.out/"signed_route.json",route)
    seal(d,a.out/"stocks.json",blocks)
    seal(d,a.out/"seams.json",seam)
    tail=scan(a,u,d,h,helper,k,g,row,model,M,frozen,TAIL,"tail")
    if tail["verified"]!=TAIL[1]-TAIL[0] or tail["stop"]!="finished":
        return
    receipt=decode((a.out/"tail/clips/whole-1-17-02399.json").read_bytes())["receipt"]
    assert receipt["packed_reference"] and receipt["plan_sha256"]==A["PLAN"]
    admit=decision(clock(a),tail)
    seal(d,a.out/"next_decision.json",admit)
    print("NEXT_DECISION",admit,flush=True)
    if admit["admitted"]:
        scan(a,u,d,h,helper,k,g,row,model,M,next_plan(frozen),NEXT,"next")


def main():
    started=monotonic_ns()
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("run","worker"))
    for key in OPTIONS:
        p.add_argument("--"+key,required=True,type=Path)
    p.add_argument("--clock-ns",type=int)
    p.add_argument("--startup-charge-us",type=int,default=0)
    a=p.parse_args()
    assert __debug__
    _,ceiling=getrlimit(RLIMIT_AS)
    cap=(WORKER_MIB if a.action=="worker" else PARENT_MIB)*1024**2
    setrlimit(RLIMIT_AS,(cap,cap if a.action=="worker" else ceiling))
    u,d,h,frozen,source,budget,old,stock,route=context(a)
    if a.action=="worker":
        assert a.clock_ns and a.clock_ns<=started
        worker(a,u,d,h,frozen,source,budget,old,stock,route)
        return
    assert 0<=a.startup_charge_us<HARD*10**6
    a.clock_ns=(a.clock_ns or started)-1000*a.startup_charge_us
    rank=a.archive/"exact.json"
    a.rank=rank
    saved,archived,proof,aroute,astock=A["check"](a)
    assert (saved,archived,aroute,astock)==(old,frozen,route,stock)
    assert clock(a)<STOP*10**6
    a.out.mkdir()
    seal(d,a.out/"archive_authentication.json",proof)
    seal(d,a.out/"run_identity.json",dict(key=KEY,tail=TAIL,permitted_next=NEXT,hard_seconds=HARD,
               forecast_seconds=TARGET,serial_workers=1,frozen_plan_sha256=A["PLAN"],startup_charge_us=a.startup_charge_us,
               executables_sha256={n:sha(getattr(a,n).read_bytes()) for n in ("legacy","packed","eight","six","six_scan")}))
    print("AUTHENTICATED_ARCHIVE",proof,flush=True)
    args=[item for name in OPTIONS for item in ("--"+name,str(getattr(a,name.replace("-","_"))))]
    with (a.out/"worker.log").open("x") as log:
        proc=Popen([sys.executable,"-IB",__file__,"worker",*args,"--clock-ns",str(a.clock_ns)],
                   stdout=log,stderr=log,start_new_session=True)
        try:
            while proc.poll() is None and clock(a)<(HARD-2)*10**6:
                sleep(.2)
        finally:
            if proc.poll() is None:
                os.killpg(proc.pid,signal.SIGTERM)
            try:
                proc.wait(timeout=.5)
            except TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL)
                proc.wait()
    outcome=dict(elapsed_us=clock(a),return_code=proc.returncode)
    seal(d,a.out/"wave.json",outcome)
    print("WAVE",outcome,flush=True)


if __name__=="__main__":
    main()

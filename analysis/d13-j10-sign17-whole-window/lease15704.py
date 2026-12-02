#!/usr/bin/env python3
"""One guarded, measured, disjoint continuation of original signed (1,17)."""
from argparse import ArgumentParser
from pathlib import Path
from resource import RLIMIT_AS,getrlimit,setrlimit
from runpy import run_path
from subprocess import Popen,TimeoutExpired,run
from time import monotonic_ns,sleep
import os
import signal
import sys
from zipfile import ZipFile

L=run_path(str(Path(__file__).with_name("stream15704.py")))
P=L["P"]
canonical,decode,sha=L["canonical"],L["decode"],L["sha"]
BATCH,HARD,TARGET,STOP,WORKER_MIB,PARENT_MIB,PACKED_US=(
    P[k] for k in ("BATCH","HARD","TARGET","STOP_ADMISSION","WORKER_MIB","PARENT_MIB","PACKED_US"))
START,MIN_CLIPS,MAX_CLIPS,CAL_CLIPS=15704,40,297,40
RESERVE_US=60_000_000
OPTIONS=(*P["OPTIONS"],"prior","second","third","fourth","fifth","sixth","seventh","eighth","ninth","tenth","eleventh","twelfth","thirteenth","fourteenth","fifteenth","sixteenth")


def clock(a):
    return P["clock_us"](a)


def seal(d,path,x):
    P["seal"](d,path,x)


def padded(slow):
    return (5*slow+3)//4


def batch_count(clips):
    assert clips>=0
    return (clips+BATCH-1)//BATCH


def choose(spent,measured,rss):
    slow=padded(measured["max_batch_us"])
    assert spent>=0 and slow>0
    needed=batch_count(MAX_CLIPS)
    batches=max(0,(TARGET*10**6-1-spent-RESERVE_US)//slow)
    ok=needed<=batches and P["fits_rss"](rss)
    assert START+MAX_CLIPS==P["WHOLE"]
    return dict(elapsed_us=spent,padded_batch_us=slow,available_batches=batches,charged_batches=needed,
                assigned_range=[START,P["WHOLE"]] if ok else None,rss_kib=rss,
                reserve_us=RESERVE_US,projected_us=spent+needed*slow+RESERVE_US,admitted=ok)


def plan_for(base,lease):
    assert lease["admitted"]
    lo,hi=lease["assigned_range"]
    assert (lo,hi,hi-lo)==(START,P["WHOLE"],MAX_CLIPS)
    row=base["whole_windows"][0]
    left=P["named_bounds"](row,lo-1)
    endpoints=[P["named_bounds"](row,i) for i in (lo,lo+CAL_CLIPS-1,hi-2,hi-1)]
    for prior,nxt in ((left,endpoints[0]),(endpoints[2],endpoints[3])):
        assert prior["index"][1]+1==nxt["index"][0]
        assert prior["e"][1]+base["route"]["exponent_stride"]==nxt["e"][0]
    final=endpoints[-1]
    assert final["clip"]==16000 and final["positions"]==213650946234
    assert final["index"][1]==row["native"][2]-1
    assert final["e"][1]==6182504721181719859612508715470539247832421346645552661905
    plan=dict(base)
    plan.update(kind="original j10 (1,17) measured lease continuation",clip_ranges=[[lo,hi]],
                packed_reference_clips=[lo,hi-1],endpoints=endpoints,left_seam=left,
                admission_stage="lease",predecessor_sha256=L["THIRD"],
                predecessor_certificate_sha256=L["CERT"],preceding_plan_sha256=L["ADJACENT"],
                measured_lease_sha256=sha(canonical(lease)))
    return plan


def project_cal(spent,slow,remaining):
    return spent+batch_count(remaining)*padded(slow)+PACKED_US


def context(a):
    assert L["file_sha"](a.sixteenth)==L["THIRD"]
    with ZipFile(a.sixteenth) as z:
        pr=z.read("evidence/plan.json")
        assert sha(pr)==L["ADJACENT"]
        base=decode(pr)
        stock,route=(decode(z.read(f"evidence/{k}.json")) for k in ("stocks","signed_route"))
    u,d,h,p,source,budget=P["context"](a)
    assert base["whole_windows"]==p["whole_windows"] and base["stock_blocks"]==p["stock_blocks"]
    assert base["route"]==p["route"]
    return u,d,h,base,source,budget,stock,route


def worker(a,u,d,h,base,source,budget,stock,route):
    proof=decode((a.out/"archive_authentication.json").read_bytes())
    assert proof["range"]==[0,START] and proof["certificate_sha256"]==L["CERT"]
    row=base["whole_windows"][0]
    assert row["key"]==[1,17]
    d["native"].__globals__["AS_CAP"]=WORKER_MIB*1024**2
    helper,k,g,products,blocks=d["native"](a,base,source,budget)
    assert blocks==stock
    M=products[(31,)]
    assert M==d["validate_stocks"](blocks,base)[31] and M.bit_length()==3635 and g["ALIGNED"]==P["WORD"]
    actual=next(w for w in g["windows"] if [w["s"],w["phase"]]==row["key"])
    model=d["row_model"](g,k,actual,row,products)
    actual_route=dict(route=base["route"],native=model["native"],physical=model["physical"],
        starts=len(model["starts"]),starts_sha256=sha(canonical(model["starts"])),
        gate_data=[[p,sorted(model["gates"][p])] for p in sorted(model["gates"])],
        tags=sorted(model["tags"].items()),stock31_sha256=sha(format(M,"x").encode()),
        prefix_visits=model["after_prefix"])
    assert canonical(actual_route)==canonical(route) and model["stage"].keys()=={32}
    seal(d,a.out/"stocks.json",blocks)
    seal(d,a.out/"signed_route.json",actual_route)
    lease=choose(clock(a),proof["measured"],P["rss"]())
    seal(d,a.out/"lease.json",lease)
    print("LEASE",lease,flush=True)
    if not lease["admitted"]:
        return
    plan=plan_for(base,lease)
    ph=sha(canonical(plan))
    for e in (*plan["endpoints"],plan["left_seam"]):
        assert d["endpoints"](row,e["clip"])==P["bounds"](row,e["clip"])
    seal(d,a.out/"plan.json",plan)
    spool=a.out/"clips"
    spool.mkdir()
    lo,hi=lease["assigned_range"]
    packed=set(plan["packed_reference_clips"])
    times,costs,new,stop=[],[0]*4,0,"finished"
    newest=None
    raw_latest=[]
    scalar=h["independent_scalar"]

    def keep_latest(payload,m,j,expected):
        raw_latest[:]=[payload]
        return scalar(payload,m,j,expected)

    h["independent_scalar"]=keep_latest
    for i in range(lo,hi,BATCH):
        if clock(a)+PACKED_US+padded(max(times,default=lease["padded_batch_us"]))>=STOP*10**6 or not P["fits_rss"](P["rss"]()):
            stop="deadline_or_rss"
            break
        begin=monotonic_ns()
        inds=list(range(i,min(i+BATCH,hi)))
        receipts,work=u["compare"](a,d,h,helper,k,g,row,model,M,inds,ph,[31],packed)
        assert [r["clip"] for r in receipts]==inds and all(r["key"]==[1,17] for r in receipts)
        for q in receipts:
            P["seal_receipt"](d,spool,q)
        newest=receipts[-1]
        new+=len(receipts)
        times.append((monotonic_ns()-begin+999)//1000)
        costs=[x+y for x,y in zip(costs,work,strict=True)]
        if new==CAL_CLIPS:
            spent,peaks=clock(a),P["rss"]()
            pred=project_cal(spent,max(times[1:]),hi-lo-new)
            cal=dict(range=[lo,lo+CAL_CLIPS],elapsed_us=spent,projected_us=pred,
                     batch_us=times[:],rss_kib=peaks,admitted=pred<TARGET*10**6 and P["fits_rss"](peaks))
            seal(d,a.out/"calibration.json",cal)
            print("CALIBRATION",cal,flush=True)
            if not cal["admitted"] and new<hi-lo:
                stop="forecast_or_rss"
                break
        if new%128==0 or new==hi-lo:
            print("SEALED",inds[-1]+1,new,clock(a),flush=True)
    h["independent_scalar"]=scalar
    if newest is not None:
        i=newest["clip"]
        spend=clock(a)
        raw_receipt=(spool/f"whole-1-17-{i:05d}.json").read_bytes()
        common=dict(clip=i,plan_sha256=ph,receipt_sha256=sha(raw_receipt),elapsed_before_us=spend)
        if newest["packed_reference"]:
            end=dict(common,kind="in_receipt",packed=newest["packed_reference"])
        elif spend+PACKED_US<(HARD-4)*10**6 and P["fits_rss"](P["rss"]()):
            x,y=newest["index"]
            job=k["job"](model,x,y,g)
            (payload,atoms,info,text),t=h["packed_call"](a,helper,g,model,job,M)
            assert raw_latest==[payload] and not text
            assert h["normalize_atoms"](atoms,M)==newest["atoms"]
            assert list(info[:3])==[newest["visits"][0],newest["visits"][3],newest["terminal"]]
            packed_proof=dict(stream_sha256=sha(payload),atom_sha256=newest["atom_hashes"][0],
                              prime_words=newest["visits"][3],terminal=newest["terminal"])
            assert packed_proof["stream_sha256"]==newest["stream_hashes"][0]
            end=dict(common,kind="sidecar",packed=packed_proof)
            costs[3]+=t
        else:
            end=dict(common,kind="unavailable_under_guard",packed=None)
        seal(d,a.out/"end_control.json",end)
    seal(d,a.out/"metrics.json",dict(verified=new,elapsed_us=clock(a),rss_kib=P["rss"](),batch_us=times,
                                    max_batch_us=max(times,default=0),phase_us=costs,stop=stop))


def main():
    started=monotonic_ns()
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("run","worker","authenticate"))
    for name in OPTIONS:
        p.add_argument("--"+name,required=True,type=Path)
    p.add_argument("--clock-ns",type=int)
    a=p.parse_args()
    assert __debug__
    _,ceiling=getrlimit(RLIMIT_AS)
    cap={"worker":WORKER_MIB,"run":PARENT_MIB,"authenticate":96}[a.action]*1024**2
    setrlimit(RLIMIT_AS,(cap,cap if a.action!="run" else ceiling))
    if a.action=="authenticate":
        a.rank=a.archive/"exact.json"
        old,base,stock,route,proof=L["check"](a)
        assert old["verified_clips"]==START and proof["range"]==[0,START]
        print(canonical(dict(proof=proof,peak_rss_kib=P["rss"]()[0])).decode(),end="")
        return
    u,d,h,base,source,budget,stock,route=context(a)
    if a.action=="worker":
        assert a.clock_ns and a.clock_ns<=started
        worker(a,u,d,h,base,source,budget,stock,route)
        return
    a.clock_ns=a.clock_ns or started
    assert a.clock_ns<=started
    args=[item for name in OPTIONS for item in ("--"+name,str(getattr(a,name.replace("-","_"))))]
    left=(STOP*10**6-clock(a))/1e6
    assert left>0
    result=run([sys.executable,"-IB",__file__,"authenticate",*args],capture_output=True,check=True,timeout=left)
    auth=decode(result.stdout)
    proof=auth["proof"]
    assert 0<auth["peak_rss_kib"]<=96*1024
    assert proof["range"]==[0,START] and proof["certificate_sha256"]==L["CERT"]
    a.out.mkdir()
    seal(d,a.out/"archive_authentication.json",proof)
    seal(d,a.out/"run_identity.json",dict(key=[1,17],start=START,permitted_clips=[MIN_CLIPS,MAX_CLIPS],
             serial_workers=1,authentication_address_space_mib=96,authentication_peak_rss_kib=auth["peak_rss_kib"],
             hard_seconds=HARD,forecast_seconds=TARGET,reference_archive_sha256=L["THIRD"],
             reference_certificate_sha256=L["CERT"],
             executables_sha256={n:sha(getattr(a,n).read_bytes()) for n in ("legacy","packed","eight","six","six_scan")}))
    print("AUTHENTICATED_NINETEEN",proof["range"],proof["terminal"],proof["measured"],"RSS_KIB",auth["peak_rss_kib"],flush=True)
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
    wave=dict(elapsed_us=clock(a),return_code=proc.returncode)
    seal(d,a.out/"wave.json",wave)
    print("WAVE",wave,flush=True)


if __name__=="__main__":
    main()

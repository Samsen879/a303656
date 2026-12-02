#!/usr/bin/env python3
"""Bounded native j=10 (1,1) disjoint continuation with independently sealed clip receipts."""
from argparse import ArgumentParser
from fcntl import LOCK_EX, LOCK_NB, flock
from hashlib import sha256
from math import ceil, gcd, prod
from pathlib import Path
import os
import resource
import runpy
import signal
import subprocess
import sys
from time import monotonic, sleep
from zipfile import ZipFile

SAMPLE="08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850"
PLAN_SAMPLE="422ab6514462b3f5ad99f6e1dbd9fb2095c7d4684e8e82c342c9462b9e169d1a"
DATA_SAMPLE="8c6d025f1d43af0c890b59543489beb2af98c02703bbcd18133ff99389509114"
PRIOR_SIGN1="322e793b01c7425d4dd783f49299423cd29eca58303bf5df33d47e4c086f6b05"
PRIOR_SIGN17="8cb680899646f330aa3cc4ac49adb00a58283f38849c8cfb9290ae3a3079166f"
PREDECESSOR="2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e"
PREDECESSOR_CERT="0039f71299aaec9af5db3cf39828701f2901ea74b005048f51c26991e1b754df"
RANGES=((3840,5280),(5280,6720))
PACKED=(3840,5279,5280,6719)
FORECAST_LIMIT=840
MEM=112
PARENT=40
GUARD=900
RESERVE=30

def read_sample(a):
    assert sha256(a.sample.read_bytes()).hexdigest()==SAMPLE
    with ZipFile(a.sample) as z:
        for line in z.read("SHA256SUMS").decode().splitlines():
            pin,name=line.split("  ",1)
            assert sha256(z.read(name)).hexdigest()==pin
        for name in ("harness.py","derive_six_scan.py","six_scan.cpp"):
            assert (a.mount/name).read_bytes()==z.read(name)
        p=z.read("evidence/plan.json")
        r=z.read("evidence/exact.json")
        assert sha256(p).hexdigest()==PLAN_SAMPLE and sha256(r).hexdigest()==DATA_SAMPLE
        return p,r

def context(a):
    raw,rec=read_sample(a)
    h=runpy.run_path(str(a.mount/"harness.py"))
    a.bands=a.eight
    d,sample,source,budget=h["inputs"](a)
    assert d["canonical"](sample)==raw
    sign1_raw=a.prior_sign1.read_bytes()
    assert sha256(sign1_raw).hexdigest()==PRIOR_SIGN1
    prior=d["read_raw"](sign1_raw)
    assert prior["phase"]==10 and prior["whole_excluded"]==1
    w,=prior["whole_windows"]
    assert (w["key"],w["clips"],w["expected_clips"],w["terminal"],w["missing"],w["gcd"],w["status"])==(
        [17,1],2469,2469,473179263,[],"1","excluded")
    saved=d["read_raw"](rec)
    assert saved["status"]=="sample_only" and saved["whole_gcd"] is None
    sign17_raw=a.prior_sign17.read_bytes()
    assert sha256(sign17_raw).hexdigest()==PRIOR_SIGN17
    prior=d["read_raw"](sign17_raw)
    assert prior["phase"]==10 and prior["whole_excluded"]==1
    receipt,=prior["whole_windows"]
    assert (receipt["key"],receipt["clips"],receipt["expected_clips"],receipt["terminal"],
            receipt["missing"],receipt["gcd"],receipt["status"])==(
        [17,17],2469,2469,473174391,[],"1","excluded")
    if a.archive.is_dir():
        rank_raw=(a.archive/"exact.json").read_bytes()
    else:
        with ZipFile(a.archive) as z:
            rank_raw=z.read("exact.json")
    assert sha256(rank_raw).hexdigest()==sample["rank_sha256"]
    rank=d["read_raw"](rank_raw)
    row=next(w for w in rank["windows"] if w["key"]==[1,1])
    assert (row["clips"],row["terminal"],row["clip_width"])==(16001,2797904848,1<<39)
    assert row["cover"]==dict(blocks=[31],edges=[[30,31],[31,33]],modulus_bits=3635,native_mod9=4)
    plan={k:sample[k] for k in ("phase","rank_sha256","stock_blocks","engine_source_sha256","anchors","literal_control")}
    pred_raw=a.predecessor.read_bytes()
    assert sha256(pred_raw).hexdigest()==PREDECESSOR
    with ZipFile(a.predecessor) as z:
        prior=d["read_raw"](z.read("range_certificate.json"))
        assert sha256(z.read("range_certificate.json")).hexdigest()==PREDECESSOR_CERT
        preplan=d["read_raw"](z.read("evidence/plan.json"))
    assert preplan["whole_windows"]==[row] and preplan["stock_blocks"]==plan["stock_blocks"]
    assert (prior["key"],prior["next_block_status"],prior["sealed_ranges"],prior["verified_clips"],
            prior["verified_terminal"],prior["whole_status"],prior["whole_gcd"],prior["whole_missing_ranges"])==(
        [1,1],"complete",[[0,3840]],3840,671483653,"open",None,[[3840,16001]])
    assert prior["cover"]==row["cover"]
    d["endpoints"](row,0)
    d["endpoints"](row,16000)
    plan.update(kind="original j10 (1,1) third block, jointly admitted second lane",whole_windows=[row],reference_only=[],
                sampled_harness_sha256=SAMPLE,sampled_exact_sha256=DATA_SAMPLE,
                prior_sign1_sha256=PRIOR_SIGN1,prior_sign17_sha256=PRIOR_SIGN17,
                native_engines=["scan_only_six","standard_eight"],wave_guard_s=GUARD,
                calibration_clips=32,forecast_limit_s=FORECAST_LIMIT,joint_gate_for_lane_1=True,admission_reserve_s=RESERVE,
                concurrent_worker_address_space_mib=MEM,coordinator_address_space_mib=PARENT,
                predecessor_sha256=PREDECESSOR,predecessor_certificate_sha256=PREDECESSOR_CERT,
                clip_ranges=list(map(list,RANGES)),packed_reference_clips=list(PACKED))
    return d,h,plan,source,budget,saved

def pin(a,d,plan):
    raw=d["canonical"](plan)
    assert raw==(a.out/"plan.json").read_bytes()
    return d["digest"](raw)

def limit(n,hard=False):
    _,hi=resource.getrlimit(resource.RLIMIT_AS)
    cap=n*1024**2
    assert hi<0 or cap<=hi
    resource.setrlimit(resource.RLIMIT_AS,(cap,cap if hard else hi))

def job_batches(a,b):
    assert 3840<=a<b<=6720 and (b-a)%8==0
    for j in range(a,b,8):
        yield list(range(j,j+8))

def compare(a,d,h,helper,k,g,row,model,M,indices,plan_sha,cover,packed_clips):
    bounds=[d["endpoints"](row,c) for c in indices]
    jobs=[k["job"](model,*x[0],g) for x in bounds]
    ordered=[(p,model["gates"][p]) for p in row["order"]]
    src=k["request"](jobs,ordered,g,True,M)
    fast,t0,parse0=h["measured"](a.six_scan,src,"six_scan",len(jobs))
    wide,t1,parse1=h["measured"](a.eight,src,"eight",len(jobs))
    shape,stats=helper["output_meta"]([x for frame in wide for x in frame[3]])
    assert shape==row["shape"]
    _w=list(map(int,fast[0][3][0][1:]))
    assert _w==[shape[0],shape[1],shape[0]*31*37,
                shape[1]*len(model["gates"][31])*len(model["gates"][37])]
    packed_us=scalar_us=0
    receipts=[]
    for i,(f,w,j,clip,read,stat) in enumerate(zip(fast,wide,jobs,indices,bounds,stats,strict=True)):
        raw,af,ifi,hf=f
        stream,aw,ii,_=w
        assert raw==stream and af==aw
        index,u,e=read
        lo,hi=index
        v,work,masks=stat
        assert len(raw)==9*v[3]
        prefix=g["counts_in"](j[-1],hi+1,323323)
        words=sum(1+((hi-x)//323323)//256 for x in j[-1])
        assert v[0]==prefix and 0<prefix<=1<<32
        assert hf[-1]==["X",str(i),str(prefix)] and ifi==(6,v[2],v[3],0)
        assert ii[:3]==(8,v[3],v[3])
        counts={t:x[3] for t,x in masks.items() if x[3]}
        assert counts=={t:n for t,(n,_) in af.items()}
        phys,dt=h["independent_scalar"](raw,model,j,counts)
        scalar_us+=dt
        atoms=h["normalize_atoms"](af,M)
        product=prod(value for _,value in af.values())%M
        stream_hash=d["digest"](raw)
        atom_hash=d["digest"](d["canonical"](atoms))
        packed=None
        if clip in packed_clips:
            (r,pa,pi,pt),dt=h["packed_call"](a,helper,g,model,j,M)
            assert not pt and r==raw and pa==af and pi[:3]==(prefix,words,v[3])
            packed=dict(stream_sha256=d["digest"](r),atom_sha256=d["digest"](d["canonical"](h["normalize_atoms"](pa,M))),
                        prime_words=pi[1],terminal=pi[2])
            packed_us+=dt
        receipt=dict(plan_sha256=plan_sha,role="whole",key=row["key"],clip=clip,index=index,u=u,e=e,
                     cover=cover,modulus_bits=M.bit_length(),visits=v[:3]+[words],terminal=v[3],terminal_bytes=len(raw),
                     stream_hashes=[stream_hash,d["digest"](stream)],atom_hashes=[atom_hash]*2,atoms=atoms,
                     product=format(product,"x"),gcd=format(gcd(product,M),"x"),eight_work=work,
                     physical_u_tag_sha256=phys,packed_reference=packed)
        receipts.append(receipt)
    return receipts,[t0+parse0,t1+parse1,scalar_us,packed_us]

def read_calibrations(a,d,wait_until):
    # Calibrations are atomically sealed before a worker can enter production.
    found=[]
    while monotonic()<wait_until:
        found=[]
        for lane,(lo,hi) in enumerate(RANGES):
            folder=a.out/f"worker-{lane}"
            files=sorted(folder.glob("calibration-*.json"))
            if not files:
                break
            raw=files[0].read_bytes()
            rec=d["read_raw"](raw)
            assert rec["first_32_verified"]==32 and rec["through_clip"]==lo+31
            assert rec["fits_840"]==(rec["elapsed_us"]+rec["remaining_projected_us"]<840_000_000)
            found.append((rec,d["digest"](raw)))
        if len(found)==2:
            break
        sleep(0.15)
    return found

def admitted(a,d,start):
    found=read_calibrations(a,d,min(start+GUARD-RESERVE,monotonic()+75))
    ok=len(found)==2 and all(rec["fits_840"] for rec,_ in found)
    record=dict(calibration_sha256=[pin for _,pin in found],both_under_840=ok,
                projections_us=[r["elapsed_us"]+r["remaining_projected_us"] for r,_ in found],
                probe_scope=[[3840,3872],[5280,5312]])
    d["immutable"](a.out/"worker-1"/f"joint-admission-{a.attempt:03d}.json",d["canonical"](record))
    print("JOINT_ADMISSION",record,flush=True)
    return ok

def spent_seconds(a,d):
    if not a.serial_fallback:
        return 0
    assert a.attempt==1 and a.lanes=="0"
    old=d["read_raw"]((a.out/"wave-000.json").read_bytes())
    assert old["lanes"]==[0,1] and old["return_codes"]==[0,0] and 0<old["elapsed_s"]<900
    for i,(lo,hi) in enumerate(RANGES):
        p=a.out/f"worker-{i}"
        c=d["read_raw"]((p/"calibration-000.json").read_bytes())
        m=d["read_raw"]((p/"metrics-000.json").read_bytes())
        assert c["first_32_verified"]==32 and not c["fits_840"]
        assert (m["range"],m["new_clips"],m["stop"])==([lo,hi],32,"forecast_840_at_first_32")
    return ceil(old["elapsed_s"])+1

def worker(a,d,h,plan,source,budget,saved):
    start=monotonic()
    spent=spent_seconds(a,d)
    if spent:
        assert a.lane==0
    psha=pin(a,d,plan)
    spool=a.out/f"worker-{a.lane}"
    spool.mkdir(exist_ok=True)
    d["native"].__globals__["AS_CAP"]=MEM*1024**2
    helper,k,g,products,blocks=d["native"](a,plan,source,budget)
    assert blocks==saved["stock"]
    d["immutable"](spool/"stocks.json",d["canonical"](blocks))
    row=plan["whole_windows"][0]
    actual=next(x for x in g["windows"] if (x["s"],x["phase"])==(1,1))
    model=d["row_model"](g,k,actual,row,products)
    M=products[(31,)]
    assert M.bit_length()==3635
    stock=d["validate_stocks"](blocks,plan)
    packed=set(plan["packed_reference_clips"])
    lo,hi=plan["clip_ranges"][a.lane]
    expected={d["tag_name"]("whole",row["key"],i) for i in range(lo,hi)}
    existing={f.name for f in spool.glob("whole-*.json")}
    assert existing<=expected
    resume=0
    new=0
    measurements=[]
    calibration=None
    totals=[0,0,0,0]
    stopped="finished"
    check_lo=lo+(32 if spent else 0)
    check_hi=check_lo+32
    joint_checked=False
    for group in job_batches(lo,hi):
        remaining=[]
        for c in group:
            path=spool/d["tag_name"]("whole",row["key"],c)
            if path.is_file():
                d["verify_record"](path,psha,row,c,"whole",stock)
                resume+=1
            else:
                remaining.append(c)
        if not remaining:
            continue
        if group[0]>=lo+32 and a.lane==1 and not joint_checked:
            if not admitted(a,d,start):
                stopped="joint_forecast_840"
                break
            joint_checked=True
        elapsed=monotonic()-start
        if elapsed+spent>=GUARD-RESERVE:
            stopped="deadline_admission"
            break
        step=monotonic()
        received,stats=compare(a,d,h,helper,k,g,row,model,M,remaining,psha,[31],packed)
        for r in received:
            box=dict(receipt=r,sha256=d["digest"](d["canonical"](r)))
            d["immutable"](spool/d["tag_name"]("whole",row["key"],r["clip"]),d["canonical"](box))
        wall=monotonic()-step
        totals=[x+y for x,y in zip(totals,stats,strict=True)]
        new+=len(remaining)
        if check_lo<=group[0]<check_hi:
            measurements.append((round(wall*1_000_000)*8+len(remaining)-1)//len(remaining))
            if group[-1]==check_hi-1:
                estimate=(hi-group[-1]-1)*max(measurements)//8
                observed_us=round((monotonic()-start+spent)*1_000_000)
                calibration=dict(first_32_verified=32,after_new_clips=new,through_clip=group[-1],
                                 batch_us=measurements,remaining_projected_us=estimate,
                                 elapsed_us=observed_us,
                                 fits_840=observed_us+estimate<FORECAST_LIMIT*1_000_000)
                if spent:
                    calibration.update(mode="serial_fallback",prior_wave_budget_seconds=spent,
                                       calibration_range=[check_lo,check_hi])
                d["immutable"](spool/f"calibration-{a.attempt:03d}.json",d["canonical"](calibration))
                print("CALIBRATION",a.lane,calibration,flush=True)
                if not calibration["fits_840"]:
                    stopped="forecast_840_at_first_32"
                    break
        if new%64==0 or group[-1]==hi-1:
            print("SEALED",a.lane,group[-1],new,round(monotonic()-start,3),flush=True)
    rss=[resource.getrusage(x).ru_maxrss for x in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN)]
    rec=dict(range=[lo,hi],new_clips=new,resumed_clips=resume,elapsed_s=monotonic()-start,
             rss_kib=rss,phase_us=totals,stop=stopped,calibration=calibration)
    d["immutable"](spool/f"metrics-{a.attempt:03d}.json",d["canonical"](rec))
    print("WORKER",a.lane,rec,flush=True)

def launch(a,d,plan):
    pin(a,d,plan)
    spent=spent_seconds(a,d)
    limit(PARENT)
    cpus=sorted(os.sched_getaffinity(0))
    assert len(cpus)>=2
    lanes=tuple(map(int,a.lanes.split(",")))
    assert lanes in ((0,),(1,),(0,1))
    start=monotonic()
    children=[]
    base=[]
    for n in REQUIRED:
        base.extend(("--"+n,str(getattr(a,n.replace("-","_")))))
    try:
        for i,lane in enumerate(lanes):
            path=a.out/f"worker-{lane}-{a.attempt:03d}.log"
            with path.open("x") as f:
                command=[sys.executable,"-IB",__file__,"worker",*base,"--lane",str(lane),"--attempt",str(a.attempt)]
                if spent:
                    command.extend(("--serial-fallback","--lanes","0"))
                children.append(subprocess.Popen(["taskset","-c",str(cpus[i]),*command],
                    stdout=f,stderr=subprocess.STDOUT,start_new_session=True))
        while any(x.poll() is None for x in children) and monotonic()-start<GUARD-2-spent:
            sleep(0.2)
    finally:
        for p in children:
            if p.poll() is None:
                os.killpg(p.pid,signal.SIGTERM)
        for p in children:
            try:
                p.wait(timeout=0.4)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid,signal.SIGKILL)
                p.wait()
    receipt=dict(lanes=list(lanes),return_codes=[p.returncode for p in children],elapsed_s=monotonic()-start)
    if spent:
        receipt.update(prior_wave_budget_seconds=spent,remaining_guard_seconds=GUARD-spent)
    d["immutable"](a.out/f"wave-{a.attempt:03d}.json",d["canonical"](receipt))
    print("WAVE",receipt,flush=True)

REQUIRED=("sample","mount","archive","budget","driver","previous","prior-sign1","prior-sign17","predecessor","out","antecedent","native-source",
          "legacy","legacy-source","packed","packed-source","eight","band-source",
          "six","six-source","six-scan","six-scan-source")

def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("freeze","run","worker"))
    for n in REQUIRED:
        p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--attempt",type=int,default=0)
    p.add_argument("--lane",type=int,choices=(0,1))
    p.add_argument("--lanes",default="0,1")
    p.add_argument("--serial-fallback",action="store_true")
    a=p.parse_args()
    if a.action=="worker":
        limit(MEM,hard=True)
    d,h,plan,source,budget,saved=context(a)
    if a.action=="freeze":
        a.out.mkdir(exist_ok=True)
        d["immutable"](a.out/"plan.json",d["canonical"](plan))
        print("FROZEN",pin(a,d,plan),plan["clip_ranges"],plan["packed_reference_clips"],flush=True)
    elif a.action=="worker":
        worker(a,d,h,plan,source,budget,saved)
    else:
        with (a.out/".run-lock").open("a") as lock:
            flock(lock,LOCK_EX|LOCK_NB)
            launch(a,d,plan)

if __name__=="__main__":
    main()

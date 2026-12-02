#!/usr/bin/env python3
"""Bounded native j=10 (1,1) first-block replay with independently sealed clip receipts."""
from argparse import ArgumentParser
from fcntl import LOCK_EX, LOCK_NB, flock
from hashlib import sha256
from math import gcd, prod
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
PROBES=(0,137,479,480,719,959)
ALT_PROBES=(0,479,480,959)
MAX_HALF=480
PROBE_GUARD=180

MEM=112
PARENT=40
GUARD=900
RESERVE=30

def read_sample(a):
    if a.sample.is_dir():
        assert a.mount.resolve()==a.sample.resolve()
        pinned={"harness.py":"e57fe3be6b014aebed76963a966dc15862e61ee0fcc741263b0ab49c5f2f9979",
                "derive_six_scan.py":"e8a8f0d5988679c4a9d50711b21e79176d3ee4c5b5e4dce8465edca8e9909ef2",
                "six_scan.cpp":"0131b1dd5e887b08676e3544eaf97ba55d3c86ac7501a900d27ac40300219c3b",
                "evidence/plan.json":PLAN_SAMPLE,"evidence/exact.json":DATA_SAMPLE}
        for name,check in pinned.items():
            assert sha256((a.sample/name).read_bytes()).hexdigest()==check
        return (a.sample/"evidence/plan.json").read_bytes(),(a.sample/"evidence/exact.json").read_bytes()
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
    plan.update(kind="original j10 (1,1) bounded first block",whole_windows=[row],reference_only=[],
                sampled_harness_sha256=SAMPLE,sampled_exact_sha256=DATA_SAMPLE,
                prior_sign1_sha256=PRIOR_SIGN1,prior_sign17_sha256=PRIOR_SIGN17,
                native_engines=["scan_only_six","standard_eight"],wave_guard_s=GUARD,
                calibration_clips=32,admission_reserve_s=RESERVE,
                concurrent_worker_address_space_mib=MEM,coordinator_address_space_mib=PARENT,
                permitted_production_prefix=[0,960],preflight_probe_clips=list(PROBES),
                preflight_alternate_clips=list(ALT_PROBES))
    if a.action!="preflight":
        ppath=a.out/"preflight.json"
        raw=ppath.read_bytes()
        p=d["read_raw"](raw)
        assert p["key"]==[1,1] and p["rank_sha256"]==sample["rank_sha256"] and p["cover"]==row["cover"]
        assert [r["clip"] for r in p["primary"]]==list(PROBES)
        assert p["sampling_cost"]["serial_pair_clip_us"]==max(r["primary_pair_us"] for r in p["primary"])
        half=select_half(p)
        packed=sorted(set(i for i in PROBES if i<2*half)|{0,half-1,half,2*half-1})
        plan.update(clip_ranges=[[0,half],[half,2*half]],packed_reference_clips=packed,
                    preflight_sha256=d["digest"](raw))
    return d,h,plan,source,budget,saved

def select_half(p):
    # Budget two-way contention at twice the slowest observed serial
    # native pair plus scalar cost, with a 60s setup allowance.
    us=p["sampling_cost"]["serial_pair_clip_us"]
    assert us>0
    n=((GUARD-RESERVE-60)*1_000_000//(2*us))//8*8
    assert n>=32
    return min(MAX_HALF,n)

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
    assert 0<=a<b<=2*MAX_HALF and (b-a)%8==0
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

def preflight(a,d,h,plan,source,budget,saved):
    start=monotonic()
    a.out.mkdir(exist_ok=True)
    helper,k,g,products,blocks=d["native"](a,plan,source,budget)
    assert blocks==saved["stock"]
    row=plan["whole_windows"][0]
    model=d["row_model"](g,k,next(x for x in g["windows"] if (x["s"],x["phase"])==(1,1)),row,products)
    edges=[set(edge) for edge in row["cover"]["edges"]]
    covers={key for key in products if all(set(key)&e for e in edges)}
    minimal=sorted(key for key in covers if not any(set(v)<set(key) for v in covers))
    assert minimal==[(30,33),(31,)]
    # Independently check the first and final physical endpoints without
    # scanning the original final clip outside the allowed prefix.
    first,u0,e0=d["endpoints"](row,0)
    last,u1,e1=d["endpoints"](row,16000)
    assert first[0]==0 and last[-1]==row["native"][-1]-1
    primary=[]
    alternate=[]
    for i in PROBES:
        assert monotonic()-start<PROBE_GUARD-15
        begin=monotonic()
        [r],times=compare(a,d,h,helper,k,g,row,model,products[(31,)],[i],None,[31],PROBES)
        # The serialized pair time includes request preparation, all scalar
        # checks, hashes and framing; the direct packed elapsed is removed.
        r["primary_pair_us"]=max(1,round((monotonic()-begin)*1e6)-times[3])
        r["timings_us"]=times
        primary.append(r)
        if i in ALT_PROBES:
            [alt],ticks=compare(a,d,h,helper,k,g,row,model,products[(30,33)],[i],None,[30,33],PROBES)
            assert (r["index"],r["u"],r["e"],r["stream_hashes"],r["physical_u_tag_sha256"])==(
                    alt["index"],alt["u"],alt["e"],alt["stream_hashes"],alt["physical_u_tag_sha256"])
            alt["timings_us"]=ticks
            alternate.append(alt)
        print("PREFLIGHT",i,r["terminal"],r["primary_pair_us"],flush=True)
    rss=[resource.getrusage(x).ru_maxrss for x in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN)]
    result=dict(key=[1,1],rank_sha256=plan["rank_sha256"],cover=row["cover"],
                minimal_covers=[dict(blocks=list(key),modulus_bits=products[key].bit_length()) for key in minimal],
                literal_whole_bounds={"index":[first[0],last[-1]],"u":[u0[0],u1[-1]],"e":[e0[0],e1[-1]]},
                primary=primary,alternate=alternate,stock=blocks,
                sampling_cost={"serial_pair_clip_us":max(r["primary_pair_us"] for r in primary),
                               "contention_factor":2,"setup_budget_s":60},
                rss_kib=rss,elapsed_s=monotonic()-start)
    d["immutable"](a.out/"preflight.json",d["canonical"](result))
    print("PREFLIGHT_COMPLETE",select_half(result),d["digest"](d["canonical"](result)),flush=True)

def seed(a,d,plan):
    p=d["read_raw"]((a.out/"preflight.json").read_bytes())
    psha=pin(a,d,plan)
    packed=set(plan["packed_reference_clips"])
    for lane,(lo,hi) in enumerate(plan["clip_ranges"]):
        spool=a.out/f"worker-{lane}"
        spool.mkdir(exist_ok=True)
        d["immutable"](spool/"stocks.json",d["canonical"](p["stock"]))
        for original in p["primary"]:
            i=original["clip"]
            if lo<=i<hi:
                r={k:v for k,v in original.items() if k not in ("primary_pair_us","timings_us")}
                assert i in packed
                r["plan_sha256"]=psha
                box=dict(receipt=r,sha256=d["digest"](d["canonical"](r)))
                f=spool/d["tag_name"]("whole",[1,1],i)
                d["immutable"](f,d["canonical"](box))

def worker(a,d,h,plan,source,budget,saved):
    start=monotonic()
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
        elapsed=monotonic()-start
        if elapsed>=GUARD-RESERVE:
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
        if group[0]<lo+32:
            measurements.append((round(wall*1_000_000)*8+len(remaining)-1)//len(remaining))
            if group[-1]==lo+31:
                estimate=(hi-group[-1]-1)*max(measurements)//8
                calibration=dict(first_32_verified=32,after_new_clips=new,through_clip=group[-1],
                                 batch_us=measurements,remaining_projected_us=estimate,
                                 elapsed_us=round((monotonic()-start)*1_000_000),
                                 fits_guard_with_reserve=monotonic()-start+estimate/1e6<GUARD-RESERVE)
                d["immutable"](spool/f"calibration-{a.attempt:03d}.json",d["canonical"](calibration))
                print("CALIBRATION",a.lane,calibration,flush=True)
        if new%64==0 or group[-1]==hi-1:
            print("SEALED",a.lane,group[-1],new,round(monotonic()-start,3),flush=True)
    rss=[resource.getrusage(x).ru_maxrss for x in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN)]
    rec=dict(range=[lo,hi],new_clips=new,resumed_clips=resume,elapsed_s=monotonic()-start,
             rss_kib=rss,phase_us=totals,stop=stopped,calibration=calibration)
    d["immutable"](spool/f"metrics-{a.attempt:03d}.json",d["canonical"](rec))
    print("WORKER",a.lane,rec,flush=True)

def launch(a,d,plan):
    pin(a,d,plan)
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
                children.append(subprocess.Popen(["taskset","-c",str(cpus[i]),*command],
                    stdout=f,stderr=subprocess.STDOUT,start_new_session=True))
        while any(x.poll() is None for x in children) and monotonic()-start<GUARD-2:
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
    d["immutable"](a.out/f"wave-{a.attempt:03d}.json",d["canonical"](receipt))
    print("WAVE",receipt,flush=True)

def fold(a,d,plan):
    limit(256)
    pin(a,d,plan)
    dest=a.fold_out if a.fold_out else a.out/"fold"
    dest.mkdir(exist_ok=True)
    dst=dest/"spool"
    dst.mkdir(exist_ok=True)
    d["immutable"](dest/"plan.json",d["canonical"](plan))
    row=plan["whole_windows"][0]
    seen=set()
    for i,(lo,hi) in enumerate(plan["clip_ranges"]):
        spool=a.out/f"worker-{i}"
        available={p.name for p in spool.glob("whole-*.json")}
        assert not seen&available
        assert available<={d["tag_name"]("whole",row["key"],j) for j in range(lo,hi)}
        seen|=available
        if (spool/"stocks.json").is_file():
            d["immutable"](dest/"stocks.json",(spool/"stocks.json").read_bytes())
        for n in sorted(available):
            f=dst/n
            if not f.exists():
                os.link(spool/n,f)
            assert f.read_bytes()==(spool/n).read_bytes()
    assert seen=={f.name for f in dst.glob("whole-*.json")}
    assert (dest/"stocks.json").is_file()
    a.out=dest
    d["fold"](a,plan)

REQUIRED=("sample","mount","archive","budget","driver","previous","prior-sign1","prior-sign17","out","antecedent","native-source",
          "legacy","legacy-source","packed","packed-source","eight","band-source",
          "six","six-source","six-scan","six-scan-source")

def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("preflight","freeze","run","worker","fold"))
    for n in REQUIRED:
        p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--attempt",type=int,default=0)
    p.add_argument("--lane",type=int,choices=(0,1))
    p.add_argument("--lanes",default="0,1")
    p.add_argument("--fold-out",type=Path)
    a=p.parse_args()
    if a.action=="worker":
        limit(MEM,hard=True)
    if a.action=="preflight":
        limit(224,hard=True)
    d,h,plan,source,budget,saved=context(a)
    if a.action=="preflight":
        preflight(a,d,h,plan,source,budget,saved)
    elif a.action=="freeze":
        a.out.mkdir(exist_ok=True)
        d["immutable"](a.out/"plan.json",d["canonical"](plan))
        seed(a,d,plan)
        print("FROZEN",pin(a,d,plan),plan["clip_ranges"],plan["packed_reference_clips"],flush=True)
    elif a.action=="worker":
        worker(a,d,h,plan,source,budget,saved)
    elif a.action=="fold":
        fold(a,d,plan)
    else:
        with (a.out/".run-lock").open("a") as lock:
            flock(lock,LOCK_EX|LOCK_NB)
            launch(a,d,plan)

if __name__=="__main__":
    main()

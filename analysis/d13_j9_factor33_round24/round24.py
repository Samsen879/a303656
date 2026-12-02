#!/usr/bin/env python3
"""Deterministic continuation of the eight authenticated block-33 lanes."""
from argparse import ArgumentParser
from contextlib import redirect_stdout
from fcntl import LOCK_EX, LOCK_NB, flock
from hashlib import sha256
from io import StringIO
from json import dumps, loads
from math import ceil, gcd
from pathlib import Path
from re import fullmatch
from runpy import run_path
from sys import path as sys_path
from time import monotonic_ns
from types import SimpleNamespace

SOURCE="813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1"
PRIOR={
    "lanes.py":"cc3c7e8805c10ef96f1c667c9d1c7c6179507e4d7bc7c6a7d802ff5c52ab2d21",
    "public.py":"18a06cccb94112da69a8a6cfdaf41b25c330db232541b54bdb69fef2cd921e6d",
    "plan.json":"5c71402162e87f28e510d1766890c56cf50e5122e8a6fd4216a6605c83f4d799",
    "fold.json":"0caa84b23b70de9513fb579f520508d85857a80018b0c473268cd0747bce279b",
    "measurements.json":"7ab4e7ba86a0b8fc351c9c7582c13b19c55e831bddd746560afbae3732f748c6",
}
START_NS=monotonic_ns()
DEGREE=8192
WIDTH=DEGREE**2
CAP=384*1024**2
COUNT=24
ORDER=(2,13,12,5,4,15,3,14)


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(d):
    return (dumps(d,sort_keys=True,separators=(",",":"))+"\n").encode()


def emit(d):
    print(canonical(d).decode(),end="",flush=True)


def plan_lanes(b,f):
    need(tuple(lane["x_mod17"] for lane in b["lanes"])==ORDER,"wrong pinned lane order")
    lanes={l["x_mod17"]:l for l in b["lanes"]}
    endpoints={}
    for r in ORDER:
        past=f["lanes"][str(r)]
        end=sum(hi-lo for lo,hi in past["coverage"])
        need(past["coverage"]==([[0,end]] if end else []) and
             past["gaps"]==[[end,lanes[r]["count"]]],"nonprefix carry-in")
        endpoints[r]=end
    need([endpoints[r] for r in ORDER]==[2*WIDTH,*([WIDTH]*5),0,0],"wrong start indices")
    seeds=tuple((r,"initial") for r in (3,14))
    turn=tuple((ORDER[i%8],"round_robin") for i in range(COUNT-2))
    slots=[]
    for i,(r,kind) in enumerate(seeds+turn):
        lane=lanes[r]
        lo=endpoints[r]
        hi=min(lo+WIDTH,lane["count"])
        n=hi-lo
        x,z=lane["first"]+lo*lane["step"],lane["first"]+(hi-1)*lane["step"]
        need(x%17==z%17==r and n//DEGREE>=2 and n>0,"wrong or too small scheduled tile")
        slots.append(dict(tile=i,kind=kind,x_mod17=r,degree=DEGREE,indices=[lo,hi],addresses=n,
                          first=x,last=z,step=lane["step"]))
        endpoints[r]=hi
    return dict(phase=9,key=[1,17],block=33,degree=DEGREE,pinned_lane_order=ORDER,slots=slots,
                carry_covered=f["covered_count"],carry_remaining=f["remaining_addresses"],
                previous_source_sha256=SOURCE,previous_fold_sha256=PRIOR["fold.json"],
                next_cursor=dict(x_mod17=ORDER[(COUNT-2)%8],index=endpoints[ORDER[(COUNT-2)%8]],
                                 round_robin_slot=(COUNT-2)%8))


def authenticate(args):
    for name,pin in PRIOR.items():
        need(digest((args.prior/name).read_bytes())==pin,f"wrong carry-in: {name}")
    sys_path.insert(0,str(args.prior))
    module=SimpleNamespace(**run_path(str(args.prior/"lanes.py")))
    base=module.authenticate()
    old,a,m,b,first_product,low,_=base
    need(m.bit_length()==4074 and old.CAP==CAP and low["admitted"],"wrong prior resource profile")
    inherited_plan=module.layout(b,low)
    need(canonical(inherited_plan)==(args.prior/"plan.json").read_bytes()
         and inherited_plan["degree"]==DEGREE and not inherited_plan["high"]["admitted"],
         "wrong calibrated degree")
    blob=StringIO()
    base_paths=[args.prior/f"tile-{i:02d}.json" for i in range(6)]
    with redirect_stdout(blob):
        module.fold(SimpleNamespace(receipts=base_paths),base,inherited_plan)
    fraw=blob.getvalue().encode()
    need(fraw==(args.prior/"fold.json").read_bytes(),"carry-in exact fold differs")
    f=loads(fraw)
    need(f["covered_count"]==469762048 and f["remaining_addresses"]==10242067015
         and f["whole_branch_gcd"] is None and f["covered_gcd"]==1,"wrong carry summary")
    carry_product=first_product
    for path in base_paths:
        tile=loads(path.read_bytes())
        carry_product=carry_product*int(tile["primary"]["product_hex"],16)%m
    need(gcd(carry_product,m)==1 and
         digest(format(carry_product,"x").encode())==f["covered_product_sha256"],
         "wrong inherited numeric product")
    hist=loads((args.prior/"measurements.json").read_bytes())
    need(len(hist["seals"])==6 and len(hist["evaluations"])==30
         and hist["peak_engine_rss_kib"]==141264 and 8.52<hist["longest_tile_seconds"]<8.54,
         "wrong measured guard baseline")
    return module,old,a,m,b,f,carry_product,hist["longest_tile_seconds"],plan_lanes(b,f)


def identity(a,m,p,t):
    need(type(t) is int and 0<=t<COUNT,"tile out of admitted 24")
    return dict(**p["slots"][t],block=33,phase=9,key=[1,17],plan_sha256=digest(canonical(p)),
                prior_fold_sha256=PRIOR["fold.json"],projection_sha256=a["projection_sha256"],
                modulus_sha256=digest(format(m,"x").encode()))


def inspect(state,r):
    module,_,a,m,_,_,_,_,p=state
    h=identity(a,m,p,r["tile"])
    need(all(r[k]==v for k,v in h.items()),"wrong tile identity or interval")
    x,s,n=h["first"],h["step"],h["addresses"]
    prim=module.check_result(m,x,s,DEGREE,n,r["primary"])
    parts=r["quarters"]
    need([q["index_mod4"] for q in parts]==list(range(4)),"retile classes are incomplete")
    folded,count=1,0
    for j,q in enumerate(parts):
        terms=(n+3-j)//4
        need(q["addresses"]==terms and j+4*(terms-1)<n<=j+4*terms,"wrong exact class endpoints")
        count+=terms
        folded=folded*module.check_result(m,x+j*s,4*s,DEGREE//2,terms,q)%m
    need(count==n and folded==prim,"retile and primary differ")
    return prim


def verified_prefix(state,directory):
    paths=sorted(p for p in directory.glob("tile-*.json") if fullmatch(r"tile-[0-9]{2}\.json",p.name))
    for i,path in enumerate(paths):
        raw=path.read_bytes()
        r=loads(raw)
        need(path.name==f"tile-{i:02d}.json" and r["tile"]==i and canonical(r)==raw,
             "resume receipts are not an exact canonical schedule prefix")
        inspect(state,r)
    return len(paths)


def run_batch(args,state):
    module,old,_,m,_,_,_,longest,p=state
    need(args.out.is_dir(),"output directory must already exist")
    with (args.out/"serial.lock").open("a") as lock:
        flock(lock,LOCK_EX|LOCK_NB)
        need(not list(args.out.glob("stop-*.json")) and not list(args.out.glob("*-unsealed-*.json")),
             "previous nonunit, pressure or check stop needs review")
        i=verified_prefix(state,args.out)
        path=args.out/"lease.json"
        boot=Path("/proc/sys/kernel/random/boot_id").read_text().strip()
        if not path.exists():
            need(i==0,"missing original lease for existing receipts")
            old.save(path,dict(boot_id=boot,end_monotonic_ns=START_NS+args.lease*10**9,
                               initial_seconds=args.lease,plan_sha256=digest(canonical(p))))
        lease=loads(path.read_bytes())
        need(lease["boot_id"]==boot and lease["plan_sha256"]==digest(canonical(p))
             and 0<lease["initial_seconds"]<=900,"wrong original guard or host")
        end=min(lease["end_monotonic_ns"],START_NS+args.lease*10**9)
        emit(dict(start=i,admitted_degree=DEGREE,lease_seconds=lease["initial_seconds"],total_slots=COUNT))
        for t in range(i,COUNT):
            left=(end-monotonic_ns())/10**9
            if left<max(60,ceil(4*longest))+30:
                emit(dict(stop="guard",first_unsealed=t,cursor=p["slots"][t]))
                return
            r=identity(state[2],m,p,t)
            r["quarters"]=[]
            x,s,n=r["first"],r["step"],r["addresses"]
            began=monotonic_ns()
            for j in range(-1,4):
                seconds=int((end-monotonic_ns())/10**9-30)
                if seconds<1:
                    emit(dict(stop="guard",first_unsealed=t,cursor=p["slots"][t]))
                    return
                u,v,d,k=(x,s,DEGREE,n) if j<0 else (x+j*s,4*s,DEGREE//2,(n+3-j)//4)
                try:
                    metric=module.evaluate(args,m,u,v,d,k,min(420,seconds))
                    result=metric.pop("result")
                except Exception as error:
                    old.save(args.out/f"stop-{t:02d}.json",
                             dict(reason="engine_or_exact_check",detail=str(error),cursor=p["slots"][t]))
                    raise
                if j<0:
                    r["primary"]=result
                else:
                    r["quarters"].append(dict(index_mod4=j,addresses=k,**result))
                emit(dict(tile=t,role="primary" if j<0 else str(j),degree=d,gcd=result["gcd"],**metric))
                if result["gcd"]!=1 or metric["engine_peak_rss_kib"]>=(220 if j<0 else 128)*1024:
                    reason="nonunit" if result["gcd"]!=1 else "memory"
                    old.save(args.out/f"tile-{t:02d}-unsealed-{reason}.json",r)
                    emit(dict(stop=reason,first_unsealed=t,cursor=p["slots"][t],role=j,
                              factors=[dict(term=u+v*i,gcd=k) for i,k in result["hits"]]))
                    return
            try:
                inspect(state,r)
            except ValueError as error:
                old.save(args.out/f"stop-{t:02d}.json",dict(reason="failed_final_check",detail=str(error),
                                                            cursor=p["slots"][t]))
                raise
            target=args.out/f"tile-{t:02d}.json"
            old.save(target,r)
            elapsed=(monotonic_ns()-began)/10**9
            longest=max(longest,elapsed)
            emit(dict(tile=t,elapsed_tile_seconds=elapsed,receipt_sha256=digest(target.read_bytes()),
                      product_sha256=r["primary"]["product_sha256"]))


def fold(paths,state):
    _,_,_,m,b,f,product,_,p=state
    entries={r:list(l["receipts"]) for r,l in f["lanes"].items()}
    pins={}
    for path in paths:
        raw=path.read_bytes()
        r=loads(raw)
        i=str(r["tile"])
        need(i not in pins and raw==canonical(r),"duplicate or noncanonical receipt")
        product=product*inspect(state,r)%m
        pins[i]=digest(raw)
        entries[str(r["x_mod17"])].append(dict(indices=r["indices"],receipt_sha256=pins[i]))
    coverage=0
    lanes={}
    for lane in b["lanes"]:
        r=str(lane["x_mod17"])
        rows=sorted(entries[r],key=lambda e:e["indices"])
        cursor=0
        merged=[]
        gaps=[]
        for e in rows:
            lo,hi=e["indices"]
            need(cursor<=lo<hi<=lane["count"],"overlap or out-of-lane interval")
            if cursor<lo:
                gaps.append([cursor,lo])
            if merged and merged[-1][1]==lo:
                merged[-1][1]=hi
            else:
                merged.append([lo,hi])
            cursor=hi
        if cursor<lane["count"]:
            gaps.append([cursor,lane["count"]])
        lanes[r]=dict(coverage=merged,gaps=gaps,receipts=rows,lane_count=lane["count"])
        coverage+=sum(hi-lo for lo,hi in merged)
    first_missing=next((i for i in range(COUNT) if str(i) not in pins),None)
    next_cursor=p["slots"][first_missing] if first_missing is not None else p["next_cursor"]
    need(gcd(product,m)==1 and coverage<b["lane_total"],"incorrect bounded results")
    return dict(phase=9,key=[1,17],block=33,degree=DEGREE,lanes=lanes,covered_count=coverage,
                remaining_addresses=b["lane_total"]-coverage,covered_gcd=1,whole_branch_gcd=None,
                covered_product_sha256=digest(format(product,"x").encode()),tile_sha256=pins,
                next_cursor=next_cursor,signed_window_status="unresolved")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("plan","run","fold","cursor"))
    p.add_argument("--prior",type=lambda v:Path(v).resolve(),required=True)
    p.add_argument("--binary",type=lambda v:Path(v).resolve())
    p.add_argument("--out",type=Path)
    p.add_argument("--lease",type=int,default=900)
    p.add_argument("--receipts",type=Path,nargs="*",default=[])
    a=p.parse_args()
    need(0<a.lease<=900,"lease exceeds the authorized guard")
    state=authenticate(a)
    if a.mode=="plan":
        emit(state[-1])
    elif a.mode=="run":
        run_batch(a,state)
    elif a.mode=="cursor":
        i=verified_prefix(state,a.out)
        p=state[-1]
        emit(dict(sealed_prefix=i,next_cursor=p["slots"][i] if i<COUNT else p["next_cursor"]))
    else:
        emit(fold(a.receipts,state))

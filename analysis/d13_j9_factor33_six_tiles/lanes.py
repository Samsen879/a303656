#!/usr/bin/env python3
"""Conservatively admit and seal a small disjoint batch on the block-33 lanes."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps,loads
from math import ceil,gcd
from pathlib import Path
from resource import RUSAGE_CHILDREN,getrusage
from runpy import run_path
from subprocess import run
from sys import executable,stdin
from time import monotonic
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parent
OLD=ROOT/"ancestor"
PINS={
    "first.py":"1327d45e5b8224fe0f388f89bce86fdfa11b738db48accaf5fe1cbf1d490e3e3",
    "scope.json":"461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
    "tile.json":"99f1a075f3649ba6f17c7832062958d057c70e69a42c76aa8eab67cfcfa334ef",
    "measurements.json":"3f2568bb42431d0cfdea080313e93c15b9d0514b1ea04d4edfdfbaf83cae7583",
    "plan.json":"e17de1103b9b200504bf5d8eb6f0ebb81b0fe4d96508c1e0ca300c8b79df8730",
    "memory.txt":"ab33edbf8627b073ff1a1ef57a8af33b4ba15f976e88da497a0a70af2b9da938",
    "verify.json":"9ab0ff777d19d2e12d24da9611c87762e6a9baa429ee89250df176f2f7294c34",
    "progression_seams.cpp":"05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f",
    "public.py":"18a06cccb94112da69a8a6cfdaf41b25c330db232541b54bdb69fef2cd921e6d",
}
CAP=384*1024**2
CARRY=8192**2
COUNT=6


def need(ok,why):
    if not ok:
        raise ValueError(why)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(d):
    return (dumps(d,sort_keys=True,separators=(",",":"))+"\n").encode()


def emit(d):
    print(canonical(d).decode(),end="",flush=True)


def authenticate():
    for name,sha in PINS.items():
        need(digest((OLD/name).read_bytes())==sha,f"bad inherited file {name}")
    need(digest((ROOT/"public.py").read_bytes())==PINS["public.py"],"bad local arithmetic module")
    old=SimpleNamespace(**run_path(str(OLD/"first.py")))
    a,m,b=old.scope()
    need(canonical(b)==(OLD/"scope.json").read_bytes() and m.bit_length()==4074
         and b["lane_total"]==10711829063 and len(b["lanes"])==8,"wrong signed CRT scope")
    carry=loads((OLD/"tile.json").read_bytes())
    v=old.inspect(a,m,b,carry)
    prior=loads((OLD/"verify.json").read_bytes())
    need(gcd(v,m)==prior["gcd"]==1 and prior["receipt_sha256"]==PINS["tile.json"]
         and carry["indices"]==[0,CARRY] and carry["x_mod17"]==2,"incorrect inherited tile")
    mem=old.memory()
    need(mem["admitted"] and canonical(mem)==(OLD/"plan.json").read_bytes(),"incorrect lower-degree model")
    history=loads((OLD/"measurements.json").read_bytes())
    need(history["peak_engine_rss_kib"]==141264 and 7.87<history["engine_seconds"]<7.89,
         "incorrect measured calibration")
    return old,a,m,b,v,mem,history["engine_seconds"]


def memory16384():
    shapes,words,vm,rss=map(int,(ROOT/"memory16384.txt").read_text().split())
    need(shapes==28 and words==4194432 and 0<rss<=vm and vm*1024<CAP,
         "bad high-degree memory-only probe")
    coef=(5*16384+32)*(16+4*((4074+63)//64+1)*8+64)
    prediction=1024*vm+coef+8*words+48*1024**2
    return dict(shapes=shapes,packed_product_words=words,probe_vm_peak_kib=vm,probe_rss_peak_kib=rss,
                coefficient_bytes=coef,predicted_bytes=prediction,cap_bytes=CAP,
                admitted=prediction<=CAP-16*1024**2)


def layout(b,low):
    high=memory16384()
    degree=16384 if high["admitted"] else 8192
    tails={}
    for lane in b["lanes"]:
        r=lane["x_mod17"]
        start=CARRY if r==2 else 0
        full,tail=divmod(lane["count"]-start,degree**2)
        offset=start+full*degree**2
        tails[str(r)]=dict(full_tiles=full,shortened=[offset,lane["count"]],addresses=tail,
                           quarters=[(tail+3-j)//4 for j in range(4)])
    order=[lane["x_mod17"] for lane in b["lanes"][:COUNT]]
    need(order==[2,13,12,5,4,15],"lane schedule changed")
    return dict(degree=degree,high=high,lower_baseline=low,lane_order=order,
                carry_interval=[0,CARRY],future_shortened_geometry=tails)


def geometry(b,p,i):
    need(type(i) is int and 0<=i<COUNT,"outside admitted six-tile scope")
    r=p["lane_order"][i]
    lane=next(l for l in b["lanes"] if l["x_mod17"]==r)
    d=p["degree"]
    lo=CARRY if r==2 else 0
    hi=min(lo+d*d,lane["count"])
    n=hi-lo
    s=lane["step"]
    x,z=lane["first"]+s*lo,lane["first"]+s*(hi-1)
    need(s==279072 and x%17==z%17==r and x%16416==z%16416==1
         and n//d>=2 and all(((n+3-j)//4)//(d//2)>=2 for j in range(4)),
         "incorrect or unsupported shortened lane tile")
    return dict(tile=i,block=33,phase=9,key=[1,17],x_mod17=r,degree=d,indices=[lo,hi],
                addresses=n,first=x,last=z,step=s,prior_tile_sha256=PINS["tile.json"],
                scope_sha256=PINS["scope.json"],plan_sha256=digest(canonical(p)))


def check_result(m,x,s,d,n,r):
    groups,tail=divmod(n,d)
    v=int(r["product_hex"],16)
    need(0<=v<m and gcd(v,m)==r["gcd"]==1 and r["hits"]==[]
         and (r["groups"],r["tail"])==(groups,tail)
         and digest(format(v,"x").encode())==r["product_sha256"],"wrong product, gcd or geometry")
    need(len(r["seams"])==2 and groups>=2,"missing endpoint group")
    for recorded,(lo,hi) in zip(r["seams"],((0,d),((groups-1)*d,n))):
        scalar=1
        for i in range(lo,hi):
            scalar=scalar*(x+s*i)%m
        expected=dict(indices=[lo,hi],first=x+s*lo,last=x+s*(hi-1),
                      product_sha256=digest(format(scalar,"x").encode()))
        need(recorded==expected,"wrong scalar seam")
    return v


def inspect(m,b,p,r):
    h=geometry(b,p,r["tile"])
    need(all(r[k]==v for k,v in h.items()),"wrong numeric receipt scope")
    x,s,d,n=h["first"],h["step"],h["degree"],h["addresses"]
    main=check_result(m,x,s,d,n,r["primary"])
    parts=r["quarters"]
    need([q["index_mod4"] for q in parts]==list(range(4)),"bad retile partition")
    folded=1
    count=0
    for j,q in enumerate(parts):
        terms=(n+3-j)//4
        need(q["addresses"]==terms and j+4*(terms-1)<n<=j+4*terms,"bad class endpoints")
        count+=terms
        folded=folded*check_result(m,x+j*s,4*s,d//2,terms,q)%m
    need(count==n and main==folded,"four exact retiles disagree")
    return main


def worker(args):
    q=loads(stdin.read())
    m,x,s,d,n=q["m"],q["x"],q["s"],q["d"],q["n"]
    groups,tail=divmod(n,d)
    need(m.bit_length()==4074 and d in (4096,8192,16384) and 2<=groups<=d
         and n<=d*d and q["seconds"]>=1,"unapproved worker geometry")
    start=monotonic()
    p=run(["prlimit",f"--as={CAP}:{CAP}","--",str(args.binary.resolve())],
          input=f"{m} {x} {s} {n} {d}\n",capture_output=True,text=True,timeout=q["seconds"])
    elapsed=monotonic()-start
    peak=getrusage(RUSAGE_CHILDREN).ru_maxrss
    need(p.returncode==0 and not p.stderr,f"engine exit {p.returncode} RSS {peak}: {p.stderr!r}")
    lines=p.stdout.splitlines()
    need(len(lines)>=3,"incomplete engine output")
    tag,terms,degree,g,t,common,residue=lines[-1].split()
    need((tag,int(terms),int(degree),int(g),int(t))==("END",n,d,groups,tail),
         "engine geometry differs")
    common,value=int(common),int(residue,16)
    need(0<=value<m and gcd(value,m)==common,"engine gcd differs")
    hits=[]
    for line in lines[2:-1]:
        tag,i,f=line.split()
        i,f=int(i),int(f)
        need(tag=="HIT" and 0<=i<n and gcd(x+s*i,m)==f>1,"false hit")
        hits.append([i,f])
    need(bool(hits)==(common!=1) and len({i for i,_ in hits})==len(hits),"missing or repeated hit")
    seams=[]
    for line,(lo,hi) in zip(lines[:2],((0,d),((groups-1)*d,n))):
        tag,u,v,product=line.split()
        need((tag,int(u),int(v))==("SEAM",lo,hi),"wrong seam shape")
        seams.append(dict(indices=[lo,hi],first=x+s*lo,last=x+s*(hi-1),
                          product_sha256=digest(product.encode())))
    r=dict(groups=groups,tail=tail,gcd=common,hits=hits,seams=seams,
           product_hex=residue,product_sha256=digest(residue.encode()))
    if common==1:
        check_result(m,x,s,d,n,r)
    emit(dict(result=r,engine_seconds=elapsed,engine_peak_rss_kib=peak,cap_bytes=CAP))


def evaluate(args,m,x,s,d,n,seconds):
    cmd=[executable,"-B",str(ROOT/"lanes.py"),"worker","--binary",str(args.binary)]
    result=run(cmd,input=canonical(dict(m=m,x=x,s=s,d=d,n=n,seconds=seconds)),
               capture_output=True,timeout=seconds+8)
    need(result.returncode==0,result.stderr.decode(errors="replace"))
    return loads(result.stdout)


def calculate(args,state,p):
    start=monotonic()
    old,_,m,b,_,_,longest=state
    need(args.out.is_dir() and not any(args.out.glob("tile-*.json")),"output already occupied")
    emit(dict(admitted_degree=p["degree"],lane_order=p["lane_order"],lease_seconds=args.lease))
    for i in range(COUNT):
        if args.lease-(monotonic()-start)<max(60,ceil(4*longest))+30:
            emit(dict(stop="guard",first_unsealed=i))
            return
        began=monotonic()
        h=geometry(b,p,i)
        r=dict(**h,quarters=[])
        x,s,d,n=h["first"],h["step"],h["degree"],h["addresses"]
        for j in range(-1,4):
            left=int(args.lease-(monotonic()-start)-30)
            if left<1:
                emit(dict(stop="guard",first_unsealed=i))
                return
            u,t,v,k=(x,s,d,n) if j<0 else (x+j*s,4*s,d//2,(n+3-j)//4)
            data=evaluate(args,m,u,t,v,k,min(420,left))
            result=data.pop("result")
            if j<0:
                r["primary"]=result
            else:
                r["quarters"].append(dict(index_mod4=j,addresses=k,**result))
            emit(dict(tile=i,role="primary" if j<0 else str(j),degree=v,gcd=result["gcd"],**data))
            threshold={16384:320,8192:220,4096:128}[v]*1024
            if result["gcd"]!=1 or data["engine_peak_rss_kib"]>=threshold:
                reason="nonunit" if result["gcd"]!=1 else "memory"
                old.save(args.out/f"tile-{i:02d}-unsealed-{reason}.json",r)
                emit(dict(stop=reason,first_unsealed=i,factors=[dict(term=u+t*j,gcd=f) for j,f in result["hits"]]))
                return
        inspect(m,b,p,r)
        output=args.out/f"tile-{i:02d}.json"
        old.save(output,r)
        elapsed=monotonic()-began
        longest=max(longest,elapsed)
        emit(dict(tile=i,elapsed_tile_seconds=elapsed,receipt_sha256=digest(output.read_bytes()),
                  product_sha256=r["primary"]["product_sha256"]))


def fold(args,state,p):
    _,_,m,b,product,_,_=state
    entries={lane["x_mod17"]:[] for lane in b["lanes"]}
    entries[2]=[dict(indices=[0,CARRY],receipt_sha256=PINS["tile.json"])]
    pins={}
    for path in args.receipts:
        raw=path.read_bytes()
        r=loads(raw)
        i=str(r["tile"])
        need(canonical(r)==raw and i not in pins,"duplicate or noncanonical new tile")
        product=product*inspect(m,b,p,r)%m
        pins[i]=digest(raw)
        entries[r["x_mod17"]].append(dict(indices=r["indices"],receipt_sha256=pins[i]))
    ledger={}
    count=0
    for lane in b["lanes"]:
        r=lane["x_mod17"]
        ordered=sorted(entries[r],key=lambda row:row["indices"])
        cursor=0
        covered=[]
        gaps=[]
        for row in ordered:
            lo,hi=row["indices"]
            need(cursor<=lo<hi<=lane["count"],"overlap or out-of-lane receipt")
            if cursor<lo:
                gaps.append([cursor,lo])
            if covered and covered[-1][1]==lo:
                covered[-1][1]=hi
            else:
                covered.append([lo,hi])
            cursor=hi
        if cursor<lane["count"]:
            gaps.append([cursor,lane["count"]])
        count+=sum(hi-lo for lo,hi in covered)
        ledger[str(r)]=dict(lane_count=lane["count"],coverage=covered,gaps=gaps,receipts=ordered)
    need(count<b["lane_total"] and gcd(product,m)==1,"bad bounded unit fold")
    emit(dict(phase=9,key=[1,17],block=33,degree=p["degree"],lanes=ledger,tile_sha256=pins,
              covered_count=count,remaining_addresses=b["lane_total"]-count,covered_gcd=1,
              covered_product_sha256=digest(format(product,"x").encode()),whole_branch_gcd=None,
              signed_window_status="unresolved"))


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("plan","run","fold","worker"))
    parser.add_argument("--binary",type=Path)
    parser.add_argument("--out",type=Path)
    parser.add_argument("--receipts",type=Path,nargs="*",default=[])
    parser.add_argument("--lease",type=int,default=900)
    a=parser.parse_args()
    need(0<a.lease<=900,"wrong outer lease")
    if a.mode=="worker":
        worker(a)
    else:
        state=authenticate()
        p=layout(state[3],state[5])
        if a.mode=="plan":
            emit(p)
        elif a.mode=="run":
            calculate(a,state,p)
        else:
            fold(a,state,p)

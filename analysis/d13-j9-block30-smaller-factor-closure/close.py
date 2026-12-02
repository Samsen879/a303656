#!/usr/bin/env python3
"""Verify the exact remaining block-30 gap and fold its final certificate."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import ceil, gcd
from pathlib import Path
from resource import RUSAGE_CHILDREN, getrusage
from runpy import run_path
from subprocess import run
from sys import executable, stdin
from time import monotonic
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parent
ANCESTOR=ROOT/"ancestor"
PARENT="7c4df6c8e810e3dcb4a4c13663affbe6486167d912a8a42039b5303933827c62"
PINS={
    "batch.py":"6d9508990a238f2c2bd35f7c8951ca737224c0e5224dbca20f36842de4c93a9b",
    "fold.json":"a1aa7cffc694e9b7289df6d7ee2184dc239b7c383d0c2254ea3c66fa76c5d605",
    "measurements.json":"f7f98cdd551f24e784835c59b58861c37923e85a5635c7df939d113302ef9bbc",
    "public.py":"18a06cccb94112da69a8a6cfdaf41b25c330db232541b54bdb69fef2cd921e6d",
    "progression_seams.cpp":"05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f",
}
CARRY, END, SHORT = 43218108416, 68287915804, 373745436
D=32768
H=D//2
CAP=384*1024**2


def need(ok,message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return sha256(raw).hexdigest()


def canonical(d):
    return (dumps(d,sort_keys=True,separators=(",",":"))+"\n").encode()


def emit(d):
    print(canonical(d).decode(),end="",flush=True)


def authenticate():
    for name,pin in PINS.items():
        need(sha((ANCESTOR/name).read_bytes())==pin,f"wrong ancestor file {name}")
    need(sha((ROOT/"public.py").read_bytes())==PINS["public.py"],"wrong local verifier")
    old=SimpleNamespace(**run_path(str(ANCESTOR/"batch.py")))
    a,m,product,entries,_=old.auth()
    f=loads((ANCESTOR/"fold.json").read_bytes())
    need(f["coverage"]==[[0,CARRY]] and f["gaps"]==[[CARRY,END]] and f["covered_gcd"]==1
         and f["branch_gcd"] is None and len(f["interval_receipts"])==41
         and a["count"]==END,"incorrect inherited scope or frontier")
    cursor=old.START
    for j in range(24):
        raw=(ANCESTOR/f"tile-{j:02d}.json").read_bytes()
        r=loads(raw)
        need(sha(raw)==f["tile_sha256"][str(j)] and raw==canonical(r)
             and r["tile"]==j and r["indices"][0]==cursor,"wrong inherited tile")
        product=product*old.inspect(a,m,r)%m
        cursor=r["indices"][1]
        entries.append(dict(indices=r["indices"],receipt_sha256=sha(raw)))
    need(cursor==CARRY and entries==f["interval_receipts"] and gcd(product,m)==1
         and sha(format(product,"x").encode())==f["covered_product_sha256"],"wrong inherited product")
    metrics=loads((ANCESTOR/"measurements.json").read_bytes())
    need(len(metrics["seals"])==24 and len(metrics["evaluations"])==120
         and metrics["peak_engine_rss_kib"]==190988 and 10.14<metrics["longest_tile_seconds"]<10.15,
         "wrong prior time and memory controls")
    need(CARRY+23*D**2+SHORT==END and SHORT%4==0,"incorrect shortened final arithmetic")
    return old,a,m,product,entries,metrics["longest_tile_seconds"]


def geometry(a,t):
    need(type(t) is int and 0<=t<=23,"unknown tile")
    lo=CARRY+t*D**2
    n=D**2 if t<23 else SHORT
    hi=lo+n
    s=a["step"]
    x,z=a["first"]+s*lo,a["first"]+s*(hi-1)
    need(hi<=END and x%s==z%s==1 and s==5472,"wrong progression bounds")
    return dict(tile=t,degree=D,block=30,phase=9,key=[1,17],indices=[lo,hi],addresses=n,
        first=x,last=z,step=s,block30_sha256=a["modulus_sha256"],projection_sha256=a["projection_sha256"],
        carry_source_sha256=PARENT,carry_fold_sha256=PINS["fold.json"])


def check_result(m,x,s,d,n,r,binary=None):
    groups,tail=divmod(n,d)
    value=int(r["product_hex"],16)
    need(0<=value<m and gcd(value,m)==r["gcd"]==1 and not r["hits"] and
         (r["groups"],r["tail"])==(groups,tail) and
         sha(format(value,"x").encode())==r["product_sha256"],"numeric product or gcd differs")
    need(len(r["seams"])==2 and groups>=2,"missing endpoint groups")
    for recorded,(lo,hi) in zip(r["seams"],((0,d),((groups-1)*d,n))):
        product=1
        for i in range(lo,hi):
            product=product*(x+s*i)%m
        need(recorded==dict(indices=[lo,hi],first=x+s*lo,last=x+s*(hi-1),
                           product_sha256=sha(format(product,"x").encode())),"scalar endpoint differs")
    if binary:
        fresh=call(binary,m,x,s,d,n,420)["result"]
        arithmetic={k:v for k,v in r.items() if k not in ("index_mod4","addresses")}
        need(fresh==arithmetic,"fresh arithmetic does not match compact receipt")
    return value


def inspect(a,m,r,binary=None):
    h=geometry(a,r["tile"])
    need(all(r[k]==v for k,v in h.items()),"wrong receipt scope")
    x,s,n=h["first"],h["step"],h["addresses"]
    whole=check_result(m,x,s,D,n,r["primary"],binary)
    parts=r["quarters"]
    need([part["index_mod4"] for part in parts]==list(range(4)),"bad class list")
    combined=1
    counts=[]
    for j,part in enumerate(parts):
        count=(n+3-j)//4
        need(part["addresses"]==count and j+4*(count-1)<n<=j+4*count,"bad class endpoint")
        counts.append(count)
        combined=combined*check_result(m,x+j*s,4*s,H,count,part,binary)%m
    need(sum(counts)==n and whole==combined,"complete disjoint class retile differs")
    return whole


def worker(args):
    data=loads(stdin.read())
    m,x,s,d,n=data["m"],data["x"],data["s"],data["d"],data["n"]
    need(m.bit_length()==1351 and ((d==D and n in (D**2,SHORT)) or
         (d==H and n in (H**2,SHORT//4))),"wrong authorized worker geometry")
    started=monotonic()
    p=run(["prlimit",f"--as={CAP}:{CAP}","--",str(args.binary.resolve())],
          input=f"{m} {x} {s} {n} {d}\n",text=True,capture_output=True,timeout=data["seconds"])
    elapsed=monotonic()-started
    peak=getrusage(RUSAGE_CHILDREN).ru_maxrss
    need(p.returncode==0 and not p.stderr,f"unsealed arithmetic exit {p.returncode}, RSS {peak}: {p.stderr!r}")
    rows=p.stdout.splitlines()
    need(len(rows)>=3,"missing arithmetic diagnostics")
    tag,terms,degree,groups,tail,g,value=rows[-1].split()
    ng,nt=divmod(n,d)
    need((tag,int(terms),int(degree),int(groups),int(tail))==("END",n,d,ng,nt),
         "shortened worker geometry differs")
    v,g=int(value,16),int(g)
    need(0<=v<m and gcd(v,m)==g,"gcd and arithmetic residue disagree")
    hits=[]
    for row in rows[2:-1]:
        tag,i,h=row.split()
        i,h=int(i),int(h)
        need(tag=="HIT" and 0<=i<n and gcd(x+s*i,m)==h>1,"invalid nonunit term")
        hits.append([i,h])
    need(bool(hits)==(g!=1) and len({i for i,_ in hits})==len(hits),"bad hit list")
    seams=[]
    for row,(lo,hi) in zip(rows[:2],((0,d),((ng-1)*d,n))):
        tag,u,w,residue=row.split()
        need((tag,int(u),int(w))==("SEAM",lo,hi),"wrong scalar seam indices")
        seams.append(dict(indices=[lo,hi],first=x+s*lo,last=x+s*(hi-1),product_sha256=sha(residue.encode())))
    record=dict(gcd=g,hits=hits,groups=ng,tail=nt,seams=seams,
                product_hex=value,product_sha256=sha(value.encode()))
    if g==1:
        check_result(m,x,s,d,n,record)
    emit(dict(result=record,engine_seconds=elapsed,engine_peak_rss_kib=peak,child_cap_bytes=CAP))


def call(binary,m,x,s,d,n,seconds):
    command=[executable,"-B",str(ROOT/"close.py"),"worker","--binary",str(binary)]
    p=run(command,input=canonical(dict(m=m,x=x,s=s,d=d,n=n,seconds=seconds)),
          capture_output=True,timeout=seconds+8)
    need(p.returncode==0,p.stderr.decode(errors="replace"))
    return loads(p.stdout)


def calculate(args):
    started=monotonic()
    old,a,m,_,_,longest=authenticate()
    need(args.out.is_dir() and not any(args.out.glob("tile-*.json")),"output already contains receipts")
    emit(dict(admitted_range=[CARRY,END],carry_receipts=41,lease_seconds=args.lease,longest_carry_tile_seconds=longest))
    for t in range(24):
        left=args.lease-(monotonic()-started)
        if left<max(60,ceil(4*longest))+30:
            emit(dict(stop="insufficient_guard",first_unsealed=t))
            return
        began=monotonic()
        h=geometry(a,t)
        x,s,n=h["first"],h["step"],h["addresses"]
        receipt=dict(**h,quarters=[])
        for j in range(-1,4):
            allowance=int(args.lease-(monotonic()-started)-30)
            if allowance<1:
                emit(dict(stop="guard_reserve",first_unsealed=t))
                return
            first,step,degree,count=(x,s,D,n) if j<0 else (x+j*s,4*s,H,(n+3-j)//4)
            data=call(args.binary,m,first,step,degree,count,min(420,allowance))
            r=data.pop("result")
            if j<0:
                receipt["primary"]=r
            else:
                receipt["quarters"].append(dict(index_mod4=j,addresses=count,**r))
            emit(dict(tile=t,degree=degree,addresses=count,role="primary" if j<0 else str(j),gcd=r["gcd"],**data))
            if r["gcd"]!=1 or data["engine_peak_rss_kib"]>=(256 if j<0 else 192)*1024:
                why="nonunit" if r["gcd"]!=1 else "memory"
                old.save(args.out/f"tile-{t:02d}-unsealed-{why}.json",receipt)
                emit(dict(stop=why,first_unsealed=t))
                return
        inspect(a,m,receipt)
        output=args.out/f"tile-{t:02d}.json"
        old.save(output,receipt)
        elapsed=monotonic()-began
        longest=max(longest,elapsed)
        emit(dict(tile=t,elapsed_tile_seconds=elapsed,receipt_sha256=sha(output.read_bytes()),
                  product_sha256=receipt["primary"]["product_sha256"]))


def fold(args):
    _,a,m,product,entries,_=authenticate()
    pins={}
    for p in args.receipts:
        raw=p.read_bytes()
        r=loads(raw)
        i=str(r["tile"])
        need(raw==canonical(r) and i not in pins,"duplicate or noncanonical receipt")
        product=product*inspect(a,m,r,args.binary)%m
        pins[i]=sha(raw)
        entries.append(dict(indices=r["indices"],receipt_sha256=sha(raw)))
    entries.sort(key=lambda e:e["indices"])
    coverage=[]
    gaps=[]
    cursor=0
    for e in entries:
        lo,hi=e["indices"]
        need(cursor<=lo<hi<=END,"overlapping or out-of-bounds interval")
        if cursor<lo:
            gaps.append([cursor,lo])
        if coverage and coverage[-1][1]==lo:
            coverage[-1][1]=hi
        else:
            coverage.append([lo,hi])
        cursor=hi
    if cursor<END:
        gaps.append([cursor,END])
    whole=not gaps
    need(gcd(product,m)==1 and (not whole or (coverage==[[0,END]] and len(pins)==24)),
         "bad whole fold")
    emit(dict(phase=9,key=[1,17],block=30,coverage=coverage,gaps=gaps,
              covered_count=sum(hi-lo for lo,hi in coverage),covered_gcd=1,
              covered_product_sha256=sha(format(product,"x").encode()),interval_receipts=entries,
              tile_sha256=pins,whole_branch_gcd=1 if whole else None,
              block30_smaller_factor_excluded=whole,remaining_smaller_factor_blocks=[33] if whole else [30,33],
              signed_window_status="unresolved"))


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("run","fold","worker"))
    p.add_argument("--binary",type=Path)
    p.add_argument("--out",type=Path)
    p.add_argument("--lease",type=int,default=900)
    p.add_argument("--receipts",nargs="*",type=Path,default=[])
    a=p.parse_args()
    need(0<a.lease<=900,"unguarded run")
    {"run":calculate,"worker":worker,"fold":fold}[a.mode](a)

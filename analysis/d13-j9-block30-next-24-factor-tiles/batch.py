#!/usr/bin/env python3
"""Authenticate compact carry-in, advance 24 bounded block-30 tiles, or replay the fold."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import ceil, gcd
from os import fsync
from pathlib import Path
from resource import RUSAGE_CHILDREN, getrusage
from subprocess import run
from sys import executable, stdin
from tempfile import NamedTemporaryFile
from time import monotonic

from public import check_eval, verify_arithmetic

ROOT=Path(__file__).resolve().parent
START, END, DEGREE, COUNT = 17448304640, 68287915804, 32768, 24
CAP=384*1024**2
PINS={
    "arithmetic.json":"7d05a375a1f4e9b33ad17b55c4d5660774b38eb4f3506fc4f0127028cf6837b6",
    "carry-fold.json":"62dd92481199fd19996ecda979c524bc43653aaf588c61c796dd8537e1c10347",
    "carry-measurements.json":"244a7e103bddd73284ff5c3a17f2ab2235244dde59b744e6c5aa23032c582a48",
    "progression_seams.cpp":"05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f",
    "public.py":"18a06cccb94112da69a8a6cfdaf41b25c330db232541b54bdb69fef2cd921e6d",
    "plan.json":"b792a808af313f21efc3c8ff78c733983d704f4917544381e8e0b3e47fa0f277",
}


def require(ok,message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return sha256(data).hexdigest()


def canonical(d):
    return (dumps(d,sort_keys=True,separators=(",",":"))+"\n").encode()


def emit(d):
    print(canonical(d).decode(),end="",flush=True)


def auth():
    for name,pin in PINS.items():
        require(sha((ROOT/name).read_bytes())==pin,f"wrong pinned source {name}")
    a=loads((ROOT/"arithmetic.json").read_bytes())
    f=loads((ROOT/"carry-fold.json").read_bytes())
    plan=loads((ROOT/"plan.json").read_bytes())
    stats=loads((ROOT/"carry-measurements.json").read_bytes())
    m=int(a["modulus_hex"],16)
    require(a["phase"]==9 and a["key"]==[1,17] and a["block"]==30 and a["first"]==296728551649
            and a["step"]==5472 and a["count"]==END and m.bit_length()==1351
            and sha(format(m,"x").encode())==a["modulus_sha256"] and pow(3,2736,m)==1
            and all(gcd(pow(3,2736//p,m)-1,m)==1 for p in (2,3,19)),
            "wrong committed block-30 arithmetic")
    require(plan["admitted"] and plan["cap_bytes"]==CAP and plan["predicted_bytes"]<=CAP-16*1024**2
            and stats["peak_engine_rss_kib"]==190936 and len(stats["seals"])==12
            and 11.26<stats["longest_tile_seconds"]<11.28,"measured admission differs")
    entries=f["interval_receipts"]
    require(len(entries)==17 and len(a["carry_pins"])==5 and f["coverage"]==[[0,START]]
            and f["gaps"]==[[START,END]] and f["covered_gcd"]==1 and f["branch_gcd"] is None,
            "carry frontier is displaced")
    coverage=0
    product=1
    for i,e in enumerate(entries):
        if i<5:
            anchor=a["carry_pins"][i]
            path=anchor["file"]
            require(anchor["receipt_sha256"]==e["receipt_sha256"] and anchor["indices"]==e["indices"],
                    "wrong initial five receipts")
        else:
            path=f"prior/tile-{i-5}.json"
            require(f["tile_sha256"][str(i-5)]==e["receipt_sha256"],"wrong prior tile pin")
        raw=(ROOT/path).read_bytes()
        r=loads(raw)
        d=16384 if i==0 else DEGREE
        require(sha(raw)==e["receipt_sha256"] and canonical(r)==raw and e["indices"]==[coverage,coverage+d*d]
                and r["indices"]==e["indices"],"carry interval, bytes or scalar geometry differ")
        product=product*verify_arithmetic(a,m,coverage,d,r,None)%m
        coverage+=d*d
    require(coverage==START and gcd(product,m)==1 and
            sha(format(product,"x").encode())==f["covered_product_sha256"],
            "prior modular fold differs")
    return a,m,product,entries,stats["longest_tile_seconds"]


def shape(a,tile):
    require(type(tile) is int and 0<=tile<COUNT,"tile outside authorized range")
    start=START+tile*DEGREE**2
    stop=start+DEGREE**2
    s=a["step"]
    x,z=a["first"]+start*s,a["first"]+(stop-1)*s
    require(stop<=END and x%s==z%s==1,"wrong literal interval")
    return dict(tile=tile,degree=DEGREE,indices=[start,stop],first=x,last=z,step=s,addresses=DEGREE**2,
                phase=9,key=[1,17],block=30,projection_sha256=a["projection_sha256"],
                block30_sha256=a["modulus_sha256"],carry_fold_sha256=PINS["carry-fold.json"])


def inspect(a,m,r,binary=None):
    h=shape(a,r["tile"])
    require(all(r[k]==v for k,v in h.items()),"wrong new receipt identity")
    return verify_arithmetic(a,m,h["indices"][0],DEGREE,r,binary)


def worker(args):
    q=loads(stdin.read())
    m,x,s,d=q["m"],q["x"],q["s"],q["d"]
    require(m.bit_length()==1351 and d in (32768,16384) and q["seconds"]>=1,
            "wrong numeric process profile")
    t=monotonic()
    proc=run(["prlimit",f"--as={CAP}:{CAP}","--",str(args.binary.resolve())],
             input=f"{m} {x} {s} {d*d} {d}\n",capture_output=True,text=True,timeout=q["seconds"])
    elapsed=monotonic()-t
    peak=getrusage(RUSAGE_CHILDREN).ru_maxrss
    require(proc.returncode==0 and not proc.stderr,
            f"numeric failure {proc.returncode}, {peak} KiB RSS, {proc.stderr!r}")
    rows=proc.stdout.splitlines()
    require(len(rows)>=3,"incomplete numeric output")
    tag,n,degree,groups,tail,common,value=rows[-1].split()
    require((tag,int(n),int(degree),int(groups),int(tail))==("END",d*d,d,d,0),
            "wrong numeric shape")
    common=int(common)
    numeric=int(value,16)
    require(0<=numeric<m and gcd(numeric,m)==common,"inconsistent numeric gcd")
    hits=[]
    for line in rows[2:-1]:
        tag,i,z=line.split()
        i,z=int(i),int(z)
        require(tag=="HIT" and 0<=i<d*d and gcd(x+s*i,m)==z>1,"invalid hit record")
        hits.append([i,z])
    require(bool(hits)==(common!=1) and len({i for i,_ in hits})==len(hits),"ambiguous hit set")
    seams=[]
    for line,(u,v) in zip(rows[:2],((0,d),(d*d-d,d*d))):
        tag,lo,hi,residue=line.split()
        require((tag,int(lo),int(hi))==("SEAM",u,v),"wrong endpoint group")
        seams.append(dict(indices=[u,v],first=x+s*u,last=x+s*(v-1),product_sha256=sha(residue.encode())))
    r=dict(groups=d,tail=0,gcd=common,hits=hits,seams=seams,
           product_hex=value,product_sha256=sha(value.encode()))
    if common==1:
        check_eval(m,x,s,d,r,None)
    emit(dict(result=r,engine_seconds=elapsed,engine_peak_rss_kib=peak,child_cap_bytes=CAP))


def evaluate(args,m,x,s,d,seconds):
    command=[executable,"-B",str(ROOT/"batch.py"),"worker","--binary",str(args.binary)]
    q=canonical(dict(m=m,x=x,s=s,d=d,seconds=seconds))
    p=run(command,input=q,capture_output=True,timeout=seconds+8)
    require(p.returncode==0,p.stderr.decode(errors="replace"))
    return loads(p.stdout)


def save(path,record):
    with NamedTemporaryFile(dir=path.parent,prefix=".unsealed-",delete=False) as f:
        temp=Path(f.name)
        f.write(canonical(record))
        f.flush()
        fsync(f.fileno())
    try:
        path.hardlink_to(temp)
    finally:
        temp.unlink()


def calculate(args):
    begin=monotonic()
    a,m,_,_,longest=auth()
    require(args.out.is_dir() and not any(args.out.glob("tile-*.json")),"existing output or diagnostic")
    emit(dict(admitted_range=[START,START+COUNT*DEGREE**2],carry_receipts=17,
              carry_longest_tile_seconds=longest,lease_seconds=args.lease))
    for i in range(COUNT):
        remaining=args.lease-(monotonic()-begin)
        if remaining<max(60,ceil(4*longest))+30:
            emit(dict(stop="insufficient_guard",first_unsealed=i,seconds_left=remaining))
            return
        started=monotonic()
        h=shape(a,i)
        cert=dict(**h,quarters=[])
        for j in range(-1,4):
            left=int(args.lease-(monotonic()-begin)-30)
            if left<1:
                emit(dict(stop="guard_reserve",first_unsealed=i))
                return
            d=DEGREE if j<0 else DEGREE//2
            x,s=(h["first"],h["step"]) if j<0 else (h["first"]+j*h["step"],4*h["step"])
            data=evaluate(args,m,x,s,d,min(420,left))
            record=data.pop("result")
            if j<0:
                cert["primary"]=record
            else:
                cert["quarters"].append(dict(index_mod4=j,**record))
            emit(dict(tile=i,role="primary" if j<0 else str(j),degree=d,gcd=record["gcd"],**data))
            if record["gcd"]!=1 or data["engine_peak_rss_kib"]>=(256 if j<0 else 192)*1024:
                reason="nonunit" if record["gcd"]!=1 else "memory"
                save(args.out/f"tile-{i:02d}-unsealed-{reason}.json",cert)
                emit(dict(stop=reason,first_unsealed=i))
                return
        inspect(a,m,cert)
        output=args.out/f"tile-{i:02d}.json"
        save(output,cert)
        elapsed=monotonic()-started
        longest=max(longest,elapsed)
        emit(dict(tile=i,elapsed_tile_seconds=elapsed,receipt_sha256=sha(output.read_bytes()),
                  product_sha256=cert["primary"]["product_sha256"]))


def fold(args):
    a,m,product,prior,_=auth()
    entries=list(prior)
    pins={}
    for path in args.receipts:
        raw=path.read_bytes()
        r=loads(raw)
        i=str(r["tile"])
        require(canonical(r)==raw and i not in pins,"duplicate or noncanonical receipt")
        product=product*inspect(a,m,r,args.binary)%m
        pins[i]=sha(raw)
        entries.append(dict(indices=r["indices"],receipt_sha256=sha(raw)))
    coverage=[]
    gaps=[]
    cursor=0
    for e in sorted(entries,key=lambda v:v["indices"]):
        a,b=e["indices"]
        require(cursor<=a<b<=END,"overlap or invalid range")
        if cursor<a:
            gaps.append([cursor,a])
        if coverage and coverage[-1][1]==a:
            coverage[-1][1]=b
        else:
            coverage.append([a,b])
        cursor=b
    if cursor<END:
        gaps.append([cursor,END])
    require(gaps and gcd(product,m)==1,"incorrect bounded unit fold")
    emit(dict(phase=9,key=[1,17],block=30,coverage=coverage,gaps=gaps,
              covered_count=sum(b-a for a,b in coverage),covered_gcd=1,
              covered_product_sha256=sha(format(product,"x").encode()),
              interval_receipts=sorted(entries,key=lambda v:v["indices"]),tile_sha256=pins,
              branch_gcd=None,signed_window_status="unresolved"))


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("run","worker","fold"))
    p.add_argument("--binary",type=Path)
    p.add_argument("--out",type=Path)
    p.add_argument("--lease",type=int,default=900)
    p.add_argument("--receipts",nargs="*",type=Path,default=[])
    args=p.parse_args()
    require(0<args.lease<=900,"lease exceeds 900 seconds")
    {"run":calculate,"worker":worker,"fold":fold}[args.mode](args)

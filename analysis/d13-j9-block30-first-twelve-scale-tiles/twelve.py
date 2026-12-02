#!/usr/bin/env python3
"""Bounded serial continuation of the authenticated block-30 prefix."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from json import loads
from math import ceil, gcd
from pathlib import Path
from runpy import run_path
from time import monotonic
from types import SimpleNamespace
from zipfile import ZipFile

SCALE = "f00003be1a6fb1ec5d70063b29406f08176b8974194f3e0b4637c625420e088e"
FOLD = "ab6f2a7a7a35b47d0335751fef7f22f253c17e3347129d784591a2b53ac272d0"
START, END = 4563402752, 68287915804
D, H, N = 32768, 16384, 12
CAP = 384*1024**2


def need(ok, why):
    if not ok:
        raise ValueError(why)


def digest(raw):
    return sha256(raw).hexdigest()


def preflight(args):
    raw=args.scale_zip.read_bytes()
    need(digest(raw)==SCALE,"wrong scale package")
    with ZipFile(BytesIO(raw)) as archive:
        for n in ("scale.py","fold.json","memory.txt","plan.json","measurements.json",
                  *(f"tile-32768-{i}.json" for i in range(4))):
            need((args.scale_dir/n).read_bytes()==archive.read(n),f"untrusted receipt or source: {n}")
    scale=SimpleNamespace(**run_path(str(args.scale_dir/"scale.py")))
    upper=SimpleNamespace(**vars(args))
    upper.memory=args.scale_dir/"memory.txt"
    old,c,m,b,mask,carry,product,plan=scale.preflight(upper)
    need(m.bit_length()==1351 and c.MEMORY==CAP and plan["admitted"]
         and scale.canonical(plan)==(args.scale_dir/"plan.json").read_bytes()
         and b["factor_intervals"]["30"]["count"]==END and START+N*D**2<END,
         "wrong authenticated numeric profile")
    fr=(args.scale_dir/"fold.json").read_bytes()
    f=loads(fr)
    need(digest(fr)==FOLD and f["coverage"]==[[0,START]] and f["gaps"]==[[START,END]]
         and f["covered_gcd"]==1 and f["branch_gcd"] is None,
         "wrong carry-in fold")
    entries=[dict(indices=carry["indices"],receipt_sha256=digest((args.first_dir/"tile.json").read_bytes()))]
    cursor=carry["indices"][1]
    for i in range(4):
        raw=(args.scale_dir/f"tile-32768-{i}.json").read_bytes()
        r=loads(raw)
        need(r["tile"]==i and r["degree"]==D and r["indices"][0]==cursor
             and digest(raw)==f["tile_sha256"][str(i)],"displaced or changed carry tile")
        product=product*scale.verify(old,c,m,b,mask,carry,r)%m
        cursor=r["indices"][1]
        entries.append(dict(indices=r["indices"],receipt_sha256=digest(raw)))
    need(cursor==START and gcd(product,m)==1 and
         digest(format(product,"x").encode())==f["covered_product_sha256"],"wrong carry unit product")
    measurements=loads((args.scale_dir/"measurements.json").read_bytes())
    need(len(measurements["seals"])==4 and len(measurements["evaluations"])==20
         and measurements["peak_rss_kib"]==190932 and 37.4<measurements["elapsed_tile_seconds"]<37.5,
         "wrong measured admission carry-in")
    longest=max(row["elapsed_tile_seconds"] for row in measurements["seals"])
    return scale,old,c,m,b,mask,product,entries,longest


def geometry(b,m,mask,tile):
    need(type(tile) is int and 0<=tile<N,"tile exceeds authorized batch")
    p=b["factor_intervals"]["30"]
    lo,hi=START+tile*D**2,START+(tile+1)*D**2
    step=p["step"]
    first,last=p["first"]+step*lo,p["first"]+step*(hi-1)
    need(hi<=END and step==5472 and first%step==last%step==1 and last<=p["last"],"bad factor interval")
    return dict(tile=tile,degree=D,indices=[lo,hi],addresses=D**2,first=first,last=last,step=step,
                block=30,key=[1,17],phase=9,block30_sha256=digest(format(m,"x").encode()),
                projection_sha256=mask,carry_source_sha256=SCALE,carry_fold_sha256=FOLD)


def verify(old,c,m,b,mask,r):
    g=geometry(b,m,mask,r["tile"])
    need(all(r[k]==v for k,v in g.items()),"incorrect seal identity")
    a,s=g["first"],g["step"]
    value=old.checked_product(c,m,r["primary"],a,s,D)
    parts=r["quarters"]
    need([q["index_mod4"] for q in parts]==list(range(4)) and 4*H**2==D**2,
         "bad disjoint retile partition")
    tiled=1
    for j,q in enumerate(parts):
        need(a+s*(j+4*(H**2-1))==a+s*(D**2-4+j),"bad class endpoint")
        tiled=tiled*old.checked_product(c,m,q,a+j*s,4*s,H)%m
    need(value==tiled,"primary differs from exact retile")
    return value


def calculate(args):
    begin=monotonic()
    scale,old,c,m,b,mask,_,_,longest=preflight(args)
    need(not any(args.out.glob("tile-*.json")),"output contains an earlier seal or diagnostic")
    print("Authenticated five prior intervals, exact covered gcd and memory admission.",flush=True)
    for t in range(N):
        if args.lease-(monotonic()-begin)<max(60,ceil(4*longest))+30:
            print(f"Guard declined tile {t}.",flush=True)
            return
        started=monotonic()
        g=geometry(b,m,mask,t)
        r=dict(**g,quarters=[])
        a,s=g["first"],g["step"]
        for j in range(-1,4):
            d=D if j<0 else H
            x,step=(a,s) if j<0 else (a+j*s,4*s)
            result,metric=scale.evaluate(args,m,x,step,d)
            if j<0:
                r["primary"]=result
            else:
                r["quarters"].append(dict(index_mod4=j,**result))
            print(scale.canonical(dict(tile=t,degree=d,role=("primary" if j<0 else str(j)),
                                       gcd=result["gcd"],**metric)).decode(),end="",flush=True)
            reasons=[]
            if result["gcd"]!=1:
                reasons.append("nonunit")
            if metric["engine_peak_rss_kib"] >= (256 if j<0 else 192)*1024:
                reasons.append("memory")
            if args.lease-(monotonic()-begin)<30 and j<3:
                reasons.append("guard")
            if reasons:
                old.seal(args.out/f"tile-{t}-unsealed-{reasons[0]}.json",r)
                print("Stopping on "+", ".join(reasons)+". Prior seals retained.",flush=True)
                return
        verify(old,c,m,b,mask,r)
        path=args.out/f"tile-{t}.json"
        old.seal(path,r)
        elapsed=monotonic()-started
        longest=max(longest,elapsed)
        print(scale.canonical(dict(tile=t,elapsed_tile_seconds=elapsed,receipt_sha256=digest(path.read_bytes()),
                                   product_sha256=r["primary"]["product_sha256"])).decode(),end="",flush=True)


def fold(args):
    scale,old,c,m,b,mask,product,entries,_=preflight(args)
    pins={}
    for path in args.receipts:
        raw=path.read_bytes()
        r=loads(raw)
        i=str(r["tile"])
        need(i not in pins and scale.canonical(r)==raw,"duplicate or noncanonical new seal")
        product=product*verify(old,c,m,b,mask,r)%m
        pins[i]=digest(raw)
        entries.append(dict(indices=r["indices"],receipt_sha256=digest(raw)))
    entries.sort(key=lambda v:v["indices"])
    covered=[]
    gaps=[]
    cursor=0
    for e in entries:
        lo,hi=e["indices"]
        need(cursor<=lo<hi<=END,"overlapping receipts")
        if cursor<lo:
            gaps.append([cursor,lo])
        if covered and covered[-1][1]==lo:
            covered[-1][1]=hi
        else:
            covered.append([lo,hi])
        cursor=hi
    if cursor<END:
        gaps.append([cursor,END])
    need(gaps and gcd(product,m)==1,"invalid bounded unit fold")
    print(scale.canonical(dict(block=30,key=[1,17],phase=9,coverage=covered,gaps=gaps,
        covered_count=sum(hi-lo for lo,hi in covered),covered_gcd=1,
        covered_product_sha256=digest(format(product,"x").encode()),interval_receipts=entries,
        tile_sha256=pins,branch_gcd=None,signed_window_status="unresolved")).decode(),end="")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("run","fold"))
    for n in ("scale-zip","scale-dir","first-zip","first-dir","close-zip","close-dir","six","six-dir",
              "previous","prev-dir","calibration","cal-dir","predecessor","prior","projection","stock-seal"):
        parser.add_argument("--"+n,type=lambda s:Path(s).resolve(),required=True)
    for n in ("out","binary"):
        parser.add_argument("--"+n,type=lambda s:Path(s).resolve())
    parser.add_argument("--receipts",nargs="*",type=Path,default=[])
    parser.add_argument("--lease",type=int,default=900)
    args=parser.parse_args()
    need(0<args.lease<=900,"greater than authorized lease")
    {"run":calculate,"fold":fold}[args.mode](args)

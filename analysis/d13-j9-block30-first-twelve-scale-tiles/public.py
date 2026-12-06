#!/usr/bin/env python3
"""Raw-archive-free numeric receipt verifier and optional engine regeneration."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from subprocess import run

ROOT=Path(__file__).resolve().parent
LIMIT=384*1024**2


def need(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return sha256(raw).hexdigest()


def canonical(d):
    return (dumps(d,sort_keys=True,separators=(",",":"))+"\n").encode()


def check_eval(m,first,step,d,r,binary):
    y=int(r["product_hex"],16)
    need(0<=y<m and gcd(y,m)==r["gcd"]==1 and r["hits"]==[] and r["groups"]==d
         and r["tail"]==0 and sha(format(y,"x").encode())==r["product_sha256"],
         "invalid product or gcd")
    intervals=((0,d),(d*d-d,d*d))
    need(len(r["seams"])==2,"missing scalar seam")
    for recorded,(lo,hi) in zip(r["seams"],intervals):
        scalar=1
        for i in range(lo,hi):
            scalar=scalar*(first+step*i)%m
        need(recorded==dict(indices=[lo,hi],first=first+step*lo,last=first+step*(hi-1),
                            product_sha256=sha(format(scalar,"x").encode())),
             "scalar product or endpoint differs")
    if binary:
        p=run(["prlimit",f"--as={LIMIT}:{LIMIT}","--",str(binary.resolve())],
              input=f"{m} {first} {step} {d*d} {d}\n",text=True,capture_output=True,timeout=420,check=True)
        lines=p.stdout.splitlines()
        need(not p.stderr and len(lines)==3,"unit engine broke or returned a hit")
        for line,seam in zip(lines[:2],r["seams"]):
            tag,lo,hi,value=line.split()
            need(tag=="SEAM" and [int(lo),int(hi)]==seam["indices"]
                 and sha(value.encode())==seam["product_sha256"],"fresh engine seam mismatch")
        expected=f"END {d*d} {d} {d} 0 1 {r['product_hex']}"
        need(lines[-1]==expected,"fresh engine product differs")
    return y


def verify_arithmetic(a,m,lo,d,r,binary):
    s=a["step"]
    x=a["first"]+s*lo
    need(r["indices"]==[lo,lo+d*d] and r["addresses"]==d*d and r["first"]==x
         and r["last"]==x+s*(d*d-1) and r["step"]==s and r["block"]==a["block"]
         and r["key"]==a["key"] and r["phase"]==a["phase"]
         and r["projection_sha256"]==a["projection_sha256"],"wrong factor addresses or scope")
    committed_stock=r.get("block30_sha256")
    need(committed_stock==a["modulus_sha256"],"wrong committed stock")
    whole=check_eval(m,x,s,d,r["primary"],binary)
    q=r["quarters"]
    need([r["index_mod4"] for r in q]==list(range(4)),"duplicate or missing class")
    y=1
    for j,r in enumerate(q):
        y=y*check_eval(m,x+j*s,4*s,d//2,r,binary)%m
    need(y==whole,"primary differs from complete class products")
    return whole


def main(args):
    a=loads((ROOT/"arithmetic.json").read_bytes())
    m=int(a["modulus_hex"],16)
    need(m.bit_length()==1351 and sha(format(m,"x").encode())==a["modulus_sha256"]
         and pow(3,2736,m)==1 and all(gcd(pow(3,2736//q,m)-1,m)==1 for q in (2,3,19)),
         "block-30 integer fails the pinned exact-order certificate")
    need(a["phase"]==9 and a["key"]==[1,17] and a["block"]==30 and a["step"]==5472
         and a["first"]==296728551649 and a["count"]==68287915804 and a["carry_end"]==4563402752,
         "unexpected original factor scope")
    entries=[]
    product=1
    cursor=0
    for j,p in enumerate(a["carry_pins"]):
        raw=(ROOT/p["file"]).read_bytes()
        r=loads(raw)
        need(canonical(r)==raw and sha(raw)==p["receipt_sha256"]
             and r["indices"]==p["indices"] and p["indices"][0]==cursor,"wrong committed carry-in")
        d=16384 if j==0 else 32768
        product=product*verify_arithmetic(a,m,cursor,d,r,None)%m
        cursor=p["indices"][1]
        entries.append(dict(indices=p["indices"],receipt_sha256=p["receipt_sha256"]))
    need(len(entries)==5 and cursor==a["carry_end"]
         and sha(format(product,"x").encode())==a["carry_product_sha256"],"bad covered carry product")
    pins={}
    for path in args.receipts:
        raw=path.read_bytes()
        r=loads(raw)
        tile=r["tile"]
        i=str(tile)
        need(type(tile) is int and 0<=tile<12 and i not in pins and canonical(r)==raw
             and r["degree"]==32768 and r["carry_fold_sha256"]==a["carry_fold_sha256"]
             and r["carry_source_sha256"]==a["carry_source_sha256"],"unapproved or repeated tile")
        lo=a["carry_end"]+tile*32768**2
        product=product*verify_arithmetic(a,m,lo,32768,r,args.binary)%m
        pins[i]=sha(raw)
        entries.append(dict(indices=r["indices"],receipt_sha256=sha(raw)))
    entries.sort(key=lambda v:v["indices"])
    coverage=[]
    gaps=[]
    cursor=0
    for entry in entries:
        lo,hi=entry["indices"]
        need(cursor<=lo<hi<=a["count"],"overlapping receipts")
        if cursor<lo:
            gaps.append([cursor,lo])
        if coverage and coverage[-1][1]==lo:
            coverage[-1][1]=hi
        else:
            coverage.append([lo,hi])
        cursor=hi
    if cursor<a["count"]:
        gaps.append([cursor,a["count"]])
    need(gaps and gcd(product,m)==1,"invalid bounded fold")
    print(canonical(dict(block=30,key=[1,17],phase=9,coverage=coverage,gaps=gaps,
        covered_count=sum(hi-lo for lo,hi in coverage),covered_gcd=1,
        covered_product_sha256=sha(format(product,"x").encode()),interval_receipts=entries,
        tile_sha256=pins,branch_gcd=None,signed_window_status="unresolved")).decode(),end="")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("receipts",nargs="*",type=Path)
    p.add_argument("--binary",type=Path,help="optional full numeric replay of selected new tiles")
    main(p.parse_args())

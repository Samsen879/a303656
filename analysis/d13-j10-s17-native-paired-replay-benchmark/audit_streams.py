#!/usr/bin/env python3
"""Recheck saved native bytes, affine physical bytes and numerical atoms."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import loads
from math import gcd, prod
from pathlib import Path
import struct

RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
F=44207255603145529268429377537
LOW=6052340913597920775225260228174851431103096879347420921089
HIGH=6182504721181719864649965336131991909024182184542026695705
STEP=323323
KEYS=((17,1),(17,17))
CLIPS=(0,1,137,617,987,1234,1679,1852,2311,2467,2468)

def sha(data):
    return sha256(data).hexdigest()

def audit(a):
    rank_raw=a.rank.read_bytes()
    assert sha(rank_raw)==RANK
    rank=loads(rank_raw)
    plan_raw=(a.evidence/"plan.json").read_bytes()
    plan=loads(plan_raw)
    raw=(a.evidence/"exact.json").read_bytes()
    exact=loads(raw)
    assert exact["plan_sha256"]==sha(plan_raw) and plan["rank_sha256"]==RANK
    assert exact["status"]=="sample_only" and exact["whole_gcd"] is None
    assert (plan["anchors"],plan["literal_control"])==(rank["anchors"],rank["literal_control"])
    assert plan["samples"]==list(CLIPS)
    table={tuple(w["key"]):w for w in rank["windows"]}
    assert plan["rows"]==[table[k] for k in KEYS]
    assert len(exact["stock"])==len(plan["stock_blocks"])==6
    stock={}
    for (i,x),(j,_,bits,digest) in zip(exact["stock"],plan["stock_blocks"],strict=True):
        assert i==j and sha(x.encode())==digest
        stock[i]=int(x,16)
        assert stock[i].bit_length()==bits
    assert prod(stock.values()).bit_length()==35505
    M=stock[31]
    assert M.bit_length()==3635
    assert [(tuple(x["key"]),x["clip"]) for x in exact["samples"]]==[(k,i) for k in KEYS for i in CLIPS]
    seen=set()
    terms=Counter()
    for rec in exact["samples"]:
        key=tuple(rec["key"])
        s,sign=key
        i=rec["clip"]
        row=table[key]
        assert row["cover"]["blocks"]==rec["cover"]==[31]
        width=row["clip_width"]
        u0,b,n=row["native"]
        assert b==32*3**21 and (n+width-1)//width==row["clips"]
        bounds=[i*width,min(n,(i+1)*width)-1]
        u=[u0+b*x for x in bounds]
        e=[F*s*x for x in u]
        assert (rec["index"],rec["u"],rec["e"])==(bounds,u,e)
        assert LOW<=e[0]<=e[1]<=HIGH and all(x%96==sign for x in e)
        path=a.evidence/"streams"/f"17-{sign}-{i:04d}.bin"
        seen.add(path.name)
        raw=path.read_bytes()
        assert sha(raw)==rec["stream_sha256"] and len(raw)==9*rec["terminal"]
        last={}
        lane_tags={}
        counts=Counter()
        products=defaultdict(lambda:1)
        phys=sha256()
        for x,t in struct.iter_unpack("<QB",raw):
            lane=x%STEP
            assert bounds[0]<=x<=bounds[1] and 0<t<64
            assert last.get(lane,x-1)<x and lane_tags.setdefault(lane,t)==t
            last[lane]=x
            curr=u0+b*x
            phys.update(curr.to_bytes(16,"little")+bytes((t,)))
            counts[t]+=1
            products[t]=products[t]*curr%M
        assert phys.hexdigest()==rec["physical_u_tag_sha256"]
        assert rec["terminal"]==rec["visits"][3]==sum(counts.values())
        assert rec["atoms"]==[[t,counts[t],format(products[t],"x")] for t in sorted(counts)]
        num=prod(products.values())%M
        assert (rec["product"],rec["sample_gcd"])==(format(num,"x"),format(gcd(num,M),"x"))
        terms[sign]+=rec["terminal"]
    assert {f.name for f in (a.evidence/"streams").glob("*.bin")}==seen
    print("AUDITED_BYTES_AND_NUMERICAL_ATOMS",len(seen),sorted(terms.items()),sum(terms.values()))

if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("--rank",type=Path,required=True)
    p.add_argument("--evidence",type=Path,required=True)
    audit(p.parse_args())

"""Verify exact arithmetic in archived S1 endpoints and S2 factor certificates."""
import argparse
from fractions import Fraction as F
from functools import cache
import json
from math import gcd, isqrt, prod
from pathlib import Path

ROOT=Path("code/pins")
CLASSES=("(0, 0)","(0, 1)","(1, 0)","(1, 1)")


def read(name):
    return json.loads((ROOT/(name+".json")).read_text())


def ceilings():
    table=read("orbit_round_table")
    totals=read("orbit_upper")
    small=read("exact_small")
    large=read("exterior")["results"]["30000"]
    mix=read("mixed_projection")["normalized_by_class"]
    simple=read("round_replay")["value"]["split"]
    answers=[]
    for c,key in enumerate(CLASSES):
        orbit=F(sum(row[c] for row in table.values()),totals["scale"])
        assert orbit==F(totals["classes"][key]["upper"])
        old=min(orbit,F(small["classes"][key]["split"]["cost_upper"]))
        boundary=min(F(simple["cost-outside-30000"][c]),F(large["total"])+sum(map(F,mix[c])))
        end=min(F(simple["cost-all"][c]),old+boundary)
        answers.append(-(-(end.numerator*10**6)//end.denominator))
    assert answers==[305457,534760,626804,442877]
    print("S1 archived intermediate tables reconcile to outward endpoints",answers)


def check_factor_base(order,start,stop):
    data=read(f"factors{order}")
    assert data["L"]==order and len(set(data["factor_base"]))==len(data["factor_base"])
    certificates=data["primality"]
    @cache
    def prime(p):
        if str(p) not in certificates:
            assert 2<=p<=300000, p
            assert all(p%d for d in range(2,isqrt(p)+1)),p
            return
        witness,factors=certificates[str(p)]
        split={int(q):count for q,count in factors.items()}
        assert all(1<q<p and e>0 for q,e in split.items())
        assert prod(q**e for q,e in split.items())==p-1
        for q in split:
            prime(q)
            assert gcd(pow(witness,(p-1)//q,p)-1,p)==1
        assert pow(witness,p-1,p)==1
    for p in data["factor_base"][start:stop]:
        prime(p)
    print(order,"exact factor-base primality",start,stop)


def check_norm_support(order,start,stop):
    data=read(f"factors{order}")
    base=prod(data["factor_base"])
    norms=list(map(int,(ROOT/f"norms{order}.txt").read_text().splitlines()))
    for norm in norms[start:stop]:
        assert norm>0
        common=gcd(norm,base)
        while norm>1 and common>1:
            norm//=common
            common=gcd(norm,common)
        assert norm==1
    print(order,"archived norm values have complete supported factorization",start,stop)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("mode",choices=["ceilings","primes","norms"])
    parser.add_argument("order",type=int,nargs="?")
    parser.add_argument("start",type=int,nargs="?")
    parser.add_argument("stop",type=int,nargs="?")
    args=parser.parse_args()
    if args.mode=="ceilings":
        ceilings()
    else:
        f=check_factor_base if args.mode=="primes" else check_norm_support
        f(args.order,args.start,args.stop)

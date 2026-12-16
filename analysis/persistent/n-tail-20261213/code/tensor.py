#!/usr/bin/env python3
"""Replay from here: python3 -I -B code/tensor.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd,lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,direct,divisors,fac,fk,inflation,multiplier,steps,subset_products


@cache
def radical(n):
    z=F(1)
    for q,a in fac(n).items():
        z*=q**(a//4)
    return int(z),int(n/z**4)


def add(x,y,coef=1):
    for a,b in y.items(): x[a]+=b*coef
    return x


def multiply(x,y):
    z=Counter()
    for a,b in x.items():
        for c,d in y.items():
            w,v=radical(a*c)
            z[v]+=w*b*d
    return z


@cache
def kernel(d,e):
    # sqrt(d e)/I(d e) in the basis n^(1/4) for fourth-power-free n.
    z,v=radical((d*e)**2)
    return {v:F(z,inflation(d*e))}


@cache
def increment(d,e):
    out=Counter()
    for a,u in subset_products(d):
        for b,v in subset_products(e):
            add(out,kernel(d//a,e//b),u*v)
    return out


@cache
def wt(x):
    den=x.H*x.H*x.h*x.g
    # Encode 1/den^(1/4) as (den^3)^(1/4)/den without factoring den^3.
    z=1
    v=1
    fs=Counter()
    for u in (x.H,x.H,x.h,x.g): fs.update(fac(u))
    for q,a in fs.items():
        z*=q**((3*a)//4)
        v*=q**((3*a)%4)
    assert z**4*v==den**3
    return {v:F(z*inflation(x.r),den)}


def test(cells):
    accum=defaultdict(Counter)
    for x in cells:
        for d in divisors(x.m):
            for e in divisors(x.n):
                add(accum[x.ell,d,e],wt(x))
    val=Counter()
    for (ell,d,e),v in accum.items():
        add(val,multiply(increment(d,e),multiply(v,v)),multiplier(ell))
    direct=Counter()
    for x in cells:
        for y in cells:
            if x.ell!=y.ell: continue
            u,v=gcd(x.m,y.m),gcd(x.n,y.n)
            add(direct,multiply(kernel(u,v),multiply(wt(x),wt(y))),multiplier(x.ell))
    assert direct==val
    return len(accum)


def main():
    for q in [3,5,7,31,37,101,1009]:
        for i in range(4):
            for j in range(4):
                inc=increment(q**i,q**j)
                # This increment is a + b sqrt(q). Check sign using rational squaring.
                a,b=inc[1],inc[q*q]
                assert {k for k,v in inc.items() if v}.issubset({1,q*q})
                if b<0: assert a>0 and a*a>q*b*b
                elif a<0: assert b>0 and a*a<q*b*b
                else: assert a or b
    print("112 local tensor increments PASS")
    for ps in (fk.inert_primes(7,500),fk.inert_primes(7,2000)):
        data=[Cell(*fk.periods(p)) for p in ps]
        print("cells, nonempty sums",len(data),test(data))
    synthetic=[Cell(15,9),Cell(9,15),Cell(45,75),Cell(25,15),Cell(15,9),Cell(125,45),
               Cell(3**6,5),Cell(3,5),Cell(5,3),Cell(49,35),Cell(7,63)]
    assert direct(Counter(synthetic))==steps(Counter(synthetic))
    print("mixed and repeated stress",len(synthetic),test(synthetic))


if __name__=="__main__":
    assert __debug__
    main()

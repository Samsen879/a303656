#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/native_gap.py"""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from targets import iroot
from shared import divs


def window(q):
    assert fk.is_prime(q)
    X = iroot(q**1000,453)+1
    assert q**1000<=X**453<(q+1)**1000 and q**100000>X**45299
    below = iroot(X**4997-1,10000)
    above = iroot(X**5003,10000)
    def in_gap(d):
        return below<d<=above
    C=Counter()
    for R in range(1,X//q+1,2):
        p=1+2*q*R
        if not X<p<=2*X or not fk.is_prime(p):
            continue
        C["p"]+=1
        if max(l**j for l,j in fk.factorize(p-1).items())>q:
            continue
        C["S"]+=1
        n=q*R
        gap = [d for d in divs(n) if in_gap(d)]
        for d in gap:
            u = (d if d%q==0 else n//d)//q
            assert u in divs(R)
            assert in_gap(q*u) or in_gap(n//(q*u))
        assert bool(gap)==any(in_gap(q*u) or in_gap(n//(q*u)) for u in divs(R))
        if gap:
            continue
        C["clear"]+=1
        h,g=fk.periods(p)
        assert n%h==0 and n%g==0 and not in_gap(h) and not in_gap(g)
        H=min(h,g)
        # When p^(.5002)<2 sqrt(p), a one-sided square check is cheaper.
        assert 2**5000>p
        C["orders"]+=int(H**2>4*p or H**5000>p**2501)
    print(q,X,dict(C),flush=True)


if __name__=="__main__":
    for q in (53,211,1009,5003,10009,65537):
        window(q)

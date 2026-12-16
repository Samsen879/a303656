#!/usr/bin/env python3
"""Replay from here with python3 -I -B code/resolution.py"""
from collections import Counter
from fractions import Fraction as F
import hashlib
from math import gcd,isqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fee,fk

N=5*3**13
Q=10**8
COUNT=1024


def prime_interval(lo,hi):
    sieve=bytearray(b"\x01")*(hi-lo+1)
    for q in range(2,isqrt(hi)+1):
        a=(-lo)%q
        sieve[a::q]=bytes(len(range(a,len(sieve),q)))
    assert lo>isqrt(hi)
    return (lo+j for j,b in enumerate(sieve) if b)


def full(p,M,a,q):
    return pow(a,M,p)==1 and all(gcd(pow(a,M//r,p)-1,p)==1 for r in (3,5,q))


def main():
    pairs=[]
    for q in prime_interval(Q+1,Q+10**7):
        M=N*q
        p=2*M+1
        if full(p,M,9,q) and full(p,M,25,q):
            assert p%4==3 and 10**15<p<2**51 and M>isqrt(p)
            pairs.append((p,q))
            if len(pairs)==COUNT: break
    assert len(pairs)==COUNT and len(set(q for _,q in pairs))==COUNT
    delta=Counter()
    old=0
    for p,q in pairs:
        for u in (1,2,q,2*q):
            for v in (1,2,q,2*q):
                if u>2 or v>2: delta[u,v]+=1
        old+=fee(Cell(N*q,N*q),Cell(N*q,N*q))
    assert len(delta)==12*COUNT and max(delta.values())==1
    assert min(max(u,v) for u,v in delta)>Q
    for p,q in pairs[::64]:
        assert fk.periods(p)==(N*q,N*q)
    new=COUNT**2*fee(Cell(N,N),Cell(N,N))
    assert new==F(16*COUNT**2,45*N) and new>F(11,250)
    assert old<F(1,10**15)
    assert 51*F(7,10)*COUNT<F(N,200)
    assert 10*51*F(7,10)<COUNT
    sha=hashlib.sha256("".join(f"{p},{q}\n" for p,q in pairs).encode("ascii")).hexdigest()
    print("N,count",N,len(pairs),"first,last",pairs[0],pairs[-1])
    print("sha256 of p,q lines",sha)
    print("changed pairs",len(delta),"max",max(delta.values()),"true cost floor x10^28",
          int(old*10**28),"new",new,"floor x10^10",int(new*10**10))


if __name__=="__main__":
    assert __debug__
    main()

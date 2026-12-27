#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/thin_sample.py"""
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from signed_height import cyclo,parts,phi,primitive


def checks():
    B=16
    labels=fk.inert_primes(7,32768)
    stats=Counter()
    sizes=Counter()
    tail=Counter()
    maximum=(F(),None)
    for e in range(1,B**2+1,2):
        t=phi(e)
        assert t*t>=e
        if t>B:
            continue
        for w in primitive(B//t):
            T=max(map(abs,w))*t
            a,b=parts(*w)
            for r in (e,2*e):
                val=cyclo(a,b,r)
                sizes[T]+=1
                contributors=[p for p in labels if val%p==0 and
                              fk.order(a*pow(b,-1,p)%p,p)==r]
                assert val%prod(contributors)==0
                small=[p for p in contributors if p<=T**4]
                large=[p for p in contributors if p>T**4]
                stats['has small']+=bool(small)
                stats['has large']+=bool(large)
                stats['both']+=bool(small and large)
                for p in large:
                    assert T**4<p
                    tail[T]+=1
                if not small:
                    continue
                # Each prime is retained for release with probability 1/4 or 1/2.
                prob=[F(1,4) if p>=32 else F(1,2) for p in small]
                k=len(small)
                mass=prod(small)
                fail=F()
                total=F()
                for mask in range(1<<k):
                    pr=prod(b if mask>>i&1 else 1-b for i,b in enumerate(prob))
                    total+=pr
                    picked=prod(p for i,p in enumerate(small) if mask>>i&1)
                    if picked**8 < mass:
                        fail+=pr
                    stats['masks']+=1
                assert total==1 and fail<=1-F(k,20)
                if fail>maximum[0]:
                    maximum=(fail,(w,r,small))
                stats['trial multiplicity '+str(k)]+=1
    for T in range(1,B+1):
        # Upper estimate uses 1+2 log T <= 1+2 log_2 T <= 1+2 bit_length(T).
        assert sum(c for t,c in sizes.items() if t<=T)<=18*T*T*(1+2*T.bit_length())
    print('labels',len(labels),'relations',sum(sizes.values()),'max failure',maximum)
    print(dict(stats),'oversized contributions',sum(tail.values()))
    assert stats['both'] and stats['trial multiplicity 3']
    print('PASS')


if __name__=='__main__':
    checks()

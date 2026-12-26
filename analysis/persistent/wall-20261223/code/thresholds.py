#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/thresholds.py"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from switch import fk
from halves import cut


def thresholds(b):
    a = 1-b/2
    t = 3-2*b
    h = 1-b
    return (a,3*a/4,(a+F(1,2))/2,3*t/10,t/3,h,3*h/4,(h+F(1,2))/2)


def compare():
    b0 = [sum(F((-1)**r,2**(r+1)*factorial(r)) for r in range(n+1)) for n in (19,20)]
    assert b0[0]<b0[1]
    lo,hi = thresholds(b0[1]),thresholds(b0[0])
    for L,H in zip(lo,hi):
        assert int(L*10**10) == int(H*10**10)
    print("limits lower floor",*[int(t*10**10) for t in lo])
    b = F(304,1000)
    assert thresholds(b) == (F(848,1000),F(636,1000),F(674,1000),F(7176,10000),
                             F(299,375),F(696,1000),F(522,1000),F(598,1000))
    assert F(32,5)/b0[0]+1 < 23
    for beta in [b0[0], b0[1], b, F(31,100), F(1,3), F(399,1000), F(453,1000)]:
        for j in (1,2,3,4,5,6,7,8,9,10,11,100,1000,10000):
            a = 1-beta+beta/j
            assert (3*a/4 > F(1,2)) == (a>F(2,3))
            if beta <= F(1,3):
                assert a > F(2,3)
    print("thresholds PASS")


def diagnostics():
    for k in (12,15,18,20,22):
        X = 2**k
        B = cut(X,304)
        values = []
        for p in fk.inert_primes(X+1,2*X):
            if max(t**a for t,a in fk.factorize(p-1).items()) > B:
                continue
            h,g = fk.periods(p)
            from math import lcm
            values.append((p,max(h,g),lcm(h,g)))
        n = len(values)
        d = sum(p%3 == 1 for p,H,D in values)
        Hbad = [sum(H**a.denominator <= p**a.numerator for p,H,D in values)
                for a in thresholds(F(304,1000))[:6]]
        Dbad = [sum(D**a.denominator <= p**a.numerator and p%3 == 1 for p,H,D in values)
                for a in (F(848,1000),F(696,1000))]
        print(k,n,d,Hbad,Dbad,flush=True)


if __name__ == "__main__":
    compare()
    diagnostics()

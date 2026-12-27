#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/directions.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import gcd, lcm, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from common import natlog, demands
from halves import cut


def constants():
    assert F(44*9,7)+4 < 61 and F(44*9,1)+4==400
    v = 10**8
    assert F(96,isqrt(v))+F(2**15,v)+F(2**17,v**16) < F(1,2)
    assert F(26,100)*F(2,3)+F(1,9) < F(294,1000)
    assert 1-F(106,100)*F(2,3) < F(294,1000)
    assert max(natlog(F(v))) < 19 and F(6,1000)*v > 20*19
    assert natlog(F(8000))[1] < 9
    assert 2*10*91*2 < 8000
    assert F(183,20000)+4 < 5
    assert 12*24+F(2**15,v)+F(2**17,v**16) < 300
    assert F(24,5)+4 < 9 and F(16,3)+4 < 10
    assert 2**29*v**6 < 2**100000
    assert max(F(5,6)-F(6,10),F(3,4)-F(45,100),F(9,10)-F(6,10))==F(3,10)
    assert 2**15*(1204+183+4)+12 < 2**26
    assert F(7,9)-2*F(7,27)==F(7,27)
    print("U11 U16 U17 powers and constants checked")


@lru_cache(None)
def units(n):
    return [k for k in range(n) if gcd(n,k)==1]


def panel(X):
    y=cut(X,453)
    return [p for p in fk.inert_primes(X+1,2*X)
            if all(t**e<=y for t,e in fk.factorize(p-1).items())]


def count_one(p,B,Y,check,stats):
    h,g=fk.periods(p)
    D,d=lcm(h,g),gcd(h,g)
    ts = units(D)
    hist = Counter()
    part = Counter()
    den = 2*len(B)*(len(B)-1)*len(ts)
    nine = [pow(9,a,p) for a in range(h)]
    twentyfive = [pow(25,b,p) for b in range(g)]
    for i,j in permutations(B,2):
        for sig in (1,-1):
            z0=pow(9,i,p)==pow(25,sig*j,p)
            check[(i,sig*j)]+=z0
            if z0:
                stats["zero slopes"]+=1
            I,J=gcd(h,i),gcd(g,j)
            for t in ts:
                a,b = i*t%h, sig*j*t%g
                assert gcd(a,h)==I and gcd(b,g)==J
                hist[a,b]+=1
                part[I,J,a,b]+=1
                assert (nine[a]==twentyfive[b])==z0
            stats["directions"]+=1
            stats[("case",int(I>1)+int(J>1))]+=1
    assert sum(hist.values())==den
    stats["samples"]+=den
    for (I,J,a,b),n in part.items():
        H,G = h//I,g//J
        m=lcm(H,G)
        d1=gcd(H,G)
        if I*J==1:
            assert n*len(units(m))*d<=4*(d+Y*Y)*len(ts)
        elif 1 in (I,J):
            assert n*len(units(m))*d1<=2*(d1+Y)*len(ts)
        else:
            assert n*len(units(m))<=2*len(ts)
        stats["point bounds"]+=1
    if h==g:
        assert all(n*D<=4*(D+Y*Y) for n in hist.values())
        stats["equal"]+=1
    if all(gcd(i,D)==1 for i in B) or h==g:
        nz = Counter(hist.values())
        entropy = sum(F(k*n,den)*natlog(F(den,n))[0] for n,k in nz.items())
        assert entropy >= natlog(F(len(ts)))[0]-F(1,10**8)
    out = {}
    for c in fk.CLASSES:
        f = Counter()
        xy = {}
        ip = [((a-c[0])*pow(2,-1,h))%h for a in range(h)]
        jp = [((b-c[1])*pow(2,-1,g))%g for b in range(g)]
        first = [pow(3,2*i+c[0],p) for i in range(h)]
        second = [pow(5,2*j+c[1],p) for j in range(g)]
        for (a,b),n in hist.items():
            i,j = ip[a],jp[b]
            z=(first[i]+second[j])%p
            f[z]+=n
            xy[z]=i,j
        assert sum(f.values())==den
        best=max((n,z) for z,n in f.items() if z!=0)
        assert xy[best[1]] in fk.fibre(p,c,best[1])
        assert sum(hist[(2*i+c[0])%h,(2*j+c[1])%g] for i,j in fk.fibre(p,c,0))==f[0]
        if all(gcd(i,D)==1 for i in B) or h==g:
            assert 2*f[0]<=den
            if h!=g: assert f[0]==0
        out[c]=(F(f[0],den),F(best[0],den),demands(max(f.values()),den))
        stats["outputs"]+=len(f)
    return out


def profiles():
    for X,Y in [(250,19),(500,23),(1000,29),(2000,47)]:
        P = panel(X)
        M = lcm(*(a for p in P for a in fk.periods(p)))
        for relaxed in (False,True):
            B=[l for l in fk.primes_upto(Y) if relaxed or M%l]
            assert len(B)>=2
            check,stats=Counter(),Counter()
            table=[count_one(p,B,Y,check,stats) for p in P]
            for (i,j),n in check.items():
                assert X**n <= 225**Y
            vals = [max(sum(row[c][k] for row in table) for c in fk.CLASSES) for k in range(3)]
            print(X,Y,"extended" if relaxed else "unit",len(P),M,len(B),
                  *[stats[t] for t in ("directions","samples","point bounds","outputs","zero slopes")],
                  *(stats["case",i] for i in range(3)),
                  "ceil 1e6",*((v.numerator*10**6+v.denominator-1)//v.denominator for v in vals),
                  "equal",stats["equal"],"log phi floor",int(natlog(F(len(units(M))))[0]*10**6) if M<100000 else "-",
                  flush=True)


if __name__=="__main__":
    constants()
    profiles()

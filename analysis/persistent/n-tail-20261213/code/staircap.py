#!/usr/bin/env python3
"""From here: python3 -I -B code/staircap.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd,isqrt,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,divisors,inflation,multiplier,fee,fk


@cache
def b(e):
    return prod((F(p,inflation(p))-1 if j==1 else F((p-1)*p**(j-1),inflation(p))) for p,j in fac(e).items())


def rate(e,c):
    return max(F(0),b(e)-max(F(0),e-c)/inflation(e))


def cap(x):
    return F(x.H,x.L)


def integral(d,c):
    return sum(rate(e,c) for e in divisors(d))


def cap_fee(x,y):
    if x.ell!=y.ell:return F(0)
    return multiplier(x.ell)*inflation(x.r)*inflation(y.r)*integral(gcd(x.r,y.r),min(cap(x),cap(y)))/(x.H*y.H)


def steps(rows):
    tab=defaultdict(Counter)
    for x,w in rows:
        for e in divisors(x.r):
            z=rate(e,cap(x))
            if z>0:tab[x.ell,e][z]+=F(w,x.H)*inflation(x.r)
    res=F(0)
    for (q,e),points in tab.items():
        s=sum(points.values())
        t=F(0)
        for z,w in sorted(points.items()):
            res+=multiplier(q)*(z-t)*s*s
            s-=w
            t=z
        assert s==0
    return res


def check(rows):
    low=mid=hi=F(0)
    for (x,a),(y,w) in product(rows,repeat=2):
        if x.ell!=y.ell:continue
        r=gcd(x.r,y.r)
        c=min(cap(x),cap(y))
        t=multiplier(x.ell)*inflation(lcm(x.r,y.r))*F(1,x.H*y.H)
        first=fee(x,y)
        m=cap_fee(x,y)
        assert first<=t*min(c,r)<=m<=r*t
        if x.H==x.D and y.H==y.D:assert m==r*t
        if x.h==x.g and y.h==y.g:assert first==m
        low+=a*w*first
        mid+=a*w*m
        hi+=a*w*r*t
    assert mid==steps(rows)
    print("n, B floor x10^12, clipped and lcm floors",len(rows),*(int(10**12*z) for z in [low,mid,hi]))


def local():
    tested=0
    for r in list(range(1,400,2))+[3*5*7*11,3**4*5**2*7,5**3*11*13*17,37*41*43]:
        assert sum(b(e) for e in divisors(r))==F(r,inflation(r))
        assert all(b(e)>0 for e in divisors(r))
        # All breakpoints of the spline in c; compare between consecutive values by linearity.
        cset={F(1),F(r)}
        for e in divisors(r): cset|={F(e),e-b(e)*inflation(e)}
        prev=F(0)
        for c in sorted(cset):
            if c<1:continue
            u=integral(r,c)
            assert prev<=u<=F(r,inflation(r)) and min(c,r)/inflation(r)<=u
            assert u<=c*len(divisors(r))
            prev=u
            tested+=1
    print("piecewise linear endpoints",tested)


if __name__=="__main__":
    assert __debug__
    local()
    for d in (500,5000):
        check([(Cell(*fk.periods(p)),1) for p in fk.inert_primes(7,d)])
    check([(Cell(h,g),F(i+1,i+2)) for i,(h,g) in enumerate([
        (9,15),(9,15),(15,9),(3,25),(25,3),(21,35),(7,15),(35,21),(3,5),(49,75),
        (11,105),(11,315),(11,495),(1155,1155),(3*5*11*37,7*13*37),(37,3*5*7*11*13)])])
    check([(Cell(h,g),1) for h,g in [(332999,298597),(80359,397155),(140855,209625),(146289,182745)]])
    x=Cell(332999,298597)
    assert x.D==965364101 and x.D//x.H==2899 and x.ell==223
    assert all(1930728203%t for t in range(2,isqrt(1930728203)+1))
    assert fk.periods(1930728203)==(x.h,x.g)
    print("p=1930728203, ratio clipped/actual", cap_fee(x,x)/fee(x,x))

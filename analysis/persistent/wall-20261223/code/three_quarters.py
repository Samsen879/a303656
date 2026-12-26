#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/three_quarters.py"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk


def certificate(p,fs):
    # p-1 is fully factored. A unit of order p-1 already proves primality.
    assert p==1+2*prod(fs) and p%4==3
    assert len(set(fs))==len(fs) and all(fk.is_prime(i) for i in fs)
    for w in range(2,50):
        if pow(w,p-1,p)==1 and all(pow(w,(p-1)//r,p)!=1 for r in [2,*fs]):
            return w


def order_check(p,x,h,fs):
    assert pow(x,2*h,p)==1 and all(h%r or pow(x,2*h//r,p)!=1 for r in fs)


def panel(lo,nine):
    candidates = [q for q in fk.primes_upto(lo+500) if q>lo][:17]
    if not nine and lo==5003:
        candidates = candidates[:12]+[q for q in fk.primes_upto(6500) if q>=6000][:8]
    found=0
    for ps in combinations(candidates,9 if nine else 4):
        p = 1+2*prod(ps)
        X = 1<<(p.bit_length()-1)
        n = (p-1)//2
        q = ps[-1]
        if pow(2,p-1,p)!=1:
            continue
        if nine:
            a,b,c = prod(ps[:3]),prod(ps[3:6]),prod(ps[6:])
            if q**1000>=X**120 or q**2000>=X**249:
                continue
            if (a*b)**2<=X*q*q or a*b<=q**4:
                continue
            if (a*b)**1000*X>(c*ps[6]**3)**1000:
                continue
            if min(a,b)**1000<X**249 or max(a,b)**1000>X**498:
                continue
        else:
            a,b,c = q,ps[0]*ps[1],ps[2]
            if ps[1]**1000>=X**249 or ps[0]**1000<X**238:
                continue
            if min(a,b)**1000<X**249 or b**1000>=X**498:
                continue
        w = certificate(p,ps)
        if w is None:
            continue
        # For each nine-factor sample PREFIX (V3) has gap at least .0005.
        if nine:
            assert (a*b)**2000 * X <= X**1000 * q**3000
        h,g = n//a,n//b
        assert lcm(h,g)==n and gcd(h,g)==c and max(h,g)**1000<=p**751
        # Local bases have v=2 on c and correct native signs.
        ex = pow(a,-1,c)
        ey = (2*pow(b,-1,c))%c
        while gcd(ex,h)>1:
            ex+=c
        while gcd(ey,g)>1:
            ey+=c
        x = (pow(w,2*a*ex,p)*pow(3,n,p))%p
        y = (pow(w,2*b*ey,p)*pow(5,n,p))%p
        order_check(p,x,h,ps)
        order_check(p,y,g,ps)
        for i,j in [(1,1),(1,-1)]:
            order_check(p,pow(x,i,p)*pow(y,j,p)%p,n,ps)
        if found==0:
            print("example",lo,p,ps,w,"orders",h,g,"z prime",ps[6] if nine else 0)
        found+=1
        if found==16:
            break
    print("start",lo,"size",9 if nine else 4,"certified",found)
    assert found


def constants():
    for i in (1,2,5,10,100,10**5):
        e=F(1,1000*i)
        theta=F(1,4)-e
        assert 2*theta<F(1,2) and F(3,2)*theta<F(3,8)
        assert 4*theta>F(99,100)
        for bound in (F(1,1000),F(1,100),F(1,50)):
            assert F(1,2)-2*bound>=F(46,100)
            assert F(1,4)-2*bound>=F(21,100)
            assert 8*4*(3*bound/F(21,100))**2 < 7000*bound**2
    print("near-half bound PASS")


if __name__=="__main__":
    constants()
    for lo in (251,1009,5003):
        panel(lo,True)
    for lo in (101,251,5003):
        panel(lo,False)

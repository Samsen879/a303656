#!/usr/bin/env python3
"""Replay here with python3 -I -B code/one_order.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import factorial,gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,fk,divisors,inflation,multiplier,fee,strip,subset_products
from log_gap import log_int


def constants():
    k=F(16,15)
    assert k/(1-k/3)<2 and k*k/(1-k/3)<2
    for a,b in [(F(4,3),3),(F(2),37)]:
        assert a**4*4*k*k/(1-k/b)**3<81
    assert F(4*4*256**2,3)<2**19
    assert F(4,3)**5<16
    K=2**20*17**83*factorial(85)*4**86
    assert 100*K<3**610 and 610*F(11,10)==671
    assert F(60_000_000*109,128*100)>710**2 and 710-671>16*F(24,10)
    assert F(109,100)<log_int(3)[0] and log_int(10)[1]<F(24,10)
    assert 300*log_int(25)[1]/(7*log_int(10)[0])<10*log_int(600)[0]
    assert F(600_000_000*109,1280*100)>710**2
    print("Euler and tail constants PASS")


def root4_upper(f):
    u=10**15
    z=f*u**4
    n=isqrt(isqrt(z//1))
    v=n+(n**4<z)
    assert (v-1)**4<z<=v**4
    return F(v,u)


def test(items,N=0):
    # The two marginals record all axes even when one has smaller top.
    W=[Counter(),Counter()]
    tail=[Counter(),Counter()]
    for x in items:
        w=root4_upper(F(min(x.h,x.g),x.H))
        W[0][x.h]+=w
        W[1][x.g]+=w
        if x.D>N:
            tail[0][x.h]+=w
            tail[1][x.g]+=w
    exact=0
    rowtotal=0
    for ell in sorted({x.ell for x in items}):
        block=[x for x in items if x.ell==ell]
        def Y(i,n,restrict):
            source=tail if restrict else W
            marg=[{t:c for t,c in z.items() if all(v<=ell for v in fac(t))} for z in source]
            sums=F(0)
            for d in divisors(n):
                b=sum(F(d//f,inflation(d//f))*a for f,a in subset_products(d))
                assert b>0
                sums+=b*sum(w/t for t,w in marg[i].items() if t%ell==0 and t%d==0)
            alt=sum(w*F(gcd(n,strip(t,ell)),inflation(gcd(n,strip(t,ell)))*t)
                    for t,w in marg[i].items() if t%ell==0)
            assert sums==alt
            return sums
        want=sum(fee(x,y) for x in block for y in block if max(x.D,y.D)>N)
        got=0
        for y in block:
            # upper dyadic/rational value for 1/(H rho); fourth power = 1/(H^3 min(h,g))
            pref=root4_upper(F(1,y.H**3*min(y.h,y.g)))
            got+=multiplier(ell)*pref*inflation(y.r)**2*(Y(0,y.m,y.D<=N)+Y(1,y.n,y.D<=N))
        assert want<=got
        exact+=want
        rowtotal+=got
    print(len(items),"cut",N,"direct/row upper x10^10 (floors)",int(exact*10**10),int(rowtotal*10**10))
    return W


if __name__=="__main__":
    assert __debug__
    constants()
    for N in [100,1000,3000]:
        data=[Cell(*fk.periods(p)) for p in fk.inert_primes(7,N)]
        test(data)
        test(data,N//7)
    test([Cell(3,25),Cell(25,3),Cell(15,9),Cell(21,27),Cell(15,9),
          Cell(27,21),Cell(3,125),Cell(45,45),Cell(65,27),Cell(39,21),Cell(15,5)])

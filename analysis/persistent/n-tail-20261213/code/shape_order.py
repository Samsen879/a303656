#!/usr/bin/env python3
"""Here: python3 -I -B -S code/shape_order.py"""
from math import log,log1p,ceil,exp,sqrt,floor
from random import Random
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import log as ilog

def local():
    count=0
    for q in fk.primes_upto(1200)[1:]:
        for e in range(1,17):
            for Y in [19,47,103,211]:
                # unnormalised exp(Phi(q^e))
                weight=F(q**e) if q<=4*Y else F(q**(e-1)*Y,e*e)
                assert weight>=min(q,Y)**e
                if q>4*Y:assert F(weight,q**e)==F(Y,q*e**2)
                count+=1
    print('local',count)

def scales():
    assert F(3**5*3,4)<F(13,4)**5
    assert 2*F(13,4)**5*F(1002,1000)**5<1000
    assert ilog(1000)<'6.91'
    rng=Random(303656);stats=Counter()
    for b in (1000.,1000.5,1200.,2000.,1e4,1e6):
        z=log(b);r=b/2-2*z;A=1-5*z/b
        lnV=(b+z)/2
        start=lnV-log(ceil(b))
        assert start>b/3 and 1+(b+log(2)-start)/log1p(1/b)<3*b*b
        assert 7*exp(-1.5*z)<1/b
        assert (1-85*z/b)*A>=1-90*z/b
        assert 12*(b/5)*z/b*A>2
        assert b/2-22*z>.34*b
        assert 1-4*.34+4/b<-.2
        assert (2-8*.34)/3+5/b<-.2
        for _ in range(5000):
            atoms=[(10**rng.uniform(-.3,.8),rng.random(),(1 if rng.random()<.95 else rng.randrange(1,10))) for i in range(23)]
            # v log ell / V, a mass of log T / n, e the exponent
            total=sum(a for v,a,e in atoms)
            Z=exp(-lnV)
            atoms=sorted((v,a/total*((1-1/e)/b/Z+(r-2*log(e))/(v*b*e)))
                         if Z else (v,a/total*r/(v*b)) for v,a,e in atoms)
            # very large b: use lower bound e*u for Phi in the second case
            y=sum(t for v,t in atoms)
            rec=y;win=0.
            for v,t in atoms:
                if v>=1/ceil(b) and v+y>rec:rec=v+y;win=v
                y-=t
            assert rec>=A
            if win:
                grid=exp(floor(log(win*ceil(b))/log1p(1/b))*log1p(1/b))/ceil(b)
                assert win/(1+1/b)-1e-10<=grid<=win+1e-10
                assert rec-win+grid>=rec/(1+1/b)-1e-10
                stats['grid']+=1
            else: stats['direct']+=1
        print('b, normal, prime',b,(1-85*z/b)*A,1-85*z/b)
    print(stats)
if __name__=='__main__':
    assert __debug__
    local()
    scales()

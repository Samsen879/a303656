#!/usr/bin/env python3
"""Here: python3 -I -B -S code/unmatched_test.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac,divisors,fk
from weighted import phi0

def check_centres():
    ct=Counter()
    for D,E in [(7,3*5),(49,3*5),(5*7,3*11),(3**2*5,7*11*13),(7**3,3*5)]:
        assert gcd(D,E)==1
        Eset=fac(E)
        masks=[(a,(-1)**len(fac(a))) for a in divisors(E)]
        main=sum(F(mu,phi0(D*a)) for a,mu in masks)
        assert main==prod(1-F(1,l-1) for l in Eset)/phi0(D)
        assert main>=F(1,D*E)
        extra=[l for l in [3,5,7,11,13,17,19,23] if E%l and D%l]
        for l in list(fac(D))+extra:
            ratio=F(1,l if D%l==0 else l-1)
            assert sum(F(mu,phi0(D*a*l)) for a,mu in masks)==ratio*main
            ct['ratio']+=1
        for p in fk.primes_upto(200000):
            if p<=5 or (p-1)%D:continue
            h=fk.order(9,p);g=fk.order(25,p)
            M=(p-1)//2
            for u,v in [(1,1),(D,1),(1,D)]:
                A=B=0
                for e,mu in masks:
                    z=int((p-1)%(D*e)==0 and (p-1)//h%u==0 and (p-1)//g%v==0)
                    A+=mu*z
                    B+=mu*z*int(p%4==1)
                assert A-B==int(p%4==3 and gcd(M//D,E)==1 and M//h%u==M//g%v==0)
                ct['IE']+=1
            if p%4!=3:continue
            if gcd(M//D,D*E*prod(extra))==1 and all(M//x%l for x in [h,g] for l in fac(D)):
                assert h%D==g%D==0
                ct['survive']+=1
    print('sieve',sorted(ct.items()))

def scalar():
    for n in range(1,20001):
        eps=F(1,n);eta=eps/100
        r=10**8*n*n*10000
        # y>=exp(r/2), L>=2r. Translate the endpoint upper
        # bounds for log L and polynomial/exponential comparisons.
        assert eta*2*r>=2*(50+2*n)+20
        assert 1000*(2*r+2)**2<=eta*r**6
        assert 2**10*720*r**6<r**10
        assert (1+eps/4)*(1-eps/8)>=1
        assert (1+eps/4)**2<=1+eps
        assert -3*eta+eta+1-2*(1-5*eta)==-1+8*eta
        assert 1+2*eta+2*eta-6*eta-2*(1-5*eta)==-1+8*eta
        assert -1+9*eta+(1-eps)*(1+2*eta)<=-80*eta
        assert 1-3*eta-(1-4*eta)==eta
    print('epsilon samples',20000)

if __name__=='__main__':
    assert __debug__
    check_centres();scalar()

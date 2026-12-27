#!/usr/bin/env python3
"""Here: python3 -I -B -S code/cross_weight.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import isqrt,lcm,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cross_projection import rho,tau,loss,lower
from energy import Cell,fk,fac,divisors
from factor_price import split
from psd4 import E

def U(n):
    return (tau(n)*rho(n))**3*2**len(fac(n))

def rows():
    ct=Counter()
    for j in range(7,17):
        X=1<<j
        T=defaultdict(list)
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p)
            x=Cell(h,g)
            M=(p-1)//2
            A,B,C,Q,c,G=split(M,h,g,x.ell)
            T[x.ell,Q,c].append((x,A,M))
            assert U(M)<=tau(M)**10
            assert sum(2**len(fac(d)) for d in divisors(x.r))==rho(x.r)
            ct['labels']+=1
            for m in divisors(M):
                assert U(M)<=U(m)*U(M//m)
                ct['multiplicative']+=1
        for (q,Q,c),t in T.items():
            pos=0;rhs=0
            for x,A,M in t:
                n=0
                assert loss(x.r)*tau(c)**2*rho(x.r)*2**len(fac(x.r))<=U(M)*(1+j)**2
                for y,B,N in t:
                    n+=gcd(x.r,y.r)*2**len(fac(y.r))
                    pos+=E(x,y)*lower(loss(x.r)*loss(y.r))
                    ct['pairs']+=1
                assert n*Q*c<=X*(1+j)*rho(x.r)
                rhs+=F(8*(1+j)**3*A*A*U(M),X*Q*c*tau(c)**2)
            assert pos<=rhs
    print('weighted',sorted(ct.items()))

def scalar():
    assert 2*32**10<=3*31**10
    assert 32*(sum(F((a+1)**10,3**(a-1)) for a in range(1,30))+F(2*31**10,3**29)+2048)<2**36
    for a in range(1,400):
        d=(a+1)**3*(2*a+1)**3*2
        assert d<=(a+1)**10
        assert d**11<=(32*(a+1)**7)**10
    for k in range(256,8000):
        v=32*k-1;K=(4*k+6)//7
        assert F(1,K)<=F(7,4*k) and 22*K+20<=F(2,5)*v
        assert v+3<2**(v//100)
        assert 2**(v//16)>=1000*k
        assert 2**(11*v//400)>=2000
    print('scalar indices',399,8000-256)
if __name__=='__main__':
    assert __debug__
    scalar();rows()

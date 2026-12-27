#!/usr/bin/env python3
"""Here: python3 -I -B -S code/peel.py"""
from math import gcd,lcm,prod,isqrt
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,divisors,fk


def verify():
    ct=small=ground=power=0
    for p in fk.inert_primes(7,100000):
        h,g=fk.periods(p);M=(p-1)//2
        a,b=sorted((M//h,M//g))
        D=lcm(h,g);C=M//D;q=max(fac(D));r=D
        while r%q==0:r//=q
        assert C==gcd(a,b)
        for d in divisors(r):
            x=h//gcd(d,h);y=g//gcd(d,g)
            v=gcd(d,gcd(h,g))
            assert x*y*d*v==h*g and lcm(x,y)*d==D
            assert v<=d and v<=gcd(h,g)
            assert F(1,lcm(x,y))==F(d*C,M)
            assert F(1,max(x,y))<=F(d*a,M)
            assert F(M**3,(x*y)**2)<=d**3*a*b*C
            ct+=1
            if x*y<300**3:
                assert (x*y)**2<=18**3*max(x,y)**3
                small+=1
            # Every possible coset pair for small primes. Include target zero.
            if p>150:continue
            for i in range(h//x):
                S={pow(9,(h//x)*j+i,p) for j in range(x)}
                for k in range(g//y):
                    T={pow(25,(g//y)*j+k,p) for j in range(y)}
                    freq=[0]*p
                    for s in S:
                        for t in T:freq[(s+t)%p]+=1
                    assert freq[0] in (0,gcd(x,y))
                    e=F(max(freq[1:])*M,d*x*y)
                    assert e<=a and e**3<=22**3*a*b*C
                    ground+=1
        if q**48>=2**(3*(p.bit_length()-1))*min(a**3,a*b*C)**16:power+=1
    print('kernel entries, small product, coset tests, large top:',ct,small,ground,power)


def coarse():
    ct=0
    for j in range(8,18):
        X=2**j
        tab={}
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p);M=(p-1)//2
            D=lcm(h,g);q=max(fac(D));r=D
            while r%q==0:r//=q
            tab.setdefault(q,[]).append((M,r))
        for q,L in tab.items():
            for stop in (0,1,2,5,8,12,47):
                Z=lcm(*(r for m,r in L[:stop]))
                assert sum(gcd(Z,r) for m,r in L)*q<=X*prod(v+1 for v in fac(Z).values())
                ct+=1
    print('fixed support Schur sums',ct)


def crossed():
    # logarithm of X in units of 1/1000. r,q may both occur once.
    seen=0
    for r in range(400,501):
        for q in range(r,1001-r):
            for s in range(0,101):
                assert 2*(q+r+s)+s<=6*(q-62)
                assert 16*(q+r+s+s//2)<=48*q-3000
                seen+=1
    assert 48*(F(1,16)-F(48,3600)-F(1,300))>2
    assert F('0.798137')+(F('0.209762')+F(1,10**10))**2/F('0.219')<F('0.9991')
    assert F('0.209762')**2>F('0.044')
    print('crossed log triples',seen)


if __name__=='__main__':
    verify();coarse();crossed()

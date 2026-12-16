#!/usr/bin/env python3
"""Here: python3 -I -B -S code/factor_aux.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac,divisors,Cell,fk
from factor_price import bonus
from weighted import phi0

def local():
    sizes=0
    for l in (3,5,7,29,53,113,1181,3209,4111,17033):
        s=F();t=F()
        for e in range(1,50):
            J=bonus(l**e)
            s+=F((e+1)**9,l**(e-1))*J
            t+=F((e+1)**9,l**(e-1))+F((e+1)**9,e**12)
            assert s<=t and t<2**60
            sizes+=1
    # (e+1)^9 / 3^(e-1): consecutive ratio at most 1/2 for e>=25.
    assert 2*27**9<=3*26**9
    assert sum(F((e+1)**9,3**(e-1)) for e in range(1,25))+2*F(26**9,3**24)+1024<2**25
    for k in range(256,8000):
        v=32*k-1
        assert (12*k+10)*1000<378*v
        assert v+3<2**(v//100)
        assert 2**(v//16)>=1000*k
        assert 2**(3*v//80)>2000
        assert 2**(v//2)>=2*k
    print('Euler tests',sizes,'scales',8000-256)

def smooth():
    ct=Counter()
    for j in range(8,19):
        X=2**j
        # Scaled-down thresholds Y=X^(1/3), S=X^(1/6).
        for p in fk.inert_primes(X+1,2*X):
            M=(p-1)//2;h,g=fk.periods(p)
            A,B=sorted((M//h,M//g))
            for m in divisors(lcm(A,B)):
                ct['m']+=1
                u=gcd(A,m);v=gcd(B,m)
                assert u*v==m*gcd(m,gcd(A,B))
                assert lcm(u,v)==m
                assert pow(9 if h>=g else 25,M//u,p)==1
                assert pow(25 if h>=g else 9,M//v,p)==1
                f=fac(M//m)
                low=prod(l**n for l,n in f.items() if l**6<X)
                if low**3<X:continue
                r=1
                for l,n in f.items():
                    if l**6>=X:continue
                    for _ in range(n):
                        if r**6<X:r*=l
                assert r**6>=X and r**3<=X and M%(r*m)==0
                assert phi0(m*r)>=phi0(m)*phi0(r)
                ct['mr']+=1
                if gcd(r,m)>1:ct['overlap']+=1
    print('smaller thresholds',sorted(ct.items()))

def walk():
    ct=Counter()
    for n in range(2,1950):
        for A in divisors(n):
            for B in divisors(n):
                if A>B or A==n:continue
                C=gcd(A,B);D=n//C
                q=max(fac(D))
                for F0 in (1,2,3,4):
                    if F0**2>q:continue
                    ct['trial']+=1;b=C
                    for l,e in fac(B//C).items():
                        assert l<=q
                        for _ in range(e):
                            if b*b*q<A*A*F0*F0:b*=l
                    m=A*b//C
                    assert lcm(A,b)==m and m*gcd(m,C)==A*b
                    assert b*b*q>=A*A*F0**2 and b*b<=A*A*F0*F0*q
                    assert n%m==0 and (D//gcd(D,m))*A*b>=n
                    # L=A^4 F0^2 / C.
                    assert A**4*F0**2 <= q*min(F(A*b),F(A**4*F0**2,m*C))**2
    print('threshold walks',ct['trial'])

if __name__=='__main__':
    assert __debug__
    local();walk();smooth()

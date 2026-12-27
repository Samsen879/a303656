#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/smooth_bounds.py"""
from fractions import Fraction as F
from itertools import product
from math import log,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors

xi=F(1,10**6)
alpha=F(1,2)-xi
beta=F(453,1000)
t=F(61,100)


def ln(r):
    m=42
    q=(r-1)/(r+1)
    a=2*sum(q**(2*j+1)/(2*j+1) for j in range(m))
    e=2*abs(q)**(2*m+1)/(1-q*q)/(2*m+1)
    return a-e,a+e


def constants():
    for Q in (10**8,10**9,10**11):
        h=F(1,Q**3)
        assert 4*F(100,121)>3+8*10**5*Q*1000*h
        assert 4*F(10,11)>3+F(4,101)+F(1,401)+8*10**5*Q*h
        assert 2*F(100,121)>1+4*10**5*Q*1000*h
        assert 102*20+10**5*h<3000
        for r in (8,10,12):
            V=Q**r
            assert h*V/20>Q*10
            assert 1000*r*log(Q)<Q/100
            assert 3000*r*log(Q)<xi*V/1000
    c=ln(t/alpha)[1]+(1/t-1)*ln((1-t)/(1-alpha))[1]
    assert c<F(40001,10**6)
    r=1-ln(alpha/beta)[1]-(1-alpha+xi)/t-F(2001,1000)*c
    assert r>F(156,10**5)
    assert F(1,F(39,200)-xi)<F(20001,10000)/F(39,100)
    print('integral upper, preliminary margin lower',float(c),float(r))


def aper():
    ct=0
    for x in (10000,20000,60000):
        P=fk.inert_primes(x+1,2*x)
        for d in (1,3,5,7,9,11,15,21,45):
            a=next(i for i in range(3,4*d,4) if (i-1)%d==0)
            Q=[p for p in P if (p-1)%d==0]
            pows={}
            for p in Q:
                n=p-1
                for l,k in fac(n).items():
                    for j in range(1,k+1):
                        u=l**j
                        pows[u]=pows.get(u,0)+1
                        assert u<=2*x
            assert all(p%(4*d)==a for p in Q)
            for q in fk.primes_upto(int((2*x)**.5)+1):
                if gcd(4*d,q)>1:continue
                y=sum(1 for p in Q if p%q==1)
                assert y==pows.get(q,0)
                assert sum(q-1 if p%q==1 else 0 for p in Q)==(q-1)*y
                # Expand the error at a nonprincipal residue using rational orthogonality.
                err=sum(F((q-1)*(int(p%q==1))-1,q-1) for p in Q)
                assert err==y-F(len(Q),q-1)
                ct+=1
    print('AP comparisons',ct)


def saw():
    V=0
    for x in [10**4,10**5,10**6]:
        for p in fk.inert_primes(x+1,2*x):
            n=p-1
            ls=fac(n)
            u=[log(l)/log(x) for l in ls]
            y=sum(1 for i in u if beta<i<=alpha)
            y+=(log(n)/log(x)-sum(i for i in u if xi<i<=alpha))/float(t)
            y+=sum(1-i/float(t) for i in u if alpha<i<=t)
            assert y>=int(max(u)>beta)-1e-12
            V+=1
    print('dual checks',V)


def conv():
    # Formal coefficients of log p in the truncated convolution.
    N=1000;n=0
    for U in (1,2,5,11,22,57):
        for a in range(1,N+1):
            aa=fac(a)
            for p in aa:
                def mu(m):return (-1)**len(fac(m)) if all(e==1 for e in fac(m).values()) else 0
                def L(m):return int(len(fac(m))==1 and p in fac(m))
                s=L(a)*int(a<=U)
                for b in divisors(a):
                    z=a//b
                    if b<=U:
                        s+=mu(b)*fac(z).get(p,0)
                        s-=mu(b)*sum(L(d) for d in divisors(z) if d<=U)
                    else:
                        s+=mu(b)*sum(L(d) for d in divisors(z) if d>U)
                assert s==L(a)
                n+=1
    print('Vaughan terms',n)

if __name__=='__main__':
    constants();aper();conv();saw()

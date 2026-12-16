#!/usr/bin/env python3
"""Here: python3 -I -B -S code/edge_band.py"""
from fractions import Fraction as F
from itertools import product
from math import exp,log,sqrt,prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac

def measure():
    r=Random(20261213)
    sets=0
    for L in ([3,5,7],[11,13,17,19],[31,37,41,43,47],[131,137,139,149,151,157]):
        q=L[-1];x=log(q);a=log(x);b=2*log(sqrt(x+1)-1);s=b/x
        H=[(p**s+2*p**(s/2))/p for p in L[:-1]]
        Z=prod(1+h for h in H)
        for _ in range(10):
            d=[1/(2+r.randrange(30)) for p in L]
            A=B=G=R=S=J=0
            z=[q]+[0]*len(L)
            for t in product(range(4),repeat=len(H)):
                w=prod((1,p**(s-1),p**(s/2-1),p**(s/2-1))[k] for p,k in zip(L,t))/Z
                y=x+sum(log(p) for p,k in zip(L,t) if k in (1,2))
                u=x+sum(log(p) for p,k in zip(L,t) if k in (1,3))
                v=[b!=0 for b in t]+[True]
                T=sum(x*h for x,h in zip(d,v))
                M=sum(x*h*p/q for x,h,p in zip(d,v,L))
                A+=w*T; B+=w*M
                if y<x*1.1 or u<x*1.1:continue
                G+=w;R+=w*exp(T)/M; S+=w*T; J+=w*M
                sets+=1
            assert abs(A-d[-1]-sum(h*t/(1+h) for h,t in zip(H,d)))<1e-10
            assert abs(B-d[-1]-sum(h*t*p/((1+h)*q) for h,t,p in zip(H,d,L)))<1e-10
            assert R*J+1e-10>=G**2*exp(S/G)
    print("positive, shared support trials",sets,"PASS")

def bands():
    r=Random(1234)
    L=[k for k in range(3,40000,2) if k in fac(k)]
    for X in [5,6,7,8,9]:
        A=log(X); lo=exp(X);hi=min(exp(X+X/A),40000)
        P=[p for p in L if lo<=p<hi]
        J=[p for p in L if p<lo]
        for i in range(6):
            h=0.;a0=0.;D=0.; E=0.;B=0.;E0=0.;r0=len(J)/2
            for q in P:
                d=[.50,.05,.005,.2*r.random()+.00001,1/q,r.choice([.001,.5])][i]
                h+=d*X/q
                denom=d+4*X*(r0+a0)/q
                a0+=d
                D+=exp(-h)*X/q*denom;B+=exp(h)*X/(q*denom)
                E+=exp(-h)*X/q*d;E0+=X/q
            assert E<=1+1e-12 and D<1e4 and B*D>=E0*E0-1e-10
        print("band",X,len(P),"PASS")
    u=F(1,128);k=F(6216181956828448,10**18);b=F(4451445479720493,10**18)
    assert k<F(79,1000)**2
    z=F(119,1000)+2*u
    assert b+2*F(79,1000)*z+z*z<F(44,1000)
    assert F(798137,10**6)+F(44,220)<1
    A=F(19412,100000)
    assert A*A>F(471,12500) and b<F(471,12500)
    assert (A+2*u)**2<F(44,1000)
    print("combined residual",A*A,(A+2*u)**2)
    print("joint upper",b+2*F(79,1000)*z+z*z)

if __name__=='__main__':
    measure()
    bands()

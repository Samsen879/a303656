#!/usr/bin/env python3
"""Here: python3 -I -B -S code/saddle_power.py"""
from math import log,log2,exp
from fractions import Fraction as F
from decimal import Decimal as D,localcontext

def primes(M):
    A=bytearray([1])*(M+1)
    for p in range(2,M+1):
        if A[p]:
            if p>=3:yield p
            A[p*p::p]=bytes(len(A[p*p::p]))

def saddle(q):
    # actual local probabilities through 70; cap j=70, residual tail folded there
    pr=list(primes(q-1));x=log(q)
    pow2=[log2(1+j) for j in range(71)]
    law=[]
    for p in pr:
        I=4/3 if p<=31 else 2.
        wt=[1-I/p]+[I*(1-1/p)/p**j for j in range(1,70)]+[I/p**70]
        assert abs(sum(wt)-1)<1e-12
        law.append(wt)
    def run(t):
        a=b=c=0.
        W=[exp(t*y) for y in pow2]
        for wt in law:
            f=m1=m2=0.
            for w,v,y in zip(wt,W,pow2):
                z=w*v;f+=z;m1+=z*y;m2+=z*y*y
            a+=log(f);b+=m1/f;c+=m2/f-(m1/f)**2
        return a,b,c
    u,v=0.,20.
    for _ in range(42):
        t=(u+v)/2;Z,Y,S=run(t)
        if t*Y-Z<x:u=t
        else:v=t
    assert abs(t*Y-Z-x)<1e-7 and S>0
    print('small saddle',q,*(round(k,8) for k in (t,Y,S,2**(-Y))))

def direct():
    # factorial envelope for local high powers and Bernoulli replacement
    ct=0
    for t in [10,20,40,80,160]:
        T=exp(t)
        for j in range(2,801):
            assert log2(j+1)<=.8*j
            ct+=1
        for z in (.9,.95,1,1.01,1.1,1.2,2,3):
            l=exp(t*z)
            for u in (0,1,2):
                def Y(j):
                    return float(log2(j+1))
                tail=sum((Y(j)**u)*exp(t*Y(j)-j*log(l)) for j in range(2,300))
                assert tail<=100*exp(1.6*t)/l**2 if l<1e148 else tail<=100*exp((1.6-2*z)*t)
                ct+=1
    print('local comparisons',ct)

def profile(a):
    # x and T occur only as T/x. Test the full outward error box independently.
    a=D(a);one=D(1);two=D(2);b=a.ln();b2=two.ln()
    ref=a-2*b-b2-1+(3*b+1+b2)/a
    lo=hi=None
    for i in (-250,0,250):
        for j in (-250,0,250):
            t=a
            for _ in range(55):
                mean=2*(a-t.ln());c=mean+D(j)/t;b0=mean+D(i)/t
                t=a-(t*c-b0).ln()
            tx=(t-a).exp();den=t-b0/c
            assert abs(tx*(t*c-b0)-1)<D('1e-55')
            assert a-3*b<t<a-b and 1<3*a*a*tx<3
            assert abs(den-ref)<100*b*b/(a*a)
            assert -12*t+2*a+26<-8*a
            assert tx*a*10>1/a
            val=(den-ref)*a*a/b**2
            lo=val if lo is None else min(lo,val)
            hi=val if hi is None else max(hi,val)
    print('error box',a,'normalized min max',float(lo),float(hi))

if __name__=='__main__':
    for q in (7,31,101,997,10009):saddle(q)
    direct()
    with localcontext() as ctx:
        ctx.prec=85
        for a in (1000,2000,10000,10**6,10**12):profile(a)

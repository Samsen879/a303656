#!/usr/bin/env python3
"""Here: python3 -I -B -S code/remote.py"""
from math import prod,gcd,isqrt
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fee,fk,fac,divisors
from reciprocal_check import phi


def projected():
    groups=defaultdict(list)
    ns=nh=np=nf=0
    for j in range(11,19):
        x=1<<j
        y=1
        while (y+1)**1000<=x**453:y+=1
        for p in fk.inert_primes(x+1,2*x):
            c=Cell(*fk.periods(p));M=(p-1)//2;q=c.ell
            assert M%c.D==0
            smooth=max(l**e for l,e in fac(p-1).items())<=y
            free=q*q>2*x and c.h%q==c.g%q==0
            if smooth:ns+=1
            if not (smooth or free):continue
            if free:nf+=1
            pi=min(F(1),F(15*c.D,M))
            for L in (1,3,5,7,9,15):
                d=c.D//gcd(c.D,L)
                assert M//gcd(M,L)%d==0
                assert gcd(M,L)==sum(phi(b) for b in divisors(L) if M%b==0)
                assert pi/d>=F(gcd(M,L),M)
                nh+=1
            if free:
                assert c.H*c.H>=q*c.D and pi**2*x*q<=30*c.H*c.H
                m=M//q
                for b,n,v in groups[q]:
                    assert fee(c,b)*c.H*b.H<=F(4,3)*len(divisors(m))*len(divisors(n))*gcd(m,n)
                    np+=1
                groups[q].append((c,m,pi))
    print('smooth/free',ns,nf,'projected tests',nh,'pairs',np)
    for L in range(1,300,2):
        for f in [3,5,7,15,21,33,105,165]:
            ds=divisors(L);d=sum(b%f!=0 for b in ds)
            assert d==len(ds)-(len(divisors(L//f)) if L%f==0 else 0)
            assert d*(1+max(fac(L).values(),default=0))>=len(ds)


def harmonic():
    count=0
    for v in (1,2,3,8,25,35,60,100):
        for w in (1,3,6,15,25,30,50,100):
            a=sum(len(divisors(j))*len(divisors(i))*gcd(i,j)
                  for i in range(1,v+1) for j in range(1,w+1))
            b=sum(F(1,i) for i in range(1,max(v,w)+1))
            assert a<=b**6*v*w
            count+=1
    print('divisor/gcd bounds',count)


def model(Y,e,c):
    # Dyadic lower energy c, denominator >=2^e, check all constants
    # for a scaled-down version of the auxiliary height inequalities.
    Z=1<<Y; s=Z**8
    ceilroot=lambda n:isqrt(n-1)+1
    r=ceilroot(s*s*c)
    W=48*((9*r+47)//48)
    k=W//48
    N=18*k*k+6*k+1
    assert N>=F(81*s*s*c,128)
    assert W<=F(91*r,10)
    U=r//100
    R=F(s*s*c+2*s*Y*Z**2,2)
    E=R*(25*Y+2*Y+3+12*Y*(2*s*Y//(1<<e)))
    assert (U*N-U*R-E)/(U+2)>N//6
    n=s*c//(40*Y*Z**2)
    assert n>Z**5
    assert F(3*W,10)*F(r,3*s)+U+25*Y+12*Y*n<s*c-2*Y*Z**2*(n+1)


def constants():
    for Y in [2000,5000,10000]:
        for c in [Y*Y//2000, Y*Y, 100*Y*Y]:
            model(Y,47*Y//100,c)
    for Q in (10**8,10**10,10**24):
        Y=Q**11
        # ln 2>1/2 and log Q <= bit_length(Q).
        assert 1000*(11*Q.bit_length()+10)<Y//(4*10**6)
        assert Q//100+12*Q.bit_length()<Y//1000
    assert F(1,2000)<F(9,20000)/F(7,10)
    print('height and endpoint checks passed')


if __name__=='__main__':
    projected();harmonic();constants()

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/cross_projection.py [ .work/full4.bin ]"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import prod,gcd,lcm,isqrt
from pathlib import Path
from random import Random
from struct import iter_unpack
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,Cell,divisors,fac,inflation,fee,multiplier
from psd4 import E
K=2**72

@cache
def rho(n):return prod(2*a+1 for a in fac(n).values())

@cache
def tau(n):return len(divisors(n))

@cache
def loss(n):
    return tau(n)*rho(n)**2*prod(F(l+1,l-1) for l in fac(n))

def lower(x):
    x=F(x)
    return F(isqrt(K*K*x.numerator//x.denominator),K)

def cap(x,d,e):return min(F(x.H*d,x.h),F(x.H*e,x.g))

def numbers(x,y):
    u=gcd(x.m,y.m);v=gcd(x.n,y.n);g=gcd(x.r,y.r)
    f=min(cap(x,u,v),cap(y,u,v))
    assert f<=lcm(u,v)<=g
    a=g/f
    assert a<=max(F(x.D*y.D,min(x.h,x.g)*y.H),F(x.D*y.D,min(y.h,y.g)*x.H))
    return u,v,g,f,a

@cache
def square(g,a):
    return max([F(1)]+[(tau(t)*inflation(t))**2*min(t/a,(a/t)**2) for t in divisors(g)])

def verify(x,y,ct):
    u,v,g,f,a=numbers(x,y)
    s=square(g,a)
    assert s<=min(a*a,4*a)
    if a>1:ct['ratio']+=1
    if a*a>s:ct['discount']+=1
    if a>4:ct['over4']+=1
    ct['entries']+=1
    c=multiplier(x.ell)*inflation(x.r)*inflation(y.r)/(x.H*y.H)
    assert c*f/inflation(g)==fee(x,y)
    c11=c22=ab=F()
    count=Counter()
    z=F()
    for d in divisors(u):
        for e in divisors(v):
            h=lcm(d,e)
            count[h]+=1
            t=min(cap(x,d,e),cap(y,d,e))
            assert t<=min(f,F(h))
            b=tau(h)*rho(h)
            v0=t/inflation(h)
            ab+=v0
            # Lower bounds on exact Gram entries, enough to test the
            # Cauchy comparison if the product remains large enough.
            c11+=2*lower(t*h)*b/inflation(h)
            c22+=F(2,3*b)*lower(t**3/h)/inflation(h)
            ct['cells']+=1
    for h,n in count.items():
        assert n<=rho(h) and g%h==0
        t=g//h
        assert tau(g)<=tau(h)*tau(t)
        assert inflation(g)<=inflation(h)*inflation(t)
        assert min(f,F(h))**3*(tau(g)*inflation(g))**2<=f*f*h*(tau(h)*inflation(h))**2*s
        z+=F(tau(h)*rho(h)**2*h,inflation(h))
    assert z<=g*loss(g)/inflation(g)
    assert c*ab>=fee(x,y)
    assert c11<=2*g*loss(g)/inflation(g)
    assert (F(3,2)*c22*inflation(g)/f)**2<=s
    assert c11*c22>=ab**2
    assert c*lower(s)*f/inflation(g)<=E(x,y)
    return c*c11,c*c22,c*ab

def panel(U,Z,ct):
    rows=U+Z
    t={}
    for x in rows:
        for y in rows:
            assert x.ell==y.ell
            if (x,y) not in t:t[x,y]=verify(x,y,ct)
    aa=sum(t[x,y][0] for x in U for y in U)
    bb=sum(t[x,y][1] for x in Z for y in Z)
    ab=sum(t[x,y][2] for x in U for y in Z)
    cross=sum(fee(x,y) for x in U for y in Z)
    assert aa*bb>=ab*ab>=cross*cross
    ct['panels']+=1
    lhs=sum(fee(x,y) for x in U for y in U)*sum(fee(x,y) for x in Z for y in Z)
    return cross*cross/lhs

def checks():
    ct=Counter()
    for A,B,val in [([16791083],[22896931],F(4,3)),([11835847,35507539],[130194307],F(3,2))]:
        for p in A+B:assert fk.is_prime(p)
        U=[Cell(*fk.periods(p)) for p in A]
        Z=[Cell(*fk.periods(p)) for p in B]
        assert panel(U,Z,ct)==panel(Z,U,ct)==val
    rng=Random(748391)
    by=defaultdict(list)
    for p in fk.inert_primes(11,30000):
        x=Cell(*fk.periods(p));by[x.ell].append(x)
    for q,rows in by.items():
        if len(rows)<2:continue
        u=rng.sample(rows,min(10,len(rows)))
        panel(u[::2],u[1::2],ct)
    print('true',sorted(ct.items()))
    ct.clear()
    for q in (5,7,11,13,41):
        S=[3,5,7,11,13]
        def cell():
            a=rng.choice([1,q,q*q])
            b=rng.choice([1,q,q*q]) if a>1 else q
            for l in S:
                if l<q:
                    a*=l**rng.choice([0,0,1,2])
                    b*=l**rng.choice([0,0,1,2])
            return Cell(a,b)
        for _ in range(9):panel([cell() for _ in range(3)],[cell() for _ in range(3)],ct)
    print('formal',sorted(ct.items()))

def long(path):
    from factor_price import split,rates
    cuts=[max(d for d in range(32) if d**8<=1<<j) for j in range(33)]
    tab=defaultdict(list)
    with open(path,'rb') as fp:
        while buf:=fp.read(1<<22):
            for p,q,h,g in iter_unpack('<4I',buf):
                j=p.bit_length()-1
                M=(p-1)//2;A=M//max(h,g)
                if A<=cuts[j]:continue
                X=1<<j;A,B,C,Q,c,G=split(M,h,g,q)
                if A**8<=X*C*C:continue
                if rates(X,A,B,C,q,G)[0][-1]:continue
                assert fk.periods(p)==(h,g)
                x=Cell(h,g)
                assert x.ell==q
                tab[q].append((p,x))
    ct=Counter();w=[0,0,0,0];v=[0,0,0,0];L=10**28
    best=(F(0),0,0)
    for q,rows in tab.items():
        for p,x in rows:
            ct['p']+=1
            for t,y in rows:
                ct['pairs']+=1
                u,r,g,f,a=numbers(x,y)
                s=square(g,a)
                assert s<=min(a*a,4*a)
                if s<a*a:ct['saves']+=1
                if s>q:ct['extra']+=1
                best=max(best,(s/q,p,t))
                t0=fee(x,y)
                assert t0*a==E(x,y)
                for i,z in enumerate((t0*t0,t0*t0/q,t0*t0*s/q,t0*t0*a*a/q)):
                    k=isqrt(z.numerator*L**2//z.denominator)
                    w[i]+=k;v[i]+=k+1
    assert ct['p']==7057
    print('diag',len(tab),sorted(ct.items()),best)
    print('cost x1e28',w,v)

if __name__=='__main__':
    assert __debug__
    checks()
    if len(sys.argv)>1:long(sys.argv[1])

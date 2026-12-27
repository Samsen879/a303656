#!/usr/bin/env python3
"""Replay here: python3 -I -B code/shape.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,divisors,direct,fac,fk,inflation,multiplier,strip,subset_products

def partition(c):
    res=defaultdict(lambda:defaultdict(Counter))
    for z,num in c.items():
        n=gcd(z.h,z.g)
        res[z.ell][z.g//n,z.h//n][strip(n,z.ell)]+=F(num,z.H)*inflation(z.r)
    return res

def outside(x,S):
    return prod(p**e for p,e in fac(x).items() if S%p)
def cls(sh,q):
    a,b=sh
    return a,b,strip(a,q),strip(b,q),max(a,b)
def dot(x,y):
    return sum(v*y[k] for k,v in x.items())
@cache
def coeff(d,S=1):
    a=sum(mu*F(d//u)/inflation(outside(d//u,S)) for u,mu in subset_products(d))
    assert a>0
    return a
def scores(rows,S):
    v=defaultdict(Counter)
    for x,z in rows.items():
        e=outside(x,S)
        for d in divisors(e):
            v[x//e][d]+=z
    return v

def calc(c):
    E=F(0)
    for q,fam in partition(c).items():
        for i,rows in fam.items():
            a,b,A,B,t=cls(i,q)
            for j,other in fam.items():
                e,f,U,V,w=cls(j,q)
                S=A*B*U*V
                ans=F(0)
                for u,X in scores(rows,S).items():
                    for v,Y in scores(other,S).items():
                        M=min(F(t,b)*gcd(B*u,V*v),F(w,f)*gcd(B*u,V*v),
                              F(t,a)*gcd(A*u,U*v),F(w,e)*gcd(A*u,U*v))
                        ans+=M/inflation(gcd(A*B*u,U*V*v))*dot(Counter({d:coeff(d)*z for d,z in X.items()}),Y)
                E+=multiplier(q)*ans
                if i==j:
                    X=Counter()
                    for x,y in rows.items():
                        for d in divisors(x):X[d]+=y
                    same=F(t*A*B,a*b)/inflation(A*B)*sum(coeff(d,A*B)*z*z for d,z in X.items())
                    assert same==ans
    return E

def split_bins(c):
    E=F(0)
    for q,fam in partition(c).items():
        for j,rows in fam.items():
            a,b,A,B,t=cls(j,q)
            M=Counter()
            for x,y in rows.items():
                for d in divisors(x):M[d]+=y
            for z,num in c.items():
                if z.ell!=q:continue
                r=z.r
                vals={d:M[d] for d in divisors(r)}
                for p in fac(r):
                    for d in divisors(r):
                        if r%(d*p)==0:
                            vals[d]-=vals[d*p]
                            assert vals[d]>=0
                ctrl=Counter()
                for x,y in rows.items():ctrl[gcd(x,r)]+=y
                assert Counter(vals)==ctrl
                for d,y in vals.items():
                    if not y:continue
                    u,v=gcd(z.m,B*d),gcd(z.n,A*d)
                    K=min(F(u*z.H,z.h),F(u*t,b),F(v*z.H,z.g),F(v*t,a))
                    E+=multiplier(q)*F(num,z.H)*inflation(z.r)*K*y/inflation(gcd(z.r,A*B*d))
    return E

def test(c):
    a=direct(c)
    assert calc(c)==split_bins(c)==a
    n=Counter()
    for z,num in c.items():n[z.ell]+=num
    print(len(c),sum(c.values()),sum(t*t for t in n.values()),float(a))

if __name__=="__main__":
    for hi in (500,4000,14000):
        test(Counter(Cell(fk.order(9,p),fk.order(25,p)) for p in range(7,hi,4) if list(fac(p))==[p]))
    c=Counter()
    for q in (3,5,7,37):
        for a,b in [(1,1),(1,q),(q*q,1),(1,3),(3,1),(5,3),(9,5),(7,15),(15,7)]:
            for x in (1,3,5,9,15,21,27,35,105):
                if max(fac(a*b*x),default=1)>q:continue
                for j in range(3):
                    if (a*b*x*q**j)%q==0:c[Cell(b*x*q**j,a*x*q**j)]+=1+(a*j)%4
    test(c)

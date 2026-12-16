#!/usr/bin/env python3
"""Here: python3 -I -B -S code/difference_lift.py"""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import combinations,product
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from difference import bareiss,fk

def val(z,p):
    assert z
    v=0
    while z%p==0:
        v+=1;z//=p
    return v

def hensel(p,k):
    r=next(x for x in range(1,p) if (x*x+3)%p==0)
    m=p
    for i in range(1,k):
        r=r-m*((r*r+3)//m*pow(2*r,-1,p)%p)
        m*=p
        r%=m;assert (r*r+3)%m==0
    return r

def costs(T,B,p,r,x,y,L):
    t=len(T);assert t==len(B)
    row=[j-i for i,j in combinations(T,2)]
    col=[(c-a,d-b) for (a,b),(c,d) in combinations(B,2)]
    h=gcd(*row)
    z=[pow(x,a,p)*pow(y,b,p)%p for a,b in col]
    e=[fk.order(w,p) for w in z]
    E=lcm(*e)
    if r is None:
        a=[]
        for (u,v),k in zip(col,e):
            A=(9**max(u,0)*25**max(v,0))**k
            C=(9**max(-u,0)*25**max(-v,0))**k
            a.append(val(A-C,p)-1)
        X,Y=9,25
    else:
        a=[val(u+v*r,p) for u,v in col]
        for (u,v),b in zip(col,a):
            assert b<=val(u*u+3*v*v,p) and b<L
        m=p**L
        X=pow(x,p**(L-1),m)*(p+1)%m
        Y=pow(y,p**(L-1),m)*pow(1+p,r,m)%m
        for (u,v),k,b in zip(col,e,a):
            n=(pow(X,k*u,m)*pow(Y,k*v,m)-1)%m
            assert (n==0 and b+1>=L) or val(n,p)==b+1
    wr=sum(1+min(a)+val(d,p) for d in row if d%E==0)
    wc=sum(1+b+val(h,p) for b,k in zip(a,e) if h%k==0)
    nr=sum(d%E==0 for d in row)
    nc=sum(h%k==0 for k in e)
    assert max(wr,wc)<=max(nr,nc)+sum(a)+sum(val(d,p) for d in row)
    m=p**L
    A=[[pow(X,i*u,m)*pow(Y,i*v,m)%m for u,v in B] for i in T]
    assert bareiss(A)%p**min(L,max(wr,wc))==0
    return wr,wc,nr,nc

def tests():
    rng=Random(161);count=nr=nc=strong=0
    for p in fk.inert_primes(7,151):
        if p%3!=1:continue
        x,y=9%p,25%p
        L=48;r=hensel(p,L)
        for m in (2,3,4,5):
            for i in range(15):
                T=sorted(rng.sample(range(0,15),m))
                B=rng.sample(list(product(range(5),repeat=2)),m)
                if i%3==0:T=[p*z for z in T]
                if i%4==0:B=[(a*p,b*p) for a,b in B]
                for z in (None,r):
                    w,v,g,h=costs(T,B,p,z,x,y,L)
                    count+=1;nr+=w>g;nc+=v>h;strong+=max(w,v)>max(g,h)
    print("tests,row gains,column gains,net gains",count,nr,nc,strong)

def limits():
    assert 16*110000*37*10**6<10**15-1
    assert 4*10**14<10**15
    assert 4*10**14<3**32
    assert F(32,10**7)<F(1,10**5)
    assert F(91,200)+F(1,10**5)+F(1,10**6)<F(456,1000)
    rng=Random(162)
    for m in range(2,51):
        for _ in range(30):
            T=sorted(rng.sample(range(1000),m))
            B=rng.sample(list(product(range(20),repeat=2)),m)
            for c in (F(2),F(293,100),F(3)):
                U=[2*x for x,y in B]
                V=[c*y for x,y in B]
                W=sorted(x+y for x,y in zip(U,V))
                G=sum(t*(a-b-d) for t,a,b,d in zip(T,W,sorted(U,reverse=True),sorted(V,reverse=True)))
                R=sum(y-x for x,y in combinations(T,2))
                C=sum(max(abs(u-x),abs(v-y)) for (u,v),(x,y) in combinations(B,2))
                assert G>=C and 2*m*G>=R
            c=T[m//2]
            for p in (3,7,11):
                n=sum(val(y-x,p) for x,y in combinations(T,2))
                assert n*m*(p-1)<=8*R
                assert m*sum(abs(x-c) for x in T)<=2*R
    print("bounds verified",49*30)

if __name__=="__main__":
    assert __debug__
    tests();limits()

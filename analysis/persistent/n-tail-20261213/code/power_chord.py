#!/usr/bin/env python3
"""Here: python3 -I -B -S code/power_chord.py"""
from math import gcd,comb,prod
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

def sat(c):
    assert c
    for p in (3,5):
        while c%p==0:c//=p
    return abs(c)

def step(x,y):
    u,v=1,0
    a,b=x,y
    while b:
        k=a//b
        a,b=b,a-b*k
        u,v=v,u-v*k
    g=abs(a)
    s=u if a>0 else -u
    t=(g-s*x)//y
    assert s*x+t*y==g==gcd(x,y)
    return g,s,t

def annihilator(A,n):
    # Columns of a Z-basis for the common kernel, updated by unimodular rotations.
    R=[[int(i==j) for i in range(n)] for j in range(n)]
    for a in A:
        W=[sum(x*y for x,y in zip(a,c)) for c in R]
        J=[i for i,v in enumerate(W) if v]
        if not J:continue
        j=min(J,key=lambda k:abs(W[k]))
        for i in J:
            if i==j:continue
            x,y=W[j],W[i]
            if y%x==0:
                R[i]=[b-(y//x)*c for b,c in zip(R[i],R[j])]
            else:
                g,u,v=step(x,y)
                R[j],R[i]=([u*c+v*b for c,b in zip(R[j],R[i])],
                           [(x//g)*b-(y//g)*c for c,b in zip(R[j],R[i])])
                W[j]=g
                assert max(map(lambda e:abs(e).bit_length(),R[i]))<200000
        R.pop(j)
    for a in A:assert all(sum(x*y for x,y in zip(a,c))==0 for c in R)
    return R

def demo(t,jobs,L,stats):
    # Each row describes the lattice <(r,0),(u,s)>, order r*s.
    assert t not in [k for k,*_ in jobs] and len({j[0] for j in jobs})==len(jobs)
    x,y=9**L,25**L
    B=sum(m*max(r,u+s) for k,r,s,u,m in jobs)
    I=[(i,n-i) for n in range(B+1) for i in range(n+1)]
    A=[];h=[];parts=[]
    for k,r,s,u,m in jobs:
        d=abs(k-t)
        g=sat(gcd(x**(d*r)-1,(x**u*y**s)**d-1))
        parts.append(g**m)
        h.append(r*s)
        def slot(i,j):return (i-(j//s)*u)%r,j%s
        for b in range(m):
            for a in range(m-b):
                for slot0 in product(range(r),range(s)):
                    v=[int(slot(i,j)==slot0)*comb(i,a)*comb(j,b)*
                       x**(k*i+max(0,-k)*B)*y**(k*j+max(0,-k)*B) for i,j in I]
                    t0=gcd(*v)
                    if t0:A.append([e//t0 for e in v])
    W=annihilator(A,len(I))
    z=[x**(t*i+max(0,-t)*B)*y**(t*j+max(0,-t)*B) for i,j in I]
    val=[sum(a*b for a,b in zip(c,z)) for c in W]
    G=sat(gcd(*val));expect=prod(parts)
    assert G==expect,(t,jobs,L,G,expect)
    stats['systems']+=1
    stats['columns']+=len(W)
    stats['rows']+=len(A)
    stats['nonzero']+=sum(c!=0 for c in val)
    stats['mixed']+=int(any(u for k,r,s,u,m in jobs))
    stats['repeated primes']+=int(any(gcd(v,prod(parts[:i]))>1 for i,v in enumerate(parts)))
    stats['bad characteristic']+=int(gcd(G,prod(h))>1)
    return G

def vp(a,p):
    assert a
    i=0
    while a%p==0:a//=p;i+=1
    return i

def ratios():
    stats=Counter()
    for L in (1,7,19):
        for p in (2,7,11,19,23,31,43,59,71,79,103):
            x,y=9**L,25**L
            if p>2:
                h,g=fk.periods(p)
                assert pow(9,h,p)==pow(25,g,p)==1
            P=p-1
            if vp(x**P-1,p)>vp(y**P-1,p):x,y=y,x
            e=vp(x**P-1,p)
            N=e+9;R=p**N;u=pow(x,P,R);v=pow(y,P,R)
            a=0
            for i in range(e,N):
                d=next(c for c in range(p) if pow(u,a+c*p**(i-e),p**(i+1))==v%p**(i+1))
                a+=d*p**(i-e)
            assert pow(u,a,R)==v
            b=pow(P,-1,R)
            for t in (1,2,3,7,P,P*p):
                for i in range(-4,5):
                    for j in range(-3,4):
                        w=pow(pow(x,i,R)*pow(y,j,R),t,R)
                        if not(i or j) or w%p!=1:continue
                        assert pow(u,t*b*(i+a*j),R)==w
                        if w!=1:
                            assert vp(w-1,p)==e+vp(t,p)+vp(i+a*j,p)
                        stats["powers"]+=1
            for i in range(1,11):
                assert vp(pow(u,p**i,p**(e+i+1))-1,p)==e+i
            stats['primes']+=1
    print(stats)

def trials():
    stats=Counter()
    Ls=[
        ((1,1,1,0,1),(2,1,1,0,2),(3,1,1,0,1)),
        ((1,3,3,0,1),(2,3,3,0,1)),
        ((1,3,1,1,1),(4,3,1,0,1)),
        ((0,3,1,1,2),(3,1,1,0,2)),
        ((0,1,1,0,1),(7,1,1,0,2),(10,1,1,0,1)),
        ((1,7,1,0,1),(4,1,1,0,1)),
        ((-3,1,1,0,2),(3,1,1,0,2)),
        ((-6,3,1,1,1),(3,1,3,0,1),(6,1,1,0,1)),
        ((1,1,1,0,1),(3,1,1,0,1),(5,1,1,0,1),(7,1,1,0,1)),
        ((3,2,1,1,1),(6,1,2,0,1)),
        ((3,3,1,2,1),(6,1,1,0,2)),
        ((-1,1,1,0,1),(1,3,1,2,1),(3,1,3,0,1))]
    for L in (1,2):
        for row in Ls:
            for t in (-2,0,1,4):
                if all(t!=k for k,*_ in row):demo(t,row,L,stats)
    print(stats)
    t=0
    p=7
    W=((3,7,1,0,1),(6,1,1,0,1))
    g=demo(t,W,1,stats)
    print("example",g,"v7",vp(g,p))
    assert vp(g,p)==2

if __name__=='__main__':
    assert __debug__
    ratios();trials()

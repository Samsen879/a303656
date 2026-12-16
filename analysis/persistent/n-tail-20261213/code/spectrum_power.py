#!/usr/bin/env python3
"""From here: python3 -I -B -S code/spectrum_power.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from jet_index import index,tri
from rms_window import log

def gram(P):
    # P maps columns of a free lattice to a quotient in fixed coordinates
    r,d=index(P)
    if r==0:return 1
    A=[];B={}
    for row in P:
        v=list(row)
        for j,b in B.items():
            if not v[j]:continue
            v=[a*b[j]-c*v[j] for a,c in zip(v,b)]
        if not any(v):continue
        j=next(i for i,t in enumerate(v) if t)
        A.append(row);B[j]=v
    ri,g=index(A)
    assert ri==r and len(A)==r
    v=det([[sum(a*b for a,b in zip(w,u)) for w in A] for u in A])
    assert v>=g*g and v%(g*g)==0
    return v//(g*g)

def aux(h,t,C):
    # R=Z[X,Y]/((X^h-1)^s,(Y-1)^t), P=(X^h-1)+w*(Y-1)
    for s,w,r in product([1,2,3],[-1,0,2],range(1,5)):
        basis=list(product(range(h),range(s),range(t)))
        def column(i,j,r):
            a,b=divmod(i,h);v=[]
            for z,u,l in basis:
                x=0
                if b==z:
                    for k in range(r+1):
                        if k<=u and r-k<=l:
                            x+=comb(r,k)*w**(r-k)*comb(a,u-k)*comb(j,l-r+k)
                v.append(x)
            return v
        def rows(r,D):
            return list(map(list,zip(*(column(i,j,r) for i,j in tri(D)))))
        T=h*s+t
        V=rows(r,T)
        n,d=index(V)
        assert n*r<=2*(t*h*comb(s,2)+h*s*comb(t,2))
        C['rank']+=1
        if n==0:C['zero']+=1
        if n and T+h*r<=12:
            for D in (2,5):
                v=rows(r,D);u=rows(0,D+h*r)
                v0=gram(v);u0=gram(u)
                assert v0<=u0*(1+abs(w)+abs(1+w))**(2*r*index(v)[0])
                C['height']+=1
                if index(v)[0]<n:C['height partial']+=1
        for L in (1,2,3):
            x=9**L;y=25**L
            value=x**h-1+w*(y-1)
            if not value:continue
            def quotient(b):
                G=rows(b,T)
                rank,D=index(G)
                if not rank:return 1
                T1=[]
                for i,j in tri(T):
                    a0=column(i,j,b)
                    for l,z in ((column(i+1,j,b),x),(column(i,j+1,b),y)):
                        T1.append([a-z*c for a,c in zip(l,a0)])
                r1,Q=index(T1)
                assert rank==r1 and Q%D==0
                return Q//D
            D0=quotient(0);D1=quotient(r)
            assert D0==gcd((x**h-1)**s,(y-1)**t)
            assert D0%D1==0 and (D1*value**r)%D0==0
            C["indices"]+=1
            C["strict"]+=int(D1<D0)

def constants():
    for m in range(1,200):
        b=1
        while b*b<m:b+=1
        N=comb(4*b+2,2)
        assert 8*m<N<=15*b**2<=60*m
        assert 1+F(m,2*(N-m))<F(11,10)
    assert 11*F(11,10)<20
    assert 1+F(240,215)<3
    assert 8*10**6<40000*215
    assert 4*F(86,100)>3+40*F(403,100000)
    assert F(2400*501**2,215*23*10**10)<F(1,1000)
    assert F(3*501**2*100,49)+4*40000<2*10**6
    assert ((24*10**5)**48*(4*10**61)**17*2**32
            <10**(75*17)*215**48)
    assert 4**48*21**17*2**32<=10**(5*17)
    assert (4*10**4)**65*10**(60*17)<10**(21*65)
    assert 75*17<21*65
    for f in (1,2,5,20,100,501):
        for d in range(1,101):
            assert f*max(0,d-f)<=comb(d,2)
    print('constants and rounding OK')

if __name__=='__main__':
    constants()
    C=Counter()
    for h,t in product(range(1,4),range(1,4)):aux(h,t,C)
    print(C)

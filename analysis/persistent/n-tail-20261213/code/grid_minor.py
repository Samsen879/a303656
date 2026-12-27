#!/usr/bin/env python3
"""Here: python3 -I -B -S code/grid_minor.py"""
from math import comb,prod
from random import Random
from itertools import product
from collections import Counter

def sizes():
    C=Counter()
    for j in list(range(2,80))+[100,160,320,501]:
        n=2*j-1;J=j*j;L=2*J
        D=lambda v:comb(v+n-1,n)
        for h in (16,17,31,50,1000,10001,10**12):
            t=(n+1)*h;s=n*h;R=(n+10)*h;I=2**18*n*L*R
            A=(R-s)*comb(s+n-2,n-1)
            assert A*8192>D(R)
            assert 5*D(t)<2*A
            assert D(R)*2*n*L*R<=I*(A-2*D(t))
            # The following lower bound suffices without computing N_I/N_(I+LR).
            assert 2*n*D(R)*(I+L*R)<=((A+1)//2)*2**40*n*n*J*R
            C['bounds']+=1
            if n<=31:
                N=lambda d:comb(n+d,n)
                assert (2*D(R)-A)*N(I+L*R)<=2*(D(R)*N(I)-D(t)*N(I+L*t))
                C['full dimension']+=1
    return C

def tuples(n,t):
    if n==0:yield ();return
    for i in range(t):
        for a in tuples(n-1,t-i):yield (i,)+a

def add(A,B,p,c=1):
    C=A.copy()
    for k,a in B.items():C[k]=(C.get(k,0)+c*a)%p
    return {k:a for k,a in C.items() if a}

def mul(A,B,p,R):
    C={}
    for a,x in A.items():
        for b,y in B.items():
            if sum(a)+sum(b)>=R:continue
            k=tuple(i+j for i,j in zip(a,b))
            C[k]=C.get(k,0)+x*y
    return {k:a%p for k,a in C.items() if a%p}

def power(A,d,p,R):
    n=len(next(iter(A)))
    B={(0,)*n:1}
    while d:
        if d%2:B=mul(A,B,p,R)
        d//=2
        if d:A=mul(A,A,p,R)
    return B

def derivative(A,w,p):
    return {tuple(a-b for a,b in zip(k,w)):z*prod(comb(a,b) for a,b in zip(k,w))%p
            for k,z in A.items() if all(a>=b for a,b in zip(k,w))}

def inverse(A,p,R):
    e=(0,)*len(next(iter(A)))
    a=pow(A[e],-1,p)
    B=add({e:1},A,p,-a)
    U={e:a};V=U.copy()
    for _ in range(1,R):
        U=mul(U,B,p,R)
        V=add(V,U,p)
    return V

def test_reverse(p,H,x,R,rng):
    # Four g_ij at x. True P Taylor rows Q (before the D factor)
    # and the reciprocal coefficient identity for random c.
    n=3;one={(0,)*n:1}
    X=[{(0,0,0):z,tuple(int(t==i) for t in range(n)):1} for i,z in enumerate(x)]
    G=[add(one,mul(a,b,p,R),p) for a in [one,X[0]] for b in X[1:]]
    F=[power(g,H,p,R) for g in G]
    Y=[(a,inverse(a,p,R)) for a in F]
    hits=all(a[0,0,0]==1 for a in F)
    Q={};P={};C=0
    for gamma in product(range(2),repeat=4):
        f=one;u=one
        for t,(a,y) in zip(gamma,Y):
            if t:
                f=mul(f,a,p,R);u=mul(u,y,p,R)
        c={a:rng.randrange(p) for a in tuples(n,3)}
        b=mul(c,f,p,R)
        P=add(P,b,p)
        Q=add(Q,b,p,u[0,0,0])
        # u(Y-Y) = sum (-Y)^a [d^a u](Y).
        v={}
        for k in tuples(n,R):
            v=add(v,mul({k:(-1)**sum(k)},derivative(u,k,p),p,R),p)
        assert v=={(0,0,0):u[0,0,0]} and mul(f,u,p,R)==one
        C+=1
    if hits:assert Q==P
    return C,int(hits)

def tangent():
    C=Counter()
    # In coordinates adapted to a line, restrictions of derivatives
    # of order <s detect exactly the transverse monomials of width <s.
    for n in range(2,6):
        for s in range(1,4):
            for R in range(s+1,s+6):
                B=[a for a in tuples(n,R) if sum(a)>=s and sum(a[1:])<s]
                assert len(B)==(R-s)*comb(s+n-2,n-1)
                for a in B:
                    D=derivative({a:1},(0,)+a[1:],31)
                    assert D=={(a[0],)+(0,)*(n-1):1}
                C['transverse']+=len(B)
    return C

def tests():
    rng=Random(660)
    C=Counter()
    for p,H in ((31,15),(31,10),(43,14),(73,24)):
        for x in ((1,1,1),(2,3,4),(3,5,6),(1,2,3)):
            r,h=test_reverse(p,H,x,6,rng)
            C['reciprocal']+=r;C['solution']+=h
    print(C)

if __name__=='__main__':
    print(sizes(),flush=True)
    print(tangent(),flush=True)
    tests()

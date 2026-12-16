#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/unit_sparseness.py"""
from collections import Counter
from itertools import product
from math import gcd,prod,ceil
from random import Random
import numpy as np
rng=Random(16122026)
count=Counter()
def divisors(d):
    return [j for j in range(1,d+1) if d%j==0]
def quotient(d,p,m):
    q=1
    while d%(q*p)==0 and q*p<=m:q*=p
    return q
def quota(d,m):
    # m is the small test counterpart of K^2, with a prime power >=m.
    P,Q=[quotient(d,p,m) for p in [3,5]]
    h=P*Q
    n=d//h
    t=ceil(h/m)
    assert 1<=t<=h and m<=5*h
    S=[]
    for a in range(n):
        u=rng.randrange(h)
        S.extend(a+n*((u+k)%h) for k in range(t))
    assert len(S)==len(set(S))==n*t
    for g in divisors(d):
        r=max(Counter(s%g for s in S).values())
        assert r*g*m<=g*m+11*d
        count["quota"]+=1
    return S
def trials(d,b,m):
    U=[s for s in range(d) if gcd(s,d)==1]
    D=divisors(d)
    rad=prod(p for p in (3,5) if not d%p)
    assert b<d//rad
    B=list(product(range(b+1),repeat=2))
    x,y=np.array(B).T
    def ram(i):
        a=1
        for p in (3,5):
            t=quotient(d,p,d)
            a*=1 if t==1 else t-t//p if i%t==0 else -t//p if i%(t//p)==0 else 0
        return a
    C=np.array(list(map(ram,range(d))))
    arr=[]
    for s in U:
        r=x+s*y
        arr.append(C[(r[:,None]-r[None,:])%d])
    arr=np.array(arr)
    I=np.eye(len(B),dtype=np.int64)
    assert np.all(np.sum(arr,axis=0)==len(U)**2*I)
    train=[i for i,s in enumerate(U) if s<=ceil(d/m)]
    assert len(train)>=2
    for _ in range(4):
        J=rng.sample(train,len(train)-1)
        A=arr[J].mean(axis=0)/len(U)-I
        g=np.gcd(np.gcd(abs(x[:,None]-x[None,:]),abs(y[:,None]-y[None,:])),d)
        for h in D:
            T=d//h
            val=Counter(U[i]%T for i in J)
            r=[abs(val[s%T]*len(set(a%T for a in U))/len(J)-1) for s in set(a%T for a in U)]
            assert np.linalg.norm(A*(g%h==0),2)<=max(r)+1e-8
            count["block"]+=1
        cutoff=rng.choice(D)
        Hnew=np.zeros_like(A)
        coeff={}
        for h in D:
            z=int(h>=cutoff)-sum(v for p,v in coeff.items() if h%p==0)
            assert abs(z)<=4
            coeff[h]=z
            Hnew+=z*A*(g%h==0)
        assert np.max(abs(Hnew-A*(g>=cutoff)))<1e-8
        count["mask"]+=1
        # For the small examples use clusters with q>=3 or 5. Test exact equality of self/cross patterns.
        T=rng.sample(U,min(len(U),6))
        freq=[(j,j*s%d,s) for s in T for j in U]
        groups=[q for q in [3,5] if not d%q]
        pairdiff=Counter()
        for j,k,s in freq:
            for a,c,t in freq:
                if any((s-t)%q==0 for q in groups):continue
                pairdiff[(j-a)%d,(k-c)%d]+=1
        assert max(pairdiff.values(),default=0)<=len(T)**2
        e=np.zeros((d,d),complex)
        for q1,q2,s in freq:e[q1,q2]=rng.randint(-3,3)+1j*rng.randint(-3,3)
        def ft(mask):
            v=np.zeros_like(e)
            for a,c,s in freq:
                if mask(s):v[a,c]=e[a,c]
            return np.fft.ifft2(v,norm="ortho")
        f=ft(lambda s:True)
        z=abs(f)**2
        for L in divisors(rad):
            if L==1:continue
            mult=(-1)**sum(L%t==0 for t in groups)
            for t in set(s%L for s in T):
                u=ft(lambda s:s%L==t)
                a1=abs(u)**2
                assert np.allclose(np.roll(u,(-t*(d//L),d//L),axis=(0,1)),u)
                assert a1[:b+1,:b+1].sum()<=(b/d+1/L)*a1.sum()+1e-6
                z+=mult*a1
                count["clusters"]+=1
        assert np.linalg.norm(z)<=max(pairdiff.values(),default=0)**.5/d*np.linalg.norm(f)**2+1e-6
        count["cross"]+=1
    S=quota(d,m)
    V=[i for i,s in enumerate(U) if s in S or i in train]
    W=arr[V].sum(axis=0)
    def rank(A,p=65537):
        Z=A.copy()%p;n=0
        for j in range(len(Z)):
            h=np.nonzero(Z[n:,j])[0]
            if not h.size:continue
            h=h[0]+n
            Z[[n,h]]=Z[[h,n]]
            v=Z[n]*pow(int(Z[n,j]),-1,p)%p
            Z[n+1:]=(Z[n+1:]-np.outer(Z[n+1:,j],v))%p
            n+=1
        return n
    q=rank(W)
    print(d,b,m,len(B),len(V),q)
    assert q==len(B)
if __name__=="__main__":
    for d in (27,45,75,81,125,135,225,243,675,1125,2025,3375):
        for m in range(2,26):
            if max(quotient(d,3,d),quotient(d,5,d))>=m:quota(d,m)
    for a in [(27,4,4),(45,2,6),(75,4,5),(81,7,8),(125,7,8),(135,6,9),(225,9,10)]:
        trials(*a)
    print(dict(count))

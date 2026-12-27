#!/usr/bin/env python3
"""Here: python3 -I -B -S code/digit_index.py"""
from math import comb,gcd,prod,lcm
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F

def weight(w,x):return sum(a*b for a,b in zip(w,x))

def indices(d):
    return product(*(range(x+1) for x in d))

def critical(w,d,X,c):
    # All Hasse rows in order of increasing total weight.  Exact integer rank.
    base={}
    for t in sorted(indices(d),key=lambda v:weight(w,v)):
        r=[prod(comb(i,j) for i,j in zip(x,t)) for x in X]
        c['rows']+=1
        for k,p in base.items():
            if not r[k]:continue
            r=[x*p[k]-y*r[k] for x,y in zip(r,p)]
            g=gcd(*r)
            if g>1:r=[a//g for a in r]
        if any(r):
            base[next(i for i,v in enumerate(r) if v)]=r
            if len(base)==len(X):return weight(w,t)
    raise AssertionError

def sandwich(q,n=1):
    w=[1]
    for r in q:w.append(w[-1]*r)
    N=w[-1]*n
    d=[N//v for v in w]
    R=[F(1,t) for t in q];s=[0]+R+[0]
    lower=max(sum(R[::2]),sum(R[1::2]))
    upper=sum(max(a,b) for a,b in zip(s,s[1:]))/2
    return w,N,d,lower,upper

def sample():
    c=Counter()
    for k,qs,nn in [(2,(2,3,4,5,6),(1,2,3)),(3,(2,3,4),(1,2)),(4,(2,3),(1,))]:
        for q in product(qs,repeat=k-1):
            for n in nn:
                w,N,d,lo,hi=sandwich(q,n)
                if prod(v+1 for v in d)>1250:continue
                C=defaultdict(list)
                for x in indices(d):C[weight(w,x)].append(x)
                c['chains']+=1;c['shells']+=len(C)
                top=max(F(critical(w,d,X,c),N) for X in C.values())
                assert lo<=top<=hi
                c['strict above lower']+=lo<top
                c['even equal']+=k%2==0 and len(set(q))==1
                if k%2==0 and len(set(q))==1:assert top==F(k,2*q[0])
                if lo<top:print('interior',q,n,lo,top,hi)
                # Verify codimension from the exact index against the
                # universal (un-normalized) fiber size lower bound.
                assert max(map(len,C.values()))*(k*N+1)>=prod(x+1 for x in d)
                assert 9**(sum(d)+2)>prod(1+x for x in d)*2**sum(d)
    print(c)

def cutoff():
    # Projections with unrelated sizes and all mixed rows in a box.
    c=Counter()
    for w in ((1,2,5),(2,3,7),(3,5,6),(3,9,14),(3,5,9,15)):
        for d in product((1,2,3),repeat=len(w)):
            S=defaultdict(list)
            for u in indices(d):S[weight(w,u)].append(u)
            L=1+weight(w,d);D=prod(x+1 for x in d)
            for H in (1,2,4,8):
                I=[t for t in indices(d) if weight(w,t)<H]
                if 2*L*len(I)>D:continue
                X=max(S.values(),key=len);assert len(X)>=2*len(I)
                scale=2**sum(d)*D
                assert (scale**2+1)**len(X)>(scale**3+1)**len(I)
                c['pigeonholes']+=1
            c['arbitrary boxes']+=1
    print(c)
def binom(i,j):
    return comb(i,j) if i>=0 else (-1)**j*comb(-i+j-1,j)

def value():
    c=Counter()
    for q in ((2,),(3,),(2,2),(3,2),(2,3),(2,2,2)):
        w,N,d,lo,hi=sandwich(q)
        k=len(w); ds=list(indices(d)); ds.sort(key=lambda x:weight(w,x))
        for a in (9,25,-3):
            for j in range(k):
                for t in range(1,min(4,d[j])+1):
                    # (X_j-a^w_j)^t times a nonzero shell on two other positions
                    P=Counter()
                    b=next((i for i in range(k-1) if j not in (i,i+1)),None)
                    for h in range(t+1):
                        x=[0]*k;x[j]=h
                        z=comb(t,h)*(-a**w[j])**(t-h)
                        if b is None:P[tuple(x)]+=z
                        else:
                            x[b]=q[b];P[tuple(x)]+=z
                            x[b]=0;x[b+1]=1;P[tuple(x)]-=z
                    def hasse(x):
                        return sum(v*a**weight(w,u)*prod(comb(i,l) for i,l in zip(u,x)) for u,v in P.items())
                    act=next(weight(w,x) for x in ds if hasse(x))
                    for beta in ds:
                        G=Counter()
                        for u,y in P.items():
                            E=weight(w,u)
                            G[E]+=y*prod(binom(-weight(w[i+1:],u[i+1:])//w[i+1],beta[i]) for i in range(k-1))
                        if any(G.values()):break
                    r=next(l for l in range(k*N+1) if sum(z*comb(E,l)*a**E for E,z in G.items()))
                    assert weight(w,beta)<=hi*N
                    assert act<=weight(w,beta)+w[-1]*r
                    assert abs(a)**r<=sum(map(abs,G.values()))<=sum(map(abs,P.values()))*2**(3*k*sum(d))
                    c['integer tests']+=1;c['multiple shells']+=len(G)>1
    print(c)

if __name__=='__main__':
    sample();cutoff();value()

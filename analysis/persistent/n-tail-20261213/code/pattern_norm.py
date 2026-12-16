#!/usr/bin/env python3
"""Here: python3 -I -B -S code/pattern_norm.py"""
from collections import Counter,defaultdict
from itertools import product
from math import gcd,prod,factorial
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from quiet_torsion import subgroup,det
from energy import fk

PHI={3:[1,1,1],5:[1]*5,7:[1]*7,9:[1,0,0,1,0,0,1],15:[1,-1,0,1,-1,1,0,-1,1]}
def reduce(v,P):
    v=list(v)+[0]*len(P)
    d=len(P)-1
    for i in range(len(v)-1,d-1,-1):
        if v[i]:
            w=v[i]
            for j,c in enumerate(P):v[i-d+j]-=c*w
    return tuple(v[:d])

def raw(U,q):
    # prod(T-Z^i), T degree first
    A=[[1]+[0]*(q-1)]
    for i in U:
        V=[[0]*q for _ in range(len(A)+1)]
        for a,row in enumerate(A):
            for b,c in enumerate(row):
                V[a][(b+i)%q]-=c
                V[a+1][b]+=c
        A=V
    return A

def polynomial(I,J,q,st):
    B,C=Counter(I),Counter(J)
    U,V=sorted((B-C).elements()),sorted((C-B).elements())
    if not U and not V:return []
    A,D=raw(U,q),raw(V,q)
    while len(A)<len(D):A.append([0]*q)
    while len(D)<len(A):D.append([0]*q)
    L=[[a-b for a,b in zip(v,w)] for v,w in zip(A,D)]
    assert sum(abs(x) for y in L for x in y)<=2**(max(len(I),len(J))+1)
    R=[reduce(v,PHI[q]) for v in L]
    while not any(R[-1]):R.pop()
    while not any(R[0]):R.pop(0);st['strip T']+=1
    return R

def norm(F,G,q):
    P=PHI[q]
    d=len(P)-1
    r,s=len(F)-1,len(G)-1
    A=[]
    for V,m in ((F,s),(G,r)):
        for j in range(m):
            for i in range(d):
                row=[0]*(j*d)
                for a in V:row+=list(reduce([0]*i+list(a),P))
                A.append(row+[0]*((r+s)*d-len(row)))
    if not A:return 1
    try:return abs(det(A))
    except StopIteration:return 0

def ev(R,z,p):
    return [sum(v*pow(z,i,p) for i,v in enumerate(w))%p for w in R]
def values(A,t,p):
    v=0
    for c in A[::-1]:v=(v*t+c)%p
    return v
def prodval(I,T,z,p):
    return prod((T-pow(z,i,p))%p for i in I)%p
def test_norms(rng,st):
    for q in PHI:
        pp=[p for p in fk.inert_primes(5,380) if (p-1)%q==0]
        samples=[(p,pow(subgroup(p,q),i,p)) for p in pp for i in range(1,q) if gcd(i,q)==1]
        assert samples
        for k in (2,3,4,5):
            for trial in range(14):
                p,z=rng.choice(samples)
                t=rng.randrange(1,p)
                E=[i for i in range(q) if pow(z,i,p)!=t]
                groups=defaultdict(set)
                for _ in range(260):
                    I=tuple(sorted(rng.choices(E,k=k)))
                    groups[prodval(I,t,z,p)].add(I)
                pairs=[sorted(D) for D in groups.values() if len(D)>1]
                if not pairs:continue
                I,J=rng.sample(rng.choice(pairs),2)
                S,U=rng.sample(rng.choice(pairs),2)
                F,G=polynomial(I,J,q,st),polynomial(S,U,q,st)
                assert F and G and values(ev(F,z,p),t,p)==values(ev(G,z,p),t,p)==0
                st['forced']+=1
                D=norm(F,G,q)
                if not D:st['common']+=1;continue
                assert D<=2**(2*k*(k+1)*(len(PHI[q])-1))
                st['nonzero']+=1
                for a,b in samples:
                    R,L=ev(F,b,a),ev(G,b,a)
                    assert any(R) and any(L)
                    C=[x for x in range(1,a) if values(R,x,a)==values(L,x,a)==0]
                    assert D%a**len(C)==0
                    st['multiple']+=len(C)>1
                    st['roots']+=len(C)
                    D//=a**len(C)
def count(st):
    for p in fk.inert_primes(5,105):
        for q in PHI:
            if (p-1)%q:continue
            z=subgroup(p,q)
            for t in range(1,p):
                E=[i for i in range(q) if pow(z,i,p)!=t]
                for k in (1,2,3):
                    L=Counter(prodval(I,t,z,p) for I in product(E,repeat=k))
                    assert sum(a*a for a in L.values())*len(L)>=len(E)**(2*k)
                    st['collisions']+=1
                    if any(a>factorial(k) for a in L.values()):st['nontrivial']+=1
    # Independent formal generators.
    for m in range(1,10):
        for k in range(1,6):
            D=Counter(tuple(sorted(I)) for I in product(range(m),repeat=k))
            assert sum(a*a for a in D.values())<=factorial(k)*m**k
            st['formal']+=1
    for r in (1,5,17,30,80):
        for a in range(1,r+1):
            if 3*a<r:continue
            # Squaring twice after rationalizing, with r/a <= 3.
            assert (12*a-2*r+a)**2>=4*r*(r-a)
            st['greedy']+=1
if __name__=='__main__':
    assert __debug__
    st=Counter()
    test_norms(Random(730553),st)
    count(st)
    print(st)

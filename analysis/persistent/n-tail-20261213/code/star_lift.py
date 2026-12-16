#!/usr/bin/env python3
"""Here: python3 -I -B -S code/star_lift.py"""
from collections import Counter
from itertools import product
from math import gcd,prod,comb
from random import Random

def relation(A,j,m,R):
    # Test all marked, permuted and transposed relations for n=3,5.
    from itertools import permutations
    for i,l in product(range(j),repeat=2):
        U=[A[i*j+h] for h in range(j) if h!=l]
        V=[A[h*j+l] for h in range(j) if h!=i]
        for u,v in ((U,V),(V,U)):
            for o in permutations(u):
                for t in permutations(v):
                    if sum(x*y for x,y in zip((A[i*j+l],)+o+t,R))%m:return False
    return True

def project(j,T):
    # T is a subgroup satisfying a family of primitive star relations.
    keep=[u*j+v for u in range(j-1) for v in range(j-1)]
    U={a for a in T if not any(a[h] for h in keep)}
    V=1;H=1
    for i,l in product(range(j-1),repeat=2):
        S={i*j+x for x in range(j)}|{x*j+l for x in range(j)}
        Z=S.intersection(keep)
        def proj(A,W):return {tuple(a[x] for x in W) for a in A}
        assert len(proj(U,S))==len(U)
        assert len(proj(T,S))>=len(U)*len(proj(T,Z))
        V*=len(proj(T,Z))
        H=max(H,len(proj(T,S)))
    assert (len(T)//len(U))**(2*j-3)<=V
    assert len(T)**(2*j-3)<=H**((j-1)**2)
    return len(U)

def complete():
    C=Counter()
    for j,m in ((2,2),(2,3),(2,4),(2,6),(3,2)):
        for R in product(range(m),repeat=2*j-1):
            if gcd(m,*R)>1:continue
            T={A for A in product(range(m),repeat=j*j) if relation(A,j,m,R)}
            x=project(j,T)
            C['relations']+=1
            C['nontrivial']+=len(T)>1
            C['nontrivial kernel']+=x>1
    return C

def subgroups():
    C=Counter()
    rng=Random(1212)
    for j in range(2,7):
        for m in (2,3,4,6):
            for _ in range(6):
                T={(0,)*(j*j)}
                for _ in range(3):
                    A=[0]*(j*j)
                    for i,l in product(range(j-1),repeat=2):
                        x=rng.randrange(m)
                        A[i*j+l]+=x;A[i*j+j-1]-=x
                        A[(j-1)*j+l]-=x;A[-1]+=x
                    T={tuple((x+b*y)%m for x,y in zip(a,A)) for b in range(m) for a in T}
                project(j,T)
                C['subgroups']+=1
    return C

def test_difference(r,s,N):
    # F_1=x^r+y y^s, F_2=y^s+x F_1. Local algebra (y_1^r,y_2^s).
    # Test det D modulo the rectangular ideal after multiplication by det M.
    box=(N,N,r,s)
    def multiply(A,B):
        C=Counter()
        for a,x in A.items():
            for b,y in B.items():
                c=tuple(i+j for i,j in zip(a,b))
                if all(i<j for i,j in zip(c,box)):C[c]+=x*y
        return C
    def difference(A,i):
        D=Counter()
        for a,z in A.items():
            for t in range(a[i]):
                if i==0:D[a[0]-1-t,a[1],t,0]+=z
                else:D[0,a[1]-1-t,a[0],t]+=z
        return D
    F={(r,0):1,(0,s+1):1}
    G={(0,s):1,(r+1,0):1,(1,s+1):1}
    P=multiply(difference(F,0),difference(G,1))
    P.subtract(multiply(difference(G,0),difference(F,1)))
    P=multiply(P,{(N-r,N-s,0,0):1})
    B={(N-1-i,N-1-j,i,j):1 for i,j in product(range(r),range(s))}
    assert {k:t for k,t in P.items() if t}==B
    return len(B)

def check_params():
    N=0
    for j in range(2,301):
        J=j*j;n=2*j-1
        assert 3*(J*(n-2)-(j-1)**2*n)>=n*(n-2)
        assert (n+1)*12<=16*n
        assert (2*n-1)**n>=n**n
        assert 2*(4*n-1)**n>(4*n)**n
        for t in (17,50,500):
            S=4*n*t
            assert 2*comb(S-t+n-1,n)>comb(S+n-1,n)
            N+=1
    return N

if __name__=='__main__':
    print(complete(),flush=True)
    print(subgroups(),flush=True)
    print('difference',sum(test_difference(r,s,N) for r in range(1,9) for s in range(1,9)
                           for N in (max(r,s),r+s+1)))
    print('parameters',check_params())

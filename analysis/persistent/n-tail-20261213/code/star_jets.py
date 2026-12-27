#!/usr/bin/env python3
"""Here: python3 -I -B -S code/star_jets.py"""
from collections import Counter
from itertools import product,combinations
from math import comb
from random import Random

def stars(j):
    return [tuple(i*j+l for i in range(j) for l in range(j) if i==u or l==v)
            for u in range(j) for v in range(j)]

def star_axes(j):
    n=2*j-1
    C=Counter()
    for S in stars(j):
        E=[{i,j+l}-{0} for i,l in map(lambda e:divmod(e,j),S)]
        while E:
            a=next(a for a in E if len(a)==1)
            E.remove(a);E=[b-a for b in E]
        assert len(S)==n
        C.update(S)
    assert len(C)==j*j and set(C.values())=={n}
    return j*j

def proj(j,m,rng,ncases):
    J=j*j;n=2*j-1
    for _ in range(ncases):
        H={(0,)*J}
        for _ in range(3):
            a=tuple(rng.randrange(m) for _ in range(J))
            H={tuple((x+t*y)%m for x,y in zip(h,a)) for h in H for t in range(m)}
        k=1
        for S in stars(j):
            k*=len({tuple(h[i] for i in S) for h in H})
        assert k>=len(H)**n
    return ncases

def monom(n,s):
    """Total degree < s in graded lex."""
    if n==1:
        for t in range(s):yield (t,)
        return
    for t in range(s):
        for z in compositions(n,t):yield z

def compositions(n,t):
    if n==1:yield (t,);return
    for r in range(t+1):
        for a in compositions(n-1,t-r):yield (r,)+a

def length():
    C=0
    for d in range(1,6):
        for c in range(d+1):
            for s in range(1,5):
                for k in range(1,6):
                    bound=comb(d+k-1,d)*s**c
                    assert sum(1 for u in monom(d,k) for _ in product(range(s),repeat=c))==bound
                    # x_1+...+x_(d-c)+sum x_i/s < k is the larger-power ideal test.
                    if k<=3 and s<=3:
                        W=(s,)*(d-c)+(1,)*c
                        valid=sum(sum(i*w for i,w in zip(a,W))<s*k for a in monom(d,s*k))
                        assert valid<=bound
                    C+=1
    return C

def jets(j,m,p,s,X,integer_exp=None):
    """Individual normalized binomial expansions, independently multiplied."""
    n=2*j-1;u=(1,)+X[:j-1];v=X[j-1:]
    one=(0,)*n
    def mul(A,B):
        C={}
        for a,x in A.items():
            for b,y in B.items():
                if sum(a)+sum(b)>=s:continue
                d=tuple(k+l for k,l in zip(a,b))
                C[d]=C.get(d,0)+x*y
        return {a:z%p for a,z in C.items() if z%p}
    # g(X+T)/g(X) - 1
    L=[]
    for i,x in enumerate(u):
        for l,y in enumerate(v):
            a=pow(1+x*y,-1,p)
            w=lambda P:tuple(int(b in P) for b in range(1,n+1))
            D={w([j+l]):x*a%p}
            if i:
                D[w([i])]=y*a%p;D[w([i,j+l])]=a
            powers=[{one:1}]
            for t in range(1,s):
                powers.append(mul(powers[-1],D))
            T=[{one:1}]
            for r in range(1,m):
                B={one:1};c=1
                for t in range(1,s):
                    if integer_exp is None:
                        c=c*(r-(t-1)*m)*pow(t*m,-1,p)%p
                    else:
                        c=c*(r*integer_exp-(t-1))*pow(t,-1,p)%p
                    for h,z in powers[t].items(): B[h]=(B.get(h,0)+c*z)%p
                T.append(B)
            L.append(T)
    basis=list(monom(n,s))
    def gen(r,A):
        if r==len(L):
            yield [A.get(a,0) for a in basis];return
        for i,t in enumerate(L[r]):yield from gen(r+1,A if not i else mul(A,t))
    return basis,gen(0,{one:1})

def check(j,m,p,s,X):
    basis,columns=jets(j,m,p,s,X)
    # Rows are scanned in fixed order. Pivot positions identify the greedy rows.
    E={}
    for C in columns:
        for i,x in enumerate(C):
            x%=p
            if x:
                if i not in E:
                    y=pow(x,-1,p)
                    E[i]=[y*z%p for z in C[i:]]
                    break
                for t,z in enumerate(E[i],i):C[t]-=z*x
    A={basis[i] for i in E}
    for a in A:
        for i,t in enumerate(a):
            if t:assert a[:i]+(t-1,)+a[i+1:] in A
    print((j,m,p),len(E),'/',m**(j*j),sorted(Counter(map(sum,A)).items()),flush=True)
    assert len(E)==m**(j*j)

def denom():
    N=0
    for m in range(1,31):
        for r in range(m):
            a=1
            for t in range(1,61):
                a*=m*(r-(t-1)*m)
                assert a%t==0
                a//=t
                assert abs(a)<=m**(2*t)
                N+=1
    return N

def reduction():
    C=0
    for m,p in ((2,31),(3,31),(4,41),(5,41),(6,43)):
        for j,X in ((1,(3,)),(2,(2,3,4))):
            a,A=jets(j,m,p,6,X)
            b,B=jets(j,m,p,6,X,-((p-1)//m))
            assert a==b
            for h,t in zip(A,B):
                assert h==t
                C+=1
    return C

def shadows():
    C=0
    for n in range(1,6):
        for t in range(2,10):
            for a in monom(n,t):
                lost=comb(t+n-1,n)-comb(t-sum(a)+n-1,n)
                assert lost<=sum(a)*t**(n-1)
                C+=1
    return C

if __name__=='__main__':
    rng=Random(601)
    print('stars',sum(star_axes(j) for j in range(1,21)))
    print('mod p columns',reduction(),'downset',shadows())
    print('projection',sum(proj(j,m,rng,12) for j in range(2,6) for m in (2,3,4,6)))
    print('local lengths',length(),'denominators',denom())
    for j,m,s in ((1,5,6),(2,2,6),(2,3,9),(2,4,15),(3,2,10)):
        check(j,m,1000003,s,tuple(rng.randrange(1,100) for _ in range(2*j-1)))

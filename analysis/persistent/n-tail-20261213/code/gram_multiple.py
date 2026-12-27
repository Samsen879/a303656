#!/usr/bin/env python3
"""Here: python3 -I -B -S code/gram_multiple.py"""
from math import gcd,comb
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from rms_window import log
from square_lift import order_at,val,raised,mul

def rank_sparse(rows,p):
    basis={}
    for z in rows:
        z={k:v%p for k,v in z.items() if v%p}
        while z:
            i=min(z)
            if i not in basis:
                inv=pow(z[i],-1,p)
                basis[i]={j:v*inv%p for j,v in z.items()}
                break
            c=z[i]
            for j,v in basis[i].items():
                z[j]=(z.get(j,0)-c*v)%p
                if not z[j]:del z[j]
    return len(basis)

def gram(rows):
    return [[sum(q*b.get(i,0) for i,q in a.items()) for b in rows] for a in rows]

def example(C,c):
    u=max(map(sum,C));dx=max(i for i,j in C);dy=max(j for i,j in C)
    assert dy*2>=u
    q=20*u+1
    l=min(i+q*j for i,j in C)
    r=max(i+q*j for i,j in C)-l;N=(q+1)*u+1
    assert 4*u*u<r and N+r<=45*u*u
    I=[(i,j) for i in range(u+1) for j in range(u+1)]
    ids=[i+q*j for i,j in I]
    K={i+q*j-l for i in range(u+dx+1) for j in range(u+dy+1)}
    sel=[{(i+t,j+v):a for (i,j),a in C.items()} for t,v in I]
    M=gram(sel)
    assert det(M)>0
    c['gram']+=1
    for z in (1,-1,2,5):
        A=[{s+i+q*j-l:a*z**j for (i,j),a in C.items()} for s in range(N)]
        assert all(set(A[s])<=K for s in ids)
        if abs(z)==1:
            rows=[{k:a*z**j for k,a in A[i+q*j].items()} for i,j in I]
            assert gram(rows)==M
            c['phase']+=1
        B=[{k:v for k,v in A[s].items() if k not in K} for s in range(N) if s not in ids]
        n=rank_sparse(B,1000003)
        c['specialized']+=1;c['less']+=int(n!=len(B))
        if n==len(B):good=True
        if u==1 and z in (1,-1):
            assert det(gram(A))>=det(M)*det(gram(B))
            c['minor volume']+=1
    assert good

def selected():
    c=Counter()
    for d in range(1,7):
        for a,b in ((1,1),(1,3),(-2,5)):
            example({(d,0):a,(0,d):b,(0,0):-a-b},c)
        example({(1,0):1,(0,d):-1},c)
        if d>1:example({(1,d-1):1,(0,d):1,(0,0):1},c)
    print(c)

def minors():
    c=Counter()
    for roots in ((1,2,3),(-1,2,4),(3,5),(-2,-1,1,3)):
        p=[1]
        for x in roots:p=[v-x*w for v,w in zip([0]+p,p+[0])]
        r=len(roots)
        den=det([[x**j for j in range(r)] for x in roots])
        for N in (2,5,9):
            from itertools import combinations
            a=[[0]*i+p+[0]*(N-1-i) for i in range(N)]
            vol=0
            for Q in combinations(range(N+r),r):
                m=det([[z for j,z in enumerate(row) if j not in Q] for row in a])
                v=det([[x**j for j in Q] for x in roots])
                assert abs(m*den)==abs(v)
                vol+=m*m
                c['minors']+=1
            assert det([[sum(x*y for x,y in zip(v,w)) for w in a] for v in a])==vol
            c['volumes']+=1
    print(c)

def params():
    c=Counter()
    for L in (1,3,5,11,17,21,45):
        a=9**L;b=25**L
        C={(1,0):b-1,(0,1):1-a,(0,0):a-b}
        for m in (1,2,3,7,11):
            G=mul(C,raised({(1,0):1,(0,0):-1},m-1))
            assert val(G,a,b)==0 and order_at(G,1,1)==m
            assert m**3<550*m*m*log(sum(map(abs,G.values())))
            c['orders']+=1
    for u in (1,2,3,11,300,10**6,10**12):
        for a in (0,1,100):
            N=(20*u+2)*u+1;r=(20*u+2)*u
            assert (N+r)*a+r*log(r)/2+(N+r)*log(2)/2<100*u*u*(log(2*u)+a)
            assert log((u+1)*(2*u+1))<10*log(2*u)
            c['bounds']+=1
    for v in (0,F(1,10000),F(1,2000)):
        for d in (F(1,10),F(1,2),F(501,1000),F(54,100)):
            a=F(2545,10000)
            assert (2*d+a+F(2,100000))/3<F(445,1000)
            assert d+F(448,1000)<1
            assert 3*v+F(445+446,1000)<F(9,10)
            assert (11-96*v)/43-a>F(1,10000)
            c['exponents']+=1
    assert 61*11+8*32<22*43
    assert log(10)*22<100
    print(c)
if __name__=='__main__':
    selected()
    minors()
    params()

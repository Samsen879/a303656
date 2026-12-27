#!/usr/bin/env python3
"""From here: python3 -I -B -S code/jet_extension.py"""
from collections import Counter
from itertools import product
from math import comb,prod,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coupled_cosets import rank
from many_shifts import choose,mul
from energy import fk

def lin(A,b,p):
    if not A:return []
    B={}
    for row,v in zip(A,b):
        r=row+[v]
        for j in range(len(row)):
            if not r[j]:continue
            if j not in B:
                B[j]=[(w*pow(r[j],-1,p))%p for w in r]
                break
            u=r[j]
            for k in range(j,len(r)):r[k]=(r[k]-u*B[j][k])%p
        else:
            if r[-1]:return None
    x=[0]*len(A[0])
    for j in sorted(B,reverse=True):
        x[j]=(B[j][-1]-sum(a*b for a,b in zip(B[j][:-1],x)))%p
    assert all(sum(u*v for u,v in zip(a,x))%p==t for a,t in zip(A,b))
    return x
def conv(a,b,p):
    C=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):C[i+j]=(C[i+j]+x*y)%p
    return C
def linpow(c,e,p):
    return [comb(e,k)*pow(-c,k,p)%p for k in range(e+1)]
def qrows(H,C,n,m,p):
    Q=[]
    for j in range(m+1):
        u=[0]*(len(C)*j+1)
        for a in product(range(j+1),repeat=len(C)):
            if sum(a)!=j:continue
            v=[1]
            for x,e,b in zip(C,n,a):
                v=conv(v,linpow(x,j-b,p),p)
                v=[w*choose(-e*H,b)*pow(-x,b,p)%p for w in v]
            for i,x in enumerate(v):u[i]=(u[i]+x)%p
        Q.append(u)
    return Q
def dual():
    p=1009
    T=Counter()
    for H,D,r,m in ((11,1,2,3),(13,1,3,5),(24,2,2,3),(27,1,3,4),(17,2,2,6),(3,3,2,4)):
        C=list(range(1,r+1))
        box=list(product(range(D+1),repeat=r))
        Q=[qrows(H,C,n,m,p) for n in box]
        if rank([[u[0] for u in row] for row in Q],p)<m+1:continue
        for L in [0,1,2,4,7]:
            E=L+r*m;I=[(j,k) for j in range(m) for k in range(L+r*j+1)]
            mat=[];b=[]
            for row in Q:
                for u in range(L+1):
                    mat.append([row[j][k-u] if 0<=k-u<len(row[j]) else 0 for j,k in I])
                    b.append((-row[m][0] if u==0 else 0)%p)
            g=lin(mat,b,p)
            if g is None:
                z=lin(list(map(list,zip(*mat)))+[b],[0]*len(I)+[1],p)
                assert z
                F=[0]*(H*r*D+L+1)
                for j,n in enumerate(box):
                    v=z[j*(L+1):(j+1)*(L+1)]
                    for x,k in zip(C,n):v=conv(v,linpow(x,H*k,p),p)
                    for i,x in enumerate(v):F[i]=(F[i]+x)%p
                assert not any(F[:m]) and F[m]==(-1)**(m+1)%p
                T['extended']+=1;continue
            T['obstructed']+=1
            h=[]
            for row in Q:
                y=[0]*(E+r*m+1)
                for (j,k),x in zip(I,g):
                    for i,v in enumerate(row[j]):y[E-k+i]=(y[E-k+i]+x*v)%p
                for i,v in enumerate(row[m]):y[E+i]=(y[E+i]+v)%p
                assert not any(y[E-L:E+1])
                h.append(y[:E-L])
            assert any(any(u) for u in h)
            T['tails']+=sum(any(u) for u in h)
    print(T);assert T['obstructed']*T['extended']

def flags():
    T=Counter();p=1009
    # independent rational functions v_n, plus zero, one or two constant rows
    H=23;C=[1,2,3];r=len(C);d=20
    box=list(product(range(3),repeat=3))
    for t in range(5,10):
        def evals(n):
            v=[1]+[0]*(d-1)
            for c,u in zip(C,n):
                v=mul(v,[choose(-u*H,i)*pow(-c,i,p)*pow(1-c*t,-u*H-i,p)%p for i in range(d)],p)
            return v
        V=list(map(list,zip(*(evals(n) for n in box))))
        assert rank(V,p)==d
        for s in (0,1,2):
            m=4
            def deriv(k):
                return [factorial(k)*x%p for x in V[k]]
            U=[[pow(sum((3**i)*x for i,x in enumerate(n)),j,p) for n in box] for j in range(s)]
            B=[[0]*len(box) for _ in range(9)]
            for a in range(9):
                for b in range(a+1):
                    row=deriv(b+2)
                    u=comb(a,b)*choose(2,a-b)*factorial(a-b)*pow(t,2-a+b,p)
                    for j,x in enumerate(row):B[a][j]=(B[a][j]+u*x)%p
                for i,u in enumerate(U):
                    c=choose(7-i,a)*factorial(a)*pow(t,7-i-a,p)
                    for j,x in enumerate(u):B[a][j]=(B[a][j]+c*x)%p
            R=[rank(V[:m+k+1]+B[:k+1],p) for k in range(9)]
            assert R==[m+k+1+min(k+1,s) for k in range(9)]
            T["dimensions"]+=len(R)
        # Wronskian of translates gives independent derivative coefficients
        W=[evals(n)[:12] for n in box]
        assert rank(W,p)==12
        T['translate tests']+=1
    print(T)
def hits():
    T=Counter()
    for p in fk.inert_primes(7,200):
        for H in set(fk.periods(p)):
            if H<5:continue
            C=[1-x for x in range(2,p) if pow(x,H,p)==1][:3]
            for t in range(1,p):
                if any(pow(1-c*t,H,p)!=1 for c in C):continue
                T['roots']+=1
                for n in product(range(2),repeat=3):
                    for m in [2,4]:
                        v=[1]+[0]*(m-1);w=v[:]
                        for c,e in zip(C,n):
                            def part(a):return [choose(a,i)*pow(-c,i,p)*pow(1-c*t,a-i,p)%p for i in range(m)]
                            v=mul(v,part(e*H),p);w=mul(w,part(-e*H),p)
                        assert v[0]==1 and mul(v,w,p)==[1]+[0]*(m-1)
                        T['inverse checks']+=1
    print(T)
def scales():
    T=Counter()
    for m in (1,2,10,10**4,2**120):
        for r in (3,4,9,55):
            E=10**4*r*m
            for j in [0,m,2*m,3*m,5*m]:
                a=m+j+1;h=r*(m+j)
                assert a*h*100<=m*(E+1-j-h)
                T['rank constants']+=1
    print(T)
if __name__=="__main__":
    dual();flags();hits();scales()

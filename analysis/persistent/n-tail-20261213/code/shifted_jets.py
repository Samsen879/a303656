#!/usr/bin/env python3
"""Here: python3 -I -B -S code/shifted_jets.py"""
from collections import Counter
from itertools import product, combinations
from math import comb, prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from syzygy import power,cleared,mod,series,multiply,kernel
from energy import fk
from index_mod import CRT

def moments(A,S,m,r):
    # Evaluate at enough t to interpolate degree <= (k-1)*l.
    rows=[]
    for j in range(r):
        for t in range(0,-1-(len(S)-1)*j,-1):
            b=[1-t*s for s in S];om=prod(b)
            h=[F(s,z) for s,z in zip(S,b)]
            rows.append([cleared(m**(2*j)*om**j*power(a,h,m,j)[j]) for a in A])
    return rows

def pivots(M,p):
    eye=[];ind=[]
    for i,row in enumerate(M):
        v=[x%p for x in row]
        for j,u in eye:
            if v[j]:
                v=[(x-v[j]*y)%p for x,y in zip(v,u)]
        if any(v):
            j=next(j for j,u in enumerate(v) if u)
            eye.append((j,[x*pow(v[j],-1,p)%p for x in v]))
            ind.append(i)
    return ind

def rank_test(st):
    for k in range(2,6):
        for r in range(2,6):
            d=r-1
            def simplex(k,n):
                if k==1:yield (n,);return
                for a in range(n+1):
                    for t in simplex(k-1,n-a):yield (a,)+t
            A=list(simplex(k,d))
            for m in (r,r+3):
                S=[9**i for i in range(k)]
                W=moments(A,S,m,r)
                assert len(pivots(W,1000000007))==r+(k-2)*comb(r,2)
                st['ranks']+=1

def conv(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%p
    return c
def local(p,A,S,m):
    H=(p-1)//m
    return [[cleared(x)%p for x in power([H*v for v in a],S,1,H*sum(a))] for a in A]
def shift_u(c,t,j,p):
    return [sum(comb(u,i)*t**(u-i)*c[u] for u in range(i,len(c)))%p for i in range(j)]
def check(Y,m,k,r,d,st):
    S=[Y**i for i in range(k)]
    A=[a for a in product(range(m),repeat=k) if sum(a)==d]
    W=moments(A,S,m,r)
    ker=kernel(W);assert any(ker)
    P=[p for p in fk.inert_primes(9,70) if (p-1)%m==0 and p>len(A)+r]
    # c_a=ker_a times the product of the other P_b modulo p (CRT).
    R=d*max((p-1)//m for p in P)*(len(A)-1)
    G=[local(p,A,S,m) for p in P]
    aux=[]
    for p,g in zip(P,G):
        vals=[]
        for i,w in enumerate(ker):
            x=[w%p]
            for j,z in enumerate(g):
                if j!=i:x=conv(x,z,p)
            vals.append(x+[0]*(R+1-len(x)))
        aux.append(vals)
        C=[conv(x,y,p) for x,y in zip(vals,g)]
        assert all(not any(sum(a*b for a,b in zip(w,col))%p for col in zip(*C)) for w in W)
    C=[[CRT(P,[u[i][j] for u in aux]) for j in range(R+1)] for i in range(len(A))]
    assert any(any(u) for u in C)
    st['systems']+=1
    for p,c in zip(P,aux):
        H=(p-1)//m
        for t in range(p):
            E={pow(1-s*t,H,p) for s in S}
            if len(E)!=1 or 0 in E:continue
            st['roots']+=1
            # B_c(t+u,t+v), u through j+r-1, v through r-1.
            J=min(p-r,len(A)+3)
            rows=[[0]*(J+r) for _ in range(r)]
            for a,y in zip(A,c):
                z=[F(s,1-s*t) for s in S]
                g=[mod(x,p) for x in power(a,z,-m,J+r-1)]
                h=[mod(x,p) for x in power(a,z,m,r-1)]
                v=conv(shift_u(y,t,J+r,p),g,p)
                for i,w in enumerate(h):
                    rows[i]=[(x+w*y0)%p for x,y0 in zip(rows[i],v)]
            assert not any(any(u) for u in rows)
            # Independently recompute Q_j at t+e, up to e^{r-1}.
            for j in range(J):
                out=[0]*r
                for a,y in zip(A,c):
                    z=[F(s,1-s*t) for s in S]
                    f=[mod(x,p) for x in power(a,z,-m,j+r-1)]
                    inv=[mod(x,p) for x in power(a,z,m,r-1)]
                    w=conv(shift_u(y,t,j+r,p),f,p)
                    B=conv([comb(j+i,j)*w[j+i] for i in range(r)],inv,p)
                    out=[(x+u)%p for x,u in zip(out,B)]
                assert not any(out)
                st['jet checks']+=1
                st['higher']+=r-1
def main():
    st=Counter()
    rank_test(st)
    for Y in (9,25):
        for k,m,r,d in [(3,5,2,3),(3,5,3,3),(4,3,2,2)]:
            check(Y,m,k,r,d,st)
    print(st)
if __name__=='__main__':
    assert __debug__
    main()

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/secant_edges.py"""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from math import gcd,prod,comb,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from secant_pivots import coeff,fdpol,det,ev,ordp,clean
from rms_window import log


def pivot(cols):
    R={}
    for i,z in enumerate(cols):
        x=z[:]
        for j,b in R.values():
            if x[j]:
                x=[p*b[j]-q*x[j] for p,q in zip(x,b)]
                g=gcd(*x)
                if g:x=[p//g for p in x]
        if any(x):R[i]=(next(k for k,t in enumerate(x) if t),x)
    return list(R)


def edges(I,F0,w,c):
    m=len(I);r=m*(m-1)//2
    D=max(i+j for i,j in I)
    R=4*(D+m)
    if w==0:a,b=zip(*I)
    if w==1:b,a=zip(*I)
    if w==2:a,b=zip(*[(i,-i-j) for i,j in I])
    T=sorted(set(k for i,j in zip(a,b) for k in range(j,j+i+1)))
    cols=[[comb(i,k-j) if k>=j else 0 for i,j in zip(a,b)] for k in T]
    U=pivot(cols)
    assert len(U)==m
    K0=[T[i] for i in U]
    uu=sum(K0)-sum(b)
    A=[0]*(sum(a)+1)
    for J in combinations(range(len(T)),m):
        d=det([cols[j] for j in J])
        if not d:continue
        K=[T[j] for j in J]
        assert all(k>=k0 for k,k0 in zip(K,K0))
        v=sum(K)-sum(b)
        V=prod(q-p for p,q in combinations(K,2))//prod(factorial(i) for i in range(m))
        assert V*prod(factorial(i) for i in range(m))==prod(q-p for p,q in combinations(K,2))
        t=d*V
        if v==uu:
            assert list(J)==U
            m0=t
        else:
            g=gcd(m0,t)
            assert max(abs(t),abs(m0))//g<=R**(uu+3*m*(v-uu))
            c['relative']+=1
        A[v]+=t
        c['minors']+=1
    for z in (-1,0,1,2,5):
        H=ev(A,z,1-z)
        P=[(z,1),(1,z),(1-z,1)][w]
        assert H==(-1 if w==2 and r%2 else 1)*ev(F0,*P)
    assert A[uu] and not any(A[:uu])
    c['expansions']+=1
    c['excess']+=uu>sum(comb(b.count(s),2) for s in set(b))
    return uu


def volumes(c):
    for m in (2,3,4):
        L=4;a=9**L;b=25**L
        S=[(0,0),(1,0),(0,1),(1,1),(2,0),(0,2),(3,0)]
        A=[[sum(comb(i,k)*comb(j,t-k)*a**(i-k)*b**(j-t+k)*(a-1)**k*(b-1)**(t-k)
                for k in range(t+1) if k<=i and t-k<=j) for i,j in S] for t in range(m)]
        n=len(S);Z=list(range(n));P=next(I for I in combinations(Z,m) if det([[r[i] for i in I] for r in A]))
        E=[[r[i] for i in P] for r in A];d=det(E)
        V=[]
        for j in Z:
            if j in P:continue
            H=[0]*n;H[j]=d
            for k,i in enumerate(P):
                H[i]=-det([[row[j] if u==k else row[v] for u,v in enumerate(P)] for row in A])
            assert all(sum(r[i]*H[i] for i in Z)==0 for r in A)
            V.append(H)
        Q={I:det([[r[i] for i in I] for r in A]) for I in combinations(Z,m)}
        g=gcd(*Q.values())
        U={I:det([[r[i] for i in Z if i not in I] for r in V]) for I in Q}
        h=gcd(*U.values())
        for i in Q:
            assert abs(Q[i])*h==abs(U[i])*g
            c['complements']+=1
        for B in ((1,)*n,tuple(1<<i for i in Z),tuple((1+i)**5 for i in Z)):
            K=prod(B)
            W=[[w_i*K//b_i for w_i,b_i in zip(w,B)] for w in V]
            z=F(det([[sum(x*y for x,y in zip(v,w)) for v in W] for w in W]),h**2*K**(2*len(V)))
            T=[F(abs(t)*prod(B[i] for i in I),g*prod(B)) for I,t in Q.items()]
            assert max(T)**2<=z==sum(x*x for x in T)<=len(Q)*max(T)**2
            c['covolumes']+=1


def large(c):
    for m in (52,80,105):
        D=3*m
        r=m*(m-1)//2
        R=4*(D+m)
        B=R**(20*m)
        a,b,L=1,1,0
        while a<B:
            a*=9;b*=25;L+=1
        assert a<R**(2*r+10*m)
        # Columns (i,0) or (2i,i), i=0,...,m-1. Their F are
        # respectively X^r and (2X+Y)^r by a unitriangular change.
        assert a<4**(r+2)*(factorial(m)*D**r)**2
        for G in (a-1,2*(a-1)*b+(b-1)*a):
            y=clean(G)
            assert y*10*L*R**12>=a
            if G!=a-1:
                assert y*R**12>=a*b
            c['analytic examples']+=1


def main(c):
    S=[(0,0),(1,0),(2,0),(0,2),(1,1),(2,3),(1,4),(3,5)]
    for m in range(2,6):
        r=m*(m-1)//2
        for I in combinations(S,m):
            F0=fdpol([[coeff(i,j,t) for t in range(m)] for i,j in I],r)
            if not any(F0):continue
            O=[edges(I,F0,w,c) for w in range(3)]
            assert sum(O)<=r
            D=max(i+j for i,j in I)
            L=180
            a=9**L;b=25**L
            R=4*(D+m)
            assert a>=R**(2*max(O)+10*m)
            U=(a-1)*b;V=(b-1)*a
            x=clean(ev(F0,U,V))
            assert x*(5*L)**r*R**(12*r)>=a**r
            assert x*(10*L)**sum(O)>=a**sum(O)
            c['true triples']+=1


if __name__=='__main__':
    c=Counter()
    volumes(c);main(c);large(c)
    print(c)

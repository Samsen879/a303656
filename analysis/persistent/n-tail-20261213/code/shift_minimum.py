#!/usr/bin/env python3
"""From here: python3 -I -B code/shift_minimum.py (SymPy 1.14)."""
import sys
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from random import Random
from math import gcd,lcm,prod,log
from sympy import Matrix,zeros
sys.path.insert(0,str(Path(__file__).resolve().parent))
from many_shifts import fk,rank

def exterior(A):
    r=A.rows;n=A.cols
    assert r==A.rank()
    M={I:int(A[:,I].det()) for I in combinations(range(n),r)}
    d=gcd(*M.values());M={I:x//d for I,x in M.items()}
    return M,sum(x*x for x in M.values())
def reduce(M,n,p):
    I=next(I for I,x in M.items() if x%p)
    B=[]
    for i in I:
        row=[0]*n
        for j in range(n):
            if j in I and i!=j:continue
            J=tuple(j if t==i else t for t in I)
            u=sum(a>b for k,a in enumerate(J) for b in J[k+1:])
            row[j]=(-1)**u*M[tuple(sorted(J))]%p
        B.append(row)
    return B
def independent(A):
    I=A.T.rref()[1]
    return A[I,:] if I else zeros(0,A.cols)
def loss(A,P):
    M,d=exterior(A)
    S={}
    for p,V in P.items():
        B=reduce(M,A.cols,p)
        S[p]=rank(V+B,p)-len(B)
    return d, S
def objective(A,P):
    d,S=loss(A,P)
    return d*4**A.rows*prod(p**(2*j) for p,j in S.items())
def transfer(T,S,J,P,Q,C):
    R=T[:,J]
    Z=independent(S.col_join(R))
    ZS=Matrix.hstack(*S.nullspace()) if S.rows<S.cols else zeros(S.cols,0)
    if T.rows==0:A=T
    else:
        B=(R*ZS).T.nullspace()
        if not B:A=zeros(0,T.cols)
        else:
            L=Matrix.hstack(*B).T
            L=L*int(lcm(*(int(a.q) for a in L)))
            A=L*T
    assert A.rows+Z.rows==T.rows+S.rows
    left=objective(A,P)*objective(Z,Q)
    right=objective(T,P)*objective(S,Q)
    assert left<=right
    C['transfers']+=1
    for p in P:
        extra=loss(A,{p:P[p]})[1][p]+loss(Z,{p:Q[p]})[1][p]
        base=loss(T,{p:P[p]})[1][p]+loss(S,{p:Q[p]})[1][p]
        if extra>base:C['vertical']+=extra-base
def sample():
    C=Counter();g=Random(329)
    for n in [3,4,5,6]:
        for a in range(50):
            m=g.randrange(2,n);j=g.randrange(n-m+1);J=list(range(j,j+m))
            P={};Q={}
            for p in [7,11,19]:
                h=g.randrange(1,p)
                t=[h,h% (p-1)+1][:g.randrange(1,3)]
                P[p]=[[pow(z,i,p) for i in range(n)] for z in t]
                Q[p]=[[row[i] for i in J] for row in P[p]]
            def ran(k):
                return independent(Matrix(g.randrange(k+1),k,lambda i,j:g.randrange(-2,3)))
            transfer(ran(n),ran(m),J,P,Q,C)
    for p in fk.inert_primes(7,91):
        # individual reductions intersect although the rational lines do not
        A=Matrix([[1,9,81,729]])
        B=Matrix([[1,9+p,81]])
        transfer(A,B,[0,1,2],{p:[[pow(9,i,p) for i in range(4)]]},
                 {p:[[pow(9,i,p) for i in range(3)]]},C)
    print(C);assert C['vertical']
def diff():
    g=Random(109)
    C=Counter()
    for r,s in [(1,4),(2,2),(2,3),(3,2)]:
        y=[9**i*25**j for i,j in product(range(r),range(s))]
        N=len(y)
        primes=list(fk.inert_primes(7,71))
        P={p:[[a%p for a in y]] for p in primes}
        for t in range(90):
            B=Matrix(g.randrange(N),N,lambda i,j:g.randrange(-3,4))
            if t%3==0:B=B.col_join(Matrix([y]))
            if t%3==1:B=B.col_join(Matrix([[a%primes[t%len(primes)] for a in y]]))
            A=independent(B)
            d,L=loss(A,P)
            m=prod(p for p,j in L.items() if j==0)
            if independent(A.col_join(Matrix([y]))).rows>A.rows:
                assert d*28**(2*A.rows)>=m*m;C['separated']+=1
                C['loss']+=int(m>1)
            else:
                assert d*28**(2*A.rows-2)>=sum(u*u for u in y);C['contained']+=1
            assert d*32**(2*A.rows)*prod(p**(2*j) for p,j in L.items())>=min(
                 32**2*sum(u*u for u in y),prod(primes)**2)
    print(C)
def stable():
    C=Counter()
    for p in fk.inert_primes(7,160):
        h,g=fk.periods(p)
        # The stationary lifted coordinates are torsion here.
        for base,H in [(9,h),(25,g)]:
            if H>10:continue
            n=H+4
            counts=[sum(1 for i in range(n) if i%H==t) for t in range(H)]
            assert sum(counts)==n
            a=[pow(base,i,p) for i in range(H)]
            assert len(set(a))==H
            for t in range(3):
                V=Matrix([[int(i%H==j) for i in range(n-t)] for j in range(H)])
                assert V.rank()==H and V[:,1:].rank()==V[:,:-1].rank()==H
                Z=V[:,:H].inv()*V[:,n-t-H:n-t]
                assert abs(Z.det())==1
                assert Z**H==Matrix.eye(H)
                C['stable']+=1
    for U in [1,100,10**4,10**40,10**90]:
        K=max(256,1+int(log(8*U+2)))
        W=256*K**3*(1+8)*(U+1)
        assert (W//2-8*U)>32*K**3*(U+8*U)
        assert W//2>4*(8*U+2)
        C['bounds']+=1
    print(C)
if __name__=='__main__':
    sample();diff();stable()

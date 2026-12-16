#!/usr/bin/env python3
"""From here: python3 -I -B code/affine_spectrum.py   (SymPy 1.14)"""
import sys
from pathlib import Path
from itertools import permutations, combinations
from collections import Counter
from math import comb, log
from functools import lru_cache
from sympy import Poly,ZZ,Matrix,symbols,cyclotomic_poly
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from coupled_cosets import rank

X=symbols('X')
@lru_cache(None)
def phi(d):return Poly(cyclotomic_poly(d,X),X,domain=ZZ)
def pdet(tr):
    u,v=zip(*tr)
    t=[u[i]+v[(i+1)%3] for i in range(3)]+[u[i]+v[(i+2)%3] for i in range(3)]
    assert not set(t[:3])&set(t[3:])
    cnt=Counter()
    for i,a in enumerate(t):cnt[(a-min(t),)]+=1 if i<3 else -1
    return Poly.from_dict(dict(cnt),X,domain=ZZ)
def ord_expected(A,d):
    S={(x%d,y%d) for x,y in A}
    u,v=zip(*S)
    if len(S)==1:
        a,b=A[0];c,e=A[1]
        return 2+int(all((x-a)*(e-b)==(y-b)*(c-a) for x,y in A[2:]))
    return int(len(S)==2 or len(set(u))==1 or len(set(v))==1 or
                 len({(x-y)%d for x,y in S})==1)
def direct(A,C,cyclic=None):
    u,v=zip(*A)
    assert len(A)==len(set(u))==len(set(v))==len(set(x-y for x,y in A))
    D=None
    for tr in combinations(A,3):
        P=pdet(tr)
        D=P if D is None else D.gcd(P)
        if cyclic is not None:assert P.eval(cyclic[0])%cyclic[1]==0
    D=D.primitive()[1]
    if D.LC()<0:D=-D
    xl,yl=zip(*A[:3])
    orders=set()
    for i,j in combinations(range(3),2):
        for m in (xl[i]-xl[j],yl[i]-yl[j],xl[i]-xl[j]-yl[i]+yl[j]):
            orders.update(divisors(abs(m)))
    Q=Poly(1,X,domain=ZZ)
    for d in orders:
        r=ord_expected(A,d)
        C["mul"+str(r)]+=1
        if r:
            Q=Q*phi(d)**r
            for _ in range(r):
                D=D.exquo(phi(d))
            assert not D.rem(phi(d)).is_zero
    C['extra']+=int(D.degree()>0)
    C['cases']+=1
    if cyclic is not None:
        x,p,H=cyclic
        R=(Poly(X**H-1,X)).gcd(D*Q)
        Z=Poly(1,X,domain=ZZ)
        for d in divisors(H):
            if ord_expected(A,d):
                assert d*len(A)<=2*H
                Z=Z*phi(d)
        assert R==Z and R.eval(x)%p
        C['lost']+=1
        if D.degree()==0 and C['local']<60:
            w=4*max(max(u)-min(u),max(v)-min(v))+1
            if w>66:return
            B={}
            for tr in combinations(A,3):
                T=pdet(tr)
                for j in range(w-T.degree()):
                    a=Poly(T.as_expr()*X**j,X,domain=ZZ)
                    B[a.as_expr()] = list(map(int,reversed(a.all_coeffs())))+[0]*(w-j-1-T.degree())
            M=Matrix(list(B.values()))
            assert rank(list(B.values()),1000003)==w-Q.degree()
            assert rank(list(B.values()),p)<w-Q.degree()
            assert M*Matrix([x**j for j in range(w)])%p==Matrix.zeros(M.rows,1)
            assert Q.eval(x)%p
            C['local']+=1
def scan():
    C=Counter()
    for s in range(3,8):
        for v in permutations(range(s)):
            A=list(enumerate(v))
            if len(set(i-j for i,j in A))!=s:continue
            direct(A,C)
    for a,b in [(2,5),(4,-3),(3,8),(7,12)]:
        direct([(a*i,b*i) for i in range(5)],C)
    for A in [[(0,0),(1,2),(3,1),(4,3),(5,4)],[(1,2),(2,4),(3,6),(4,8),(5,11)]]:
        if len({x-y for x,y in A})==len(A):direct(A,C)
    print('artificial',C)
    C=Counter()
    for p in fk.inert_primes(7,191):
        for X0,H in zip((9,25),fk.periods(p)):
            if H>45 or H<5:continue
            idx={pow(X0,i,p):i for i in range(H)}
            for f in divisors(H):
                if f<4:continue
                for t in range(1,min(9,p)):
                    A=[(i,idx[(t-y)%p]) for y,i in idx.items()
                       if i%(H//f)==0 and (t-y)%p in idx]
                    if len(A)<4:continue
                    if len(A)>8:A=A[:8]
                    direct(A,C,(X0,p,H))
    print('actual',C)

def checkgaps():
    C=Counter()
    for n in range(3,18):
        for u in combinations((0,)+tuple(range(1,n)),3):
            if u[0]!=0 or u[2]!=n-1:continue
            for v in permutations(range(n),3):
                if min(v)!=0 or len({a-b for a,b in zip(u,v)})<3:continue
                E=sorted([u[i]+v[j] for i in range(3) for j in range(3) if i!=j])
                assert min(u[1],u[2]-u[1])<=E[-1]-E[-3]+E[2]-E[0]
                C['patterns']+=1
    for k in [256,257,300,512,1000,3321,10**6,10**12,10**100]:
        t=log(k)
        assert log(16*k*k*t)<3*t and (8/3)*k*k-4*k>=k*k
        assert 2+(1+1/k)*(1/k**3+16*t)/32<t
        C['bounds']+=1
    for t in [1,2,3]:
        for l in range(2,7):
            for roots in [list(range(1,l+1)),[2*i+3 for i in range(l)]]:
                m=[t]+[1]*(l-1);N=sum(m)
                A=Matrix([[comb(i,j)*z**(i-j) if i>=j else 0 for i in range(N)]
                          for z,b in zip(roots,m) for j in range(b)])
                v=1
                for i,j in combinations(range(l),2):v*=(roots[j]-roots[i])**(m[i]*m[j])
                assert A.det()==v
                C['confluent']+=1
    print(C)
if __name__=='__main__':checkgaps();scan()

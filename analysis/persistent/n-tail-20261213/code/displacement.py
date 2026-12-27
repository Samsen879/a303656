# OPENBLAS_NUM_THREADS=1 python3 -I -B code/displacement.py
"""Exact displacement/valuation tests and numerical interlacing check."""
from collections import Counter
from math import prod,log,gcd,lcm
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from fold_gap import vp
import sympy as s
import numpy as np
def local(B,p):
    A=[[int(x) for x in row] for row in B.tolist()]
    D=[]
    shift=0
    while A and A[0]:
        z,i,j=min((vp(x,p),i,j) for i,v in enumerate(A) for j,x in enumerate(v))
        if z==10**6:break
        D.append(z-shift)
        a=A.pop(i)
        A=[[(a[j]*b-a[t]*v[j]) for t,b in enumerate(v) if t!=j] for v in A]
        shift+=z
    assert len(D)==B.rank()
    assert D==sorted(D)
    if B.is_square and len(D)==B.rows:assert sum(D)==vp(int(B.det()),p)
    return D
C=Counter()

def cofactor(z,r):
    n=len(z)
    Q=s.zeros(n,n)
    T=s.zeros(n,n)
    for i in range(n):
        y=[j for j in range(n) if j%r==i%r]
        A=prod(z[i]+z[j] for j in y)
        for j in y:
            Q[i,j]=A//(z[i]+z[j])
        a=[1]
        for j in y:
            if i!=j:a=[b-z[j]*c for b,c in zip([0]+a,a+[0])]
        for j,b in enumerate(a):T[i,r*j+i%r]=b
    return Q,T

def verify(z,r,p,e):
    n=len(z)
    Q,T=cofactor(z,r)
    X=s.diag(*z)
    S=s.zeros(n,n)
    for i in range(n-r):S[i,i+r]=1
    f=len({a%p**e for a in z})
    for A,B in [(Q,-X),(T,S)]:
        assert all((z[i]*s.eye(n)-B).det()%p for i in range(n))
        assert (X*A-A*B).rank()==r
        diag=local(A,p)
        ls=[e*(i//(r*f)) for i in range(n)]
        assert all(a>=b for a,b in zip(diag,ls))
        C['smith']+=1
        if sum(ls):
            C['positive']+=1
            C['sharp']+=(ls==diag)
        assert (sum(ls)*log(p) <= n*(log(int(max(map(abs,A))))+log(n)/2)+1e-7)
        if n>=2*r*f:
            assert n*e*log(p)/f<=4*r*(log(int(max(map(abs,A))))+log(n)/2)
            C['mass']+=1
        if B==S:
            assert (n/r-1)*log(min(z))<=2*log(n*int(max(map(abs,A))))+1e-8
            C['height']+=1
            if max(z)**n<10**12:
                sv=np.linalg.svd(np.array(A,dtype=float),compute_uv=False)
                assert all(min(z)*b<=a*(1+1e-5)+1e-10*sv[0] for a,b in zip(sv,sv[r:]))
                C['sv']+=1
    for p0 in (3,5):
        for h in range(1,6):
            I=[i for i,x in enumerate(z) if vp(x,p0)>=h]
            J=[i for i,x in enumerate(z) if x%p0]
            if not I or not J:continue
            U=Q.extract(I,J)
            rank=U.rank()
            if not rank:continue
            ds=local(U,p0)
            assert all(a>=h*(i//r) for i,a in enumerate(ds))
            C['sep']+=1
            C['sep_positive']+=(rank>r)

for n in range(3,12,2):
    for r in range(1,4):
        for p in (7,11):
            for e in (1,2):
                verify([1+m*p**e for m in range(1,n+1)],r,p,e)
for p,q in [(7,1),(7,3),(11,5),(19,3),(31,3),(43,3),(71,5)]:
    d=lcm(fk.order(9%p,p),fk.order(25%p,p))
    if d%q:continue
    z=[9**(q*i)*25**(q*j) for i in range(3) for j in range(3)]
    assert len({x%p for x in z})<=d//q
    for r in (1,2):
        verify(z,r,p,1)
for B in [1,2,3,4,5,7,8,9,10,16,31,32,52,99,128,255,511,1023]:
    # all odd pairs, ordered
    assert sum(s.totient(i) for i in range(1,B+1,2))>=s.Rational(B*B,16)
    L=int(B**0.5)
    assert sum(max(i,j) for i in range(1,L+1) for j in range(1,L+1) if gcd(i,j)==1)>=L**3/32
    C['lines']+=1
print(C)

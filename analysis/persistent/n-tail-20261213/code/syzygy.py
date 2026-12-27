#!/usr/bin/env python3
"""Here: python3 -I -B -S code/syzygy.py"""
from math import gcd,prod,comb
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

def series(b,s,R):
    a=[F(1)]
    for j in range(1,R+1):
        a.append(a[-1]*(-s)*(b+1-j)/j)
    return a
def multiply(a,b,R):
    return [sum(a[i]*b[j-i] for i in range(max(0,j+1-len(b)),min(len(a),j+1))) for j in range(R+1)]
def power(A,S,m,R):
    a=[F(1)]+[F(0)]*R
    for e,s in zip(A,S):
        if e:a=multiply(a,series(F(e,m),s,R),R)
    return a
def cleared(t):
    assert t.denominator==1
    return int(t)
def prim(a):
    h=gcd(*a)
    return [x//h for x in a] if h else a
def kernel(mat):
    n=len(mat[0]);basis={}
    for a in mat:
        for j in range(n):
            if not a[j]:continue
            if j not in basis:
                basis[j]=prim(a);break
            b=basis[j]
            a=prim([y*b[j]-x*a[j] for x,y in zip(b,a)])
    free=next(j for j in range(n) if j not in basis)
    a=[int(i==free) for i in range(n)]
    for j in sorted(basis,reverse=True):
        b=basis[j]
        x=-sum(v*w for v,w in zip(a,b))
        a=[v*b[j] for v in a];a[j]=x
        a=prim(a)
    assert any(a) and all(not sum(x*y for x,y in zip(row,a)) for row in mat)
    return a
def mod(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p
def run(p_list,Y,m,k,d,C,stats):
    S=[Y**i for i in range(k)]
    exps=[A for A in product(range(m),repeat=k) if sum(A)==d]
    H=[(p-1)//m for p in p_list]
    assert all(p==m*h+1 for p,h in zip(p_list,H))
    R=d*max(H)+C;Z=R//min(p_list)
    a=[power(A,S,-m,R) for A in exps]
    b=[power(A,S,m,Z) for A in exps]
    mat=[[cleared(m**(2*(i+j))*x[i-l]*y[j]) if i>=l else 0
          for x,y in zip(a,b) for l in range(C+1)] for i in range(R+1) for j in range(Z+1)]
    if d>1:mat.extend([[int(i==j) for _ in exps for j in range(C+1)] for i in range(C+1)])
    co=kernel(mat)
    cs=[co[i*(C+1):(i+1)*(C+1)] for i in range(len(exps))]
    for p,h in zip(p_list,H):
        total=[0]*(R+1)
        for A,x,y,c in zip(exps,a,b,cs):
            g=[cleared(v) for v in power([u*h for u in A],S,1,R)]
            for i in range(R+1):
                assert (mod(sum(x[i-p*j]*y[j] for j in range(i//p+1)),p)-g[i])%p==0
                stats['terms']+=1;stats['above p']+=i>=p
            total=[u+v for u,v in zip(total,multiply(c,g,R))]
        assert all(v%p==0 for v in total)
    def Q(j,t):
        U=[1-s*t for s in S]
        assert all(U)
        z=0
        for c,A in zip(cs,exps):
            cc=[sum(comb(l,i)*c[l]*t**(l-i) for l in range(i,C+1)) for i in range(j+1)]
            r=power(A,[F(s,u) for s,u in zip(S,U)],-m,j)
            z+=multiply(cc,r,j)[j]
        return cleared(z*(prod(U)*m*m)**j)
    for j in range(len(exps)):
        if any(Q(j,t) for t in range(2,C+k*j+3)):break
    else:raise AssertionError
    stats['first '+str(j)]+=1
    for p,h in zip(p_list,H):
        nonzero=any(Q(j,t)%p for t in range(2,C+k*j+3))
        for t in range(2,p):
            U={pow(1-s*t,h,p) for s in S}
            if len(U)==1 and 0 not in U:
                assert Q(j,t)%p==0
                stats['root']+=1;stats['nonzero reduction']+=nonzero
                stats['hits above p']+=R>=p
def average(stats):
    M=7
    for p in fk.inert_primes(5,143):
        for Y,f in zip((9,25),fk.periods(p)):
            W=[pow(Y,i,p) for i in range(f)]
            H=fk.periods(p)[Y==9]
            for t in range(1,min(7,p)):
                values=[pow(t-u,H,p) for u in W]
                for c,E in Counter(values).items():
                    if not c:continue
                    for k in (2,3,4):
                        T=sum(comb(sum(values[(i+j)%f]==c for j in range(M)),k) for i in range(f))
                        assert F(T,comb(M,k))>=f*max(0,F(E,f)-F(k-1,M))**k
                        stats['Jensen']+=1;stats['positive']+=T>0
                        if p<35:
                            assert T==sum(all(values[(i+j)%f]==c for j in S)
                                          for S in combinations(range(M),k) for i in range(f))
if __name__=='__main__':
    assert __debug__
    st=Counter()
    for Y in (9,25):
        run([19,23,31],Y,2,4,1,16,st)
        run([19,31],Y,3,3,1,6,st)
        run([19,31],Y,3,4,2,11,st)
        run([23,31],Y,2,5,2,9,st)
    average(st)
    print(st)

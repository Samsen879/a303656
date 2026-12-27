# OPENBLAS_NUM_THREADS=1 python3 -I -B code/stable_filtration.py
"""Exact stable minima, monomial pullbacks and projective degrees."""
from fractions import Fraction as Q
from math import comb,prod,gcd
from itertools import product
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from torus_interpolant import mk, indices
from hankel_box import det
C=Counter()
@lru_cache(None)
def row(A,k,j):
    # A coordinate point and a rational tangent in a chart.
    x,y,z,a,b,c=A
    return tuple(sum(comb(i,u)*comb(t,v)*comb(j-i-t,k-u-v)
             *x**(i-u)*y**(t-v)*z**(j-i-t-(k-u-v))*a**u*b**v*c**(k-u-v)
             for u in range(min(i,k)+1) for v in range(min(t,k-u)+1) if j-i-t>=k-u-v)
             for i,t in indices(j))
def ht2(V):
    ix=hermite_normal_form(V)
    if ix.rows!=ix.cols:return None
    m=prod(map(int,ix.diagonal()))
    d=det((V*V.T).tolist())
    assert d>0 and d%(m*m)==0
    return d//(m*m)

def height(A):return max(abs(t) for t in A[:3])
def build(E,A,lo,hi):
    _,_,rows=mk(E)
    @lru_cache(None)
    def get(r,j):
        M=Matrix(rows(j)+[row(P,k,j) for P,t in zip(A,r) for k in range(t)])
        return M,ht2(M)
    d=0
    while get(tuple(hi),d)[1] is None:d+=1
    ranges=list(product(*(range(x,y+1) for x,y in zip(lo,hi))))
    @lru_cache(None)
    def opt(j,b):
        l=[(get(r,j)[1]*b**sum(r),-sum(r),r) for r in ranges]
        x,_,r=min(l)
        assert all(u>x or all(i<=k for i,k in zip(v,r)) for u,_,v in l)
        if r!=tuple(lo):C['positive extra ranks']+=1
        C['minima']+=1
        return r,x
    return d,get,opt,ranges

def mapped(A,u):
    x,y,z,a,b,c=A
    h=(x**u,y**u,z**u)
    k=(x**(u-1)*a,y**(u-1)*b,z**(u-1)*c)
    return h+k
def checks(E,A,hi,u):
    d,get,opt,rs=build(E,A,[0]*len(A),hi)
    B=[mapped(P,u) for P in A]
    e,gt,ot,_=build(E,B,[0]*len(A),hi)
    jj0=max(e,2)
    for jj in [jj0,jj0+1]:
        j=jj*u+d
        for b in [Q(1),Q(33,32),Q(13,11),Q(2)]:
            r,v=opt(j,b);s,w=ot(jj,b)
            assert all(x<=y for x,y in zip(r,s))
            C['compressed']+=1
            assert opt(j-1,b)[1]<=v
            for D in [j-u*jj]:
                for x,t in indices(D):
                    a=indices(j)
                    U=get(r,j)[0][:,[a.index((x+u*i,t+u*l)) for i,l in indices(jj)]]
                    V=gt(s,jj)[0]
                    assert V.col_join(U).rank()==V.rows
                    C['products']+=1
    for r in rs:
        M,h=get(r,d+3)
        if all(P[2] and all(abs(v)==1 for v in P[:3]) for P in A):continue
        if not all(P[2] for P in A):continue
        for i in range(2):
            a=prod(max(abs(P[i]),abs(P[2]))**t for P,t in zip(A,r))
            assert a**6<=h*4**M.rows
            C['axis heights']+=1

def main():
    p=(1,1,1,1,2,0);r=(0,1,0,1,0,2);s=(-2,3,1,2,-1,0)
    for u in [1,2]:
        for n in [3,5,7]:
            checks([(n,1,0)],[p],[2],u)
        checks([(3,1,1)],[p,s],[1,2],u)
    checks([(3,2,1)],[p,r],[2,2],1)
    for j in range(2,9):
        for P in (r,p,s):
            v=Matrix([row(P,t,j) for t in range(3)])
            w=Matrix([row(P,t,j-1) for t in range(3)])
            for L in [(1,0,0),(0,0,1),(0,1,-1)]:
                a=indices(j)
                Z=sum((v[:,[a.index((x+u,t+y)) for x,t in indices(j-1)]]*l
                          for (u,y),l in zip(((1,0),(0,1),(0,0)),L)),
                      Matrix.zeros(3,w.cols))
                c=sum(x*y for x,y in zip(L,P))
                d=sum(x*y for x,y in zip(L,P[3:]))
                assert Z==Matrix([[c,0,0],[d,c,0],[0,d,c]])*w
                C['nilpotent slices']+=1
    print(C)
if __name__=='__main__':main()

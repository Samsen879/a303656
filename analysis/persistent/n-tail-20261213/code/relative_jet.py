# OPENBLAS_NUM_THREADS=1 python3 -I -B code/relative_jet.py
"""Exact index quotients, projected relative heights and submodule comparisons."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_quotient import (Matrix,Counter,mk,eligible,smith,index,root_data,cov,indices,
                            piv,make_arc,collisions,gcd)
from fractions import Fraction as Q
C=Counter()

def test(L,A,s,t,r,u,c,G=None):
    P,d,rows=mk(L)
    if G is None:G=eligible(L,*A)
    assert gcd(G,d)==1
    a,b=A
    for w in range(2*len(P)+1):
        if len(piv(rows(w),1000003))==len(P):break
    al=smith(rows(w))[1]
    j=w+s
    E=Matrix(rows(j));E2=Matrix(rows(j+1))
    shift=2 if a!=2 else 7
    T=E2.col_join(Matrix([[shift**i*3**k for i,k in indices(j+1)]]))
    ic={x:i for i,x in enumerate(indices(j))}
    v=w+1
    F=Matrix.hstack(*(E[:,ic[i,k+1]]-b*E[:,ic[i,k]] for i,k in indices(w)))
    p=F.rref()[1]
    H=F[:,p].inv()*E[:,ic[0,v]]
    norm=1+(b+1)*sum(map(abs,H))
    z=(s*(s+1)//2)*(1+b)**(2*(s-1))*norm**2
    pay=(j+1)*(b+1)**j
    Z=[]
    def record(X,Y,m,h):
        B=E.col_join(X)
        D=E2.col_join(Y)
        V=T.col_join(Y)
        Z.append((X.rows,m,h,index(B),cov(B),Q(cov(D),index(D)**2),Q(cov(V),index(V)**2)))
    record(Matrix.zeros(0,E.cols),Matrix.zeros(0,E2.cols),1,1)
    for k in range(1,s+1):
        W,K,h,layer=make_arc(k,min(k,t),r,u,c)
        m=collisions(G,A,d,k,min(k,t),r,u,K,layer)
        record(root_data(W,A,j,1,k),root_data(W,A,j+1,1,k),m,h)
    for i,(n,m,h,g,y,big,extra) in enumerate(Z):
        for n0,m0,h0,g0,y0,big0,extra0 in Z[:i]:
            length=n-n0
            assert m%m0==0 and g%g0==0
            assert (g//g0)%(m//m0)==0 and (m//m0)*al**length%(g//g0)==0
            assert y*h0*z**length>=y0*h*b**(2*v*length)
            assert y*h0<=y0*h*pay**(2*length)
            assert extra*big0<=big*extra0
            assert y*g0**2*extra0<=y0*g**2*extra*(shift+1)**(2*length)
            C['relative comparisons']+=1
            C['relative true index']+=m>m0
            C['extra index']+=g//g0>m//m0
            C['proper nonempty old']+=n0>0
    C['systems']+=1

if __name__=='__main__':
    for L in [[(1,0,0)],[(3,2,1)],[(5,3,4)],[(1,0,0),(3,2,1)],[(3,2,1),(5,3,4)]]:
        for a in [(2,1,3,1,1),(3,1,2,3,7),(4,2,1,2,5),(3,3,1,1,1),(5,1,1,1,8)]:
            test(L,(9,25),*a)
    for a in [(1,1,1,1,1),(2,1,1,1,1),(3,1,1,7,11),(3,3,1,1,1)]:
        test([(9,1,1),(15,1,13)],(2,2),*a,G=73)
    print(C)

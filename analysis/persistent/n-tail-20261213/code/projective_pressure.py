# OPENBLAS_NUM_THREADS=1 python3 -I -B code/projective_pressure.py
"""Projective local powers, simultaneous products, and height differences with axes."""
from math import gcd,prod
from itertools import combinations
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stable_filtration import row,ht2,indices,Matrix
from torus_interpolant import mk
from jet_weights import piv
C=Counter()
def evals(F,P):
    return sum(int(a)*x**i*y**j*z**k for (i,j,k),a in F.items()
               for x,y,z in [P[:3]])
def line(P,R):
    for i,j in combinations(range(3),2):
        g=gcd(R[i],R[j])
        if not g:continue
        U={tuple(int(a==k) for a in range(3)):v for k,v in [(i,R[j]//g),(j,-R[i]//g)]}
        assert evals(U,R)==0
        if evals(U,P):return U
    raise ValueError('repeated point')
def direct(pts,j):
    return Matrix([row(P,k,j) for P,t in pts for k in range(t)])

def check(L,R,D):
    labels=[(1,0,0)] if L==1 else [(1,0,0),(L,1,0),(L,0,1),(L,1,1),(L,1,2)]
    _,_,ev=mk(labels)
    def M(j,z):
        return Matrix(ev(j)).col_join(direct(z,j))
    d=1
    while True:
        U=M(d,R+D)
        if U.rank()==U.rows:break
        d+=1
    h0=ht2(direct(D,d))
    c=sum(t for P,t in R)
    j=d+L+c
    A=M(j,R);V=M(j,R+D)
    v,w=ht2(A),ht2(V)
    n=V.rows
    assert w*9**n>=prod(max(map(abs,P[:3]))**(2*(j-d)*t) for P,t in R+D)
    C['projective growth']+=1
    cost=Q(1)
    for P,t in D:
        # All components of R killed by products of linear forms.  For the grid,
        # use all three binomial differences independently at each place.
        H=prod(sum(map(abs,line(P,T).values()))**m for T,m in R)
        I=[abs(P[k]**L-P[l]**L) for k,l in combinations(range(3),2)]
        index=gcd(*I)
        assert index>0
        cost*=Q(max(I),2*H*index)**t
        C['true finite terms']+=int(index>1)
        C['axis terms']+=int(not all(P[:3]))
        for m in range(t):
            # Multiplication matrices on the non-reduced component use P alone
            U=direct([(P,m+1)],j)
            a=indices(j)
            for k in range(3):
                J=U[:,[a.index((x+(k==0)*L,y+(k==1)*L)) for x,y in indices(j-L)]]
                Y=direct([(P,m+1)],j-L)
                cols=sorted(piv(Y.tolist(),1000003))
                assert J[:,cols].det()==Y[:,cols].det()*P[k]**(L*(m+1))
                C['root determinants']+=1
    nD=sum(t for P,t in D)
    assert w*len(D)**(2*nD)>=v*h0*cost**2
    C['joined']+=1

def short_images():
    # Two source points with the same image, plus a retained jet ambient space.
    for u in [2,4,6]:
        for i in [1,2,3]:
            for k in [1,2,3]:
                a=(1,1,1,1,0,0);b=(-1,1,1,1,0,0)
                j=3
                B=direct([(a,i),(b,k)],j*u)
                U=B[:,[indices(j*u).index((u*x,u*y)) for x,y in indices(j)]]
                W=direct([(a,max(i,k))],j)
                assert W.col_join(U).rank()==U.rank()==max(i,k)
                C['power folds']+=1

if __name__=='__main__':
    a=(0,1,0,3,1,2);b=(0,1,1,1,2,1)
    c=(2,-1,0,1,2,0);d=(9,25,1,1,1,0);e=(2,3,7,-1,1,1)
    f=(7,3,1,1,0,1);g=(1,0,0,0,1,1)
    for L in (1,3):
        for R in [[(b,1)],[(e,2)]]:
            for D in [[(a,2),(d,1)],[(f,2),(c,1)],[(d,2),(g,2)],
                      [(d,1),(a,1),(f,1)],[(c,3)],[(d,2),(a,1),(c,1)]]:
                check(L,R,D)
    short_images()
    print(C)

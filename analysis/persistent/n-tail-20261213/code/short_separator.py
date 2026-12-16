#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/short_separator.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb,prod,lcm,gcd
from pathlib import Path
import sys
import sympy as s
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from torus_interpolant import mk,basis,eligible,piv,inputs,indices
X,Y=s.symbols('X Y')
def kernel(M):
    m=DomainMatrix.from_Matrix(M).convert_to(s.ZZ)
    U,L,V=(a.to_Matrix() for a in smith_normal_decomp(m))
    assert L*M*V==U
    assert all(U[i,i] for i in range(M.rows))
    return V[:,M.rows:].T
def ext(a):
    x=0;w=[]
    for y in a:
        if x==y==0:w.append(0);continue
        h,k,r=map(int,s.gcdex(x,int(y)))
        assert h*x+k*y==r and r>0
        w=[z*h for z in w]+[k];x=r
    assert x>0 and sum(i*j for i,j in zip(w,a))==x
    return x,w
def pol(A,I):
    return s.Poly.from_dict(dict(zip(I,A)),(X,Y),domain=s.ZZ)
def norm(f):
    return int(sum(abs(x) for x in f.coeffs()))
def vec(f,I):
    d=f.as_dict()
    assert set(d)<=set(I)
    return s.Matrix([d.get(i,0) for i in I])
def jet(P,u,v,I):
    x,y=P
    V=[comb(i,u)*comb(j,v)*x**(i-u)*y**(j-v) if i>=u and j>=v else 0 for i,j in I]
    d=lcm(*(w.denominator for w in V))
    return [int(w*d) for w in V]
def elim(f,A):
    a,b=A
    z=f.eval({X:a,Y:b})
    d=f.eval(X,a).as_expr()
    def div(P,D):
        q,t=s.div(s.Poly(P,X,Y,domain=s.ZZ),s.Poly(D,X,Y,domain=s.ZZ))
        assert t.is_zero
        return q
    return div(f.as_expr()-d,X-a),div(d-z,Y-b)
def roundshift(P,B,I,A,C):
    n=len(B);a,b=A
    h=max(norm(g) for g in B)
    t=P.eval({X:a,Y:b})
    k=max(range(n),key=lambda i:abs(B[i].eval({X:a,Y:b})))
    z=B[k].eval({X:a,Y:b})
    assert t*z
    V=s.Matrix.hstack(*(vec(f,I) for f in B))
    coeff=V.gauss_jordan_solve(vec(P,I))[0]
    # z B_i - B_i(A) B_k = (B_i-B_i(A)) B_k - (B_k-z) B_i
    U=[elim(f,A) for f in B];W=Counter()
    for i,q in enumerate(coeff):
        for j in range(2):
            for v,e in U[i][j].terms():W[k,j,v]+=e*q/z
            for v,e in U[k][j].terms():W[i,j,v]-=e*q/z
    E=P.as_expr()-s.Rational(t,z)*B[k].as_expr()
    G=P.as_expr()
    V=0
    for (i,j,(r,w)),val in W.items():
        if not val:continue
        Q=X**r*Y**w*(X-a if j==0 else Y-b)*B[i].as_expr()
        E-=val*Q
        q=s.floor(val+s.Rational(1,2))
        G-=q*Q;V+=1
        C['rounds']+=int(q!=0)
    assert s.expand(E)==0
    G=s.Poly(G,X,Y,domain=s.ZZ)
    assert G.eval({X:a,Y:b})==t
    assert norm(G)<=h*(abs(t/z)+V*(1+max(a,b))/s.Integer(2))
    assert max(G.degree(X),G.degree(Y))<=2*max(i for i,j in I)+1
    C['round tests']+=1
    C['improved']+=int(norm(G)<norm(P))
def run():
    C=Counter()
    for L in inputs():
        P,D,rows=mk(L)
        if len(P)>9 or D>16:continue
        T=next(i for i in range(1,2*D+2) if len(piv(rows(i),1000003))==len(P))
        R=T+1;n=len(P);t=min(n,R)
        assert max(d for d,u,v in L)<=2*n*n
        I=indices(T+t)
        if len(I)>120:continue
        U=kernel(s.Matrix(rows(T+t)));C['input']+=1
        for a,b in [(9,25),(81,625)]:
            g,co=ext(U*s.Matrix([a**i*b**j for i,j in I]))
            G=eligible(L,a,b) if set([d for d,u,v in L])<={1,3,5,9,15} else None
            if G:
                assert g%G==0 and g<=G*(16*R)**(18*R)
                C['gcd']+=1
            P0=pol(s.Matrix([co])*U,I)
            assert P0.eval({X:a,Y:b})==g
            B={e:basis(e) for e,u,v in L}
            # Test joint spectrum with a nonintegral root and rectangular jets.
            if n>4:continue
            for i0,j0 in [(0,0),(1,0),(0,1),(1,1),(-1,-1)]:
                extra=[((F(3,2),F(b)),0,0),((F(a),F(b+1)),0,0)]
                # Add a non-semisimple part over an original point if present.
                if (1,0,0) in L:extra.append(((F(1),F(1)),1,0))
                H=(2*X-3)*(Y-b-1)
                if (1,0,0) in L:H*=X-1
                if i0>=0:
                    extra += [((F(a),F(b)),i,j) for i in range(i0+1) for j in range(j0+1)]
                    H*=(X-a)**i0*(Y-b)**j0
                P1=P0*s.Poly(H,X,Y,domain=s.ZZ)
                d=max(P1.degree(X),P1.degree(Y),3)
                J=list(product(range(d+1),repeat=2))
                A=[[B[e][(x*u+y*v)%e][k] for x,y in J]
                    for e,u,v in L for k in range(len(B[e][0]))]
                M=s.Matrix(A+[jet(q,i,j,J) for q,i,j in extra])
                r=M*vec(P1,J)
                if i0>=0:
                    assert not any(r[:-1]) and r[-1]
                    C['socle']+=1
                else:
                    assert not any(r)
                    C['extra']+=1
                    if len(J)<=36:
                        Z=[]
                        for v in M.nullspace():
                            z=lcm(*(int(q.q) for q in v))
                            Z.append(pol([int(q*z) for q in v],J))
                        assert len(Z)==M.cols-M.rows
                        # Enlarge the input by an integral zero-valued displacement.
                        S=Z[0]*(int(Z[1].eval({X:a,Y:b})))-Z[1]*(int(Z[0].eval({X:a,Y:b})))
                        P2=P1+S*(10**30)
                        roundshift(P2,Z,J,(a,b),C)
    print(C)
if __name__=='__main__':run()

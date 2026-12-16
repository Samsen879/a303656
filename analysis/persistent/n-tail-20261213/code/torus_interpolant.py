#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/torus_interpolant.py"""
from collections import Counter
from fractions import Fraction
from math import gcd,lcm,prod,ceil,sqrt,log
from pathlib import Path
from random import Random
import sys
import numpy as np
from sympy import cyclotomic_poly, Poly, Symbol, Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
sys.path.insert(0,str(Path(__file__).resolve().parent))
from centered_products import indices,vertices
from jet_weights import piv
from quiet_torsion import subgroup
from energy import fk,fac

def basis(e):
    z=Symbol('z')
    F=list(map(int,reversed(Poly(cyclotomic_poly(e,z),z).all_coeffs())))
    t=len(F)-1
    V=[[1]+[0]*(t-1)]
    for _ in range(e):
        u=[0]+V[-1][:-1]
        V.append([x-V[-1][-1]*y for x,y in zip(u,F)])
    assert V[-1]==V[0]
    return V[:-1]
def mk(L):
    B={e:basis(e) for e,u,v in L}
    ls=[(e,u,v,len(B[e][0])) for e,u,v in L]
    P,D=vertices(L,True)
    assert sum(x[3] for x in ls)==len(P)
    def rows(T):
        return [[B[e][(x*u+y*v)%e][a] for x,y in indices(T)] for e,u,v,j in ls for a in range(j)]
    return P,D,rows
def smith(M):
    r=smith_normal_form(Matrix(M),domain=ZZ)
    V=[abs(int(r[i,i])) for i in range(len(M))]
    assert all(V) and all(y%x==0 for x,y in zip(V,V[1:]))
    return prod(V),V[-1]
def inputs():
    yield [(1,0,0)]
    for t in (3,5,7,9,15):
        for i in (1,2):
            L=[(t,1,j) for j in range(i)]
            yield L
            yield [(1,0,0)]+L
    yield [(1,0,0),(3,1,0),(3,1,1),(3,0,1),(9,1,2),(9,1,5)]
    yield [(3,1,2),(5,0,1),(15,1,1),(15,2,1)]
    yield [(5,1,1),(7,2,3),(9,1,4),(15,2,1)]
    for p in fk.inert_primes(7,120):
        d=lcm(fk.order(9,p),fk.order(25,p))
        if d>32:continue
        z=subgroup(p,d)
        a,b=[next(i for i in range(d) if pow(z,i,p)==w%p) for w in [9,25]]
        L=[(d,a,b)]
        if b:L.append((d,1,0))
        yield L
def eligible(L,x,y):
    P,D=vertices(L,True)
    assert (x*y)%2
    g=gcd(x**D-1,y**D-1)
    if g.bit_length()>60:return
    r=1
    for p,j in fac(g).items():
        assert D%p
        # A primitive matching pair gives a unique indicator modulo p.
        d=lcm(fk.order(x,p),fk.order(y,p))
        z=1 if d==1 else subgroup(p,d)
        if any((pow(z,a*i,p),pow(z,b*i,p))==(x%p,y%p)
               for e,a,b in L if e==d for i in range(d) if gcd(i,d)==1):
            r*=p**j
    return r
def main():
    out=Counter();rng=Random(991)
    for L in inputs():
        P,D,rows=mk(L)
        n=len(P)
        for T in range(1,D+2*n+1):
            R=rows(T);c=list(piv(R,1000003))
            if len(c)==n:break
        assert len(c)==n
        t=min(n,T+1)
        # Square of a determinant in the Fourier coordinates.
        d2=abs(int(Matrix([[r[i] for i in c] for r in R]).det()))**2
        for e,u,v in L:
            d=len(basis(e)[0])
            z=e**d
            for p in fac(e):z//=p**(d//(p-1))
            d2*=z
        assert 0<d2<=n**n
        A=rows(T+t-1)
        index,last=smith(A)
        assert last**t<=d2*D**(2*t*(t-1))
        out['Smith']+=1;out['max factor']=max(out['max factor'],last)
        out['nonsaturated']+=int(last>1)
        for p,m in fac(last).items():
            e=fac(d2).get(p,0)
            assert m*t<=e+Fraction(2*t*(t-1)*int(D%p==0),p-1)
            out['valuations']+=1
        u=np.array(list(P),dtype=float)
        W=np.exp((2j*np.pi/D)*(u@np.array(indices(T+t-1),dtype=float).T))
        s=np.linalg.svd(W,compute_uv=False)
        assert s[-1]>1e-7
        for _ in range(4):
            C=np.array([rng.random()+1j*rng.random() for _ in P])
            C/=max(abs(C))
            if rng.randrange(2):
                C[:]=0;C[rng.randrange(len(C))]=1
            assert max(abs(C@W))>=np.exp(-4*t*log(4*D*n)-2*n/t*log(2*n))
            out['Fourier']+=1
        if set(fac(D))<={3,5} and D<=45:
            for r in [1,2]:
                x,y=9**r,25**r
                G=eligible(L,x,y)
                if not G:continue
                M=rows(T+t)
                U,_=smith(M);Z,_=smith(M+[[x**i*y**j for i,j in indices(T+t)]])
                assert Z%U==0
                v=Z//U
                assert v%G==0 and G*last%v==0
                if G>1:out['nontrivial gcd']+=1
                out['compressed gcd']+=1
    print(out)
if __name__=='__main__':main()

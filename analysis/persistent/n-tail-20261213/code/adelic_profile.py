# OPENBLAS_NUM_THREADS=1 python3 -I -B code/adelic_profile.py
"""Checks for ADELIC_PROFILE. Uses SymPy, NumPy; floating output only for diagnostics."""
from math import gcd, log, prod, ceil, exp, e, sin, pi
from itertools import product
from pathlib import Path
import sys
from random import Random
import numpy as np
import sympy as sy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from torus_interpolant import mk, indices, piv, smith
from short_separator import kernel

rng = Random(584)


def labels(d, s):
    return [(s*t % d, t) for t in range(d) if gcd(t,d)==1]


def inv():
    n = 0
    q = 0
    for d in (3,5,9,15,25,27,45,75,81):
        slopes = [u for u in range(d) if gcd(u,d)==1]
        for _ in range(8):
            S = rng.sample(slopes,rng.randrange(1,min(6,len(slopes))+1))
            F = [x for u in S for x in labels(d,u)]
            for R in sorted({max(2,int(d**.5)),d//2+1,d}):
                C = R*log(4*d/R)
                t = min(R,len(F))
                for k in range(5):
                    Y = rng.sample(F,t)
                    P = Y[0]
                    P1 = {x for x,y in Y if x!=P[0]}
                    P2 = {y for x,y in Y if x==P[0] and y!=P[1]}
                    a = prod(2*sin(pi*abs(i-j)/d) for T,j in [(P1,P[0]),(P2,P[1])] for i in T)
                    assert a >= exp(-C)
                    n+=1
            if len(F)>55:
                continue
            points = np.array(F)
            for R in range(2,d+1):
                if R*(R+1)<2*len(F):
                    continue
                A = np.exp((2j*pi/d)*(points@np.array(list(indices(R-1))).T))
                if np.linalg.matrix_rank(A,tol=1.e-7)==len(F):
                    cols = np.array(list(indices(R+min(len(F),R)-2)))
                    B = np.exp((2j*pi/d)*(points@cols.T))
                    sv = np.linalg.svd(B,compute_uv=False)
                    E = R*log(4*d/R)+len(F)*log(16*R)/R
                    assert log(sv[-1]) > -10*E
                    q+=1
                    break
    print("axis products",n,"spectra",q)


def local():
    # Compare the row index and gcd after restriction in boxes with exact matching masses.
    n = pos = sides = 0
    for d in (3,5,9,15):
        for S in ([1],[2],[1,2]):
            if d>=15 and len(S)>1:
                continue
            P,D,rows = mk([(d,s,1) for s in S])
            N=len(P)
            R=next(r for r in range(2,d+1)
                   if r*(r+1)>=2*N and len(piv(rows(r-1),1000003))==N)
            W=R+min(N,R)-2
            if W>13:
                continue
            B=rows(W)
            _,a=smith(B)
            assert log(a)<=5*(R*log(4*d/R)+N*log(16*R)/R)
            V=kernel(sy.Matrix(rows(W+1)))
            I=indices(W+1)
            for b in (2,4,7,8,25):
                for x in (9,b,b*b,b**2+d):
                    g=gcd(*(int(z) for z in V*sy.Matrix([x**i*b**j for i,j in I])))
                    M=gcd(x**d-1,b**d-1)
                    L=1
                    for p,v in sy.factorint(M).items():
                        if d%p==0:
                            continue
                        if sy.n_order(b,p)!=d:
                            continue
                        for s in S:
                            if pow(b,s,p)==x%p:
                                assert pow(b,s,p**v)==x%(p**v)
                                L*=p**v
                                break
                    if gcd(d,M)==1:
                        assert g%L==0 and a*L%g==0
                    assert g%L==0
                    pos+=L!=1
                    n+=1
                    # At d-primary places, product outside nearest root is at least |d|_p.
                    for p in sy.factorint(d):
                        for t in (x,b):
                            if (t**d-1)%p:
                                continue
                            m=sy.multiplicity(p,t**d-1)
                            # For an odd p, write t=Teich(t) times an element of 1+p.
                            assert m==sy.multiplicity(p,t**(p-1)-1)+sy.multiplicity(p,d)
                            sides+=1
    print("finite examples",n,"matched",pos,"ramified",sides)


def tower():
    # A=(2 xi_q,2). Check all residues and finite mass exactly in these d.
    n=0
    for d in (45,75,135,225,375,405,675,1125,1215):
        c=2**d-1
        for p in (3,5):
            c//=gcd(c,2**(d//p)-1)
        F=(2**d-1)*(2**(d//15)-1)//((2**(d//5)-1)*(2**(d//3)-1))
        assert c==F and gcd(F,15)==1
        for r in (15,45,75):
            if d%r or r==d:
                continue
            q=d//r
            S={(1+r*j)%d for j in range(1,q) if gcd(j,q)==1}
            assert len(S)==sy.totient(q)
            assert all(gcd(s,d)==1 and pow(2,(s-1)*q,F)==1 for s in S)
            for ell in (3,5):
                assert gcd(F,pow(2,d//ell,F)-1)==1
            assert abs(log(F)-sy.totient(d)*log(2))<2
            n+=1
    print("algebraic tower",n)


if __name__ == '__main__':
    inv()
    local()
    tower()

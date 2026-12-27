#!/usr/bin/env python3
"""Here (requires SymPy): python3 -I -B code/jet_cost.py"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations,combinations
from math import prod,comb
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from index_mod import CRT
from syzygy import series
from sympy import symbols, Poly, ZZ
x=symbols('x')
T=Poly(x,x,domain=ZZ)
one=Poly(1,x,domain=ZZ)
def vector(a):return Poly.from_list(a[::-1],gens=x,domain=ZZ)
def jet(P,i):return vector([int(P.nth(k))*comb(k,i) for k in range(i,P.degree()+1)])
def radical(P):return P.sqf_part().primitive()[1]
def scalar(P,a):return P.mul_ground(a)
def size(P):return sum(abs(int(v)) for v in P.all_coeffs())
def primitive(P):return P.primitive()[1]
def test(P,Y,m,J,r,st):
    N=3;D=max((p-1)//m for p in P)
    S=[Y**i for i in J]
    A=[one-s*T for s in S]
    O=prod(A)
    U=[vector([CRT(P,[comb((p-1)//m,i)*(-s)**i%p for p in P]) for i in range(D+1)]) for s in S]
    C=[U[1]-U[2],U[2]-U[0],U[0]-U[1]]
    Z=one+T
    C=[c*Z**r for c in C]
    if r:
        # At xi=-1 force order r by an exact rational truncated cancellation.
        h=series(F(-1,m),F(S[1],1+S[1]),r)
        t=series(F(1,m),F(S[0],1+S[0]),r)
        a=[sum(h[i]*t[j-i] for i in range(j+1)) for j in range(r)]
        M=prod(P)*prod(v.denominator for v in a)
        C[0]-=sum(int(v*M)*Z**j for j,v in enumerate(a))
        C[1]+=M*one
    for p in P:
        assert not any(int(v)%p for v in sum(c*B**((p-1)//m) for B,c in zip(A,C)).all_coeffs())
    def row(j):
        R=[]
        for i in range(N):
            Q=O.exquo(A[i])
            h=series(F(-1,m),S[i],j)
            R.append(sum(jet(C[i],j-l)*Q**l*O**(j-l)*int(m**(2*j)*h[l]) for l in range(j+1)))
        return R
    L=[row(i) for i in range(N)]
    W=sum((-1)**sum(q[i]>q[j] for i,j in combinations(range(N),2))*
          prod(L[i][q[i]] for i in range(N)) for q in permutations(range(N)))
    assert W
    q=next(sum(u) for u in L if sum(u))
    for p in P:
        roots={a for a in range(1,p) if len(B:={pow(1-s*a,(p-1)//m,p) for s in S})==1 and 0 not in B}
        assert all(not int(q.eval(a))%p for a in roots)
    g=radical(q)
    g=g.exquo(g.gcd(O))
    W0=W;debt=1
    for j in range(15):
        a=sum(row(j))
        b=g.gcd(a)
        z=primitive(g.exquo(b))
        if z.degree()>0:
            R=abs(int(a.resultant(z)))
            assert 0<R<=size(a)**z.degree()*size(z)**a.degree()
            for p in P:
                roots=[t for t in range(p) if not z.eval(t)%p and not a.eval(t)%p]
                assert R%p**len(roots)==0
                st['payments']+=len(roots)
            st['factor groups']+=1
        if j>=N:
            debt*=size(b)
            W=W.exquo(b)
            st['extra jets']+=b.degree()
        g=b
        if g.degree()==0:break
    else:raise AssertionError
    assert debt<=size(W0)*2**W0.degree()
    st['W']+=1
    if r:assert W0.rem(Z**(r-N+1)).is_zero
if __name__=='__main__':
    assert __debug__
    stats=Counter()
    for Y in (9,25):
        for m,P in [(2,[11,19,23]),(3,[19,31])]:
            for J in [(0,1,2),(1,3,4)]:
                for r in (0,7):test(P,Y,m,J,r,stats)
    print(stats)

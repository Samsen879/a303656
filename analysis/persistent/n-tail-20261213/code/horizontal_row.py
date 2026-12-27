#!/usr/bin/env python3
"""From here: python3 -I -B -S code/horizontal_row.py"""
from collections import Counter
from itertools import product
from math import prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_extension import qrows,linpow,conv
from many_shifts import choose,mul
from energy import fk
from coupled_cosets import rank

def case(p,H,C,T,m,L,D,cnt):
    r=len(C);E=L+r*m
    assert m*(len(T)+1)>r*D*H+L and m<p
    assert all(all(pow(1-c*t,H,p)==1 for c in C) for t in T)
    def unit(c,t,k,e):
        assert (1-c*t)%p
        return [choose(e,j)*pow(-c,j,p)*pow(1-c*t,e-j,p)%p for j in range(k)]
    def principal(j):
        parts=[]
        for t in [0]+T:
            e=m+int(t==0)-j
            if e<=0:continue
            v=[(-1)**(m+j)]+[0]*(e-1)
            if t:
                v=mul(v,[choose(-m-1,k)*pow(t,-m-1-k,p)%p for k in range(e)],p)
                v=[x*pow(-t,m,p)%p for x in v]
            for x in T:
                if t!=x:v=mul(v,unit(pow(x,-1,p),t,e,-m),p)
            for x in C:v=mul(v,unit(x,t,e,-j),p)
            parts.extend((t,e-i,w) for i,w in enumerate(v))
        return parts
    rows=[principal(j) for j in range(m+1)]
    def ppval(j,z):
        return sum(v*pow(z-t,-l,p) for t,l,v in rows[j])%p
    # Laurent exponents of S^{E+1} q_j down to 0
    G=[]
    for j in range(m+1):
        y=[0]*(E+1)
        for t,l,v in rows[j]:
            for i in range(E+2-l):
                y[E+1-l-i]=(y[E+1-l-i]+v*comb(l+i-1,i)*pow(t,i,p))%p
        G.append([0 if k<r*(m-j) else x for k,x in enumerate(y)])
    assert G[m]==[0]*E+[1]
    def val(v,z):return sum(a*pow(z,k,p) for k,a in enumerate(v))%p
    au=[z for z in range(1,p) if z not in T and all((1-c*z)%p for c in C)]
    for n in product(range(D+1),repeat=r):
        Q=qrows(H,C,n,m,p)
        v=[0]*(E+1)
        for a,b in zip(Q,G):
            for i,x in enumerate(conv(a,b,p)[:E+1]):v[i]=(v[i]+x)%p
        assert not any(v[r*m:])
        cnt["columns"]+=1;cnt['nonzero tails']+=int(any(v))
        for z in au[:4]:
            A=(-1)**m*pow(z,E-m,p)*prod(pow(1-z*pow(t,-1,p),-m,p) for t in T)%p
            P=prod(pow(1-c*z,H*e,p) for c,e in zip(C,n))%p
            row=sum((pow(z,E+1,p)*ppval(j,z)-val(G[j],z))*val(Q[j],z)
                    for j in range(m))%p
            assert val(v,z)==(A*P-row)%p
            cnt['rational evaluations']+=1
    cnt['trials']+=1
def pole_windows():
    p=1009;H=23;C=[1,2,3]
    box=list(product(range(3),repeat=3))
    cnt=Counter()
    for t in [0,1,-2,5,6,7]:
        R=[[] for _ in range(12)]
        # reciprocal powers in local coordinate, no pole at t
        for n in box:
            v=[1]+[0]*11
            for x,b in zip(C,n):
                v=mul(v,[choose(-b*H,j)*pow(x,j,p)*pow(t*x+1,-b*H-j,p)%p for j in range(12)],p)
            for i,a in enumerate(v):R[i].append(a)
        for m in range(1,9):
            assert rank(R[:m+1],p)==m+1
            for j in range(m+1):
                # v(t) - sum_{k<m}(-z)^k v^[k](t+z)
                w=[x*((j==0)-sum((-1)**k*comb(j,k) for k in range(min(m,j+1))))%p for x in R[j]]
                assert w==([0]*len(box) if j<m else [x*(-1)**m%p for x in R[m]])
                cnt["first transverse order"]+=1
    print(cnt)

if __name__=="__main__":
    Tally=Counter()
    for p in fk.inert_primes(7,80):
        for H in sorted(set(fk.periods(p))):
            for r in (1,2,3):
                C=list(range(1,r+1))
                T=[x for x in range(1,p) if all(pow(1-c*x,H,p)==1 for c in C)]
                if not T:continue
                for D in (1,2):
                    for L in (0,3):
                        m=(r*H*D+L)//(len(T)+1)+1
                        if m<=min(10,p-1):case(p,H,C,T,m,L,D,Tally)
    print(Tally);assert Tally["nonzero tails"]
    pole_windows()

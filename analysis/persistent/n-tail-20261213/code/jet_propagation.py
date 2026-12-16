# OPENBLAS_NUM_THREADS=1 python3 -I -B code/jet_propagation.py
"""Finite-place cluster algebra, archimedean filters and propagation inequalities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,comb,log
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
cnt=Counter()
X,Y,Z=sp.symbols("X Y Z")

def place(d,z,p):
    # Order after removing the p-part, then the exact p-part exponent.
    m=d//gcd(z,d)
    a=0
    while m%p==0:
        m//=p
        a+=1
    return m,a

def local(N):
    P=list(product(range(N),repeat=2))
    for p in sp.factorint(N):
        for a in P:
            K=max(place(N,z,p)[1] for z in a)
            for b in P:
                if a==b:continue
                m=[place(N,x-y,p) for x,y in zip(a,b)]
                if max(t[0] for t in m)>1:
                    cnt['p-units']+=1
                    continue
                L=max(place(N,z,p)[1] for z in b)
                if K==L:
                    assert 1<=max(t[1] for t in m)<=K
                    cnt['sibling']+=1
                elif L>K:
                    assert max(t[1] for t in m)==L
                    cnt['higher']+=1
                else:
                    i=next(i for i,z in enumerate(a) if place(N,z,p)[1]==K)
                    f=N//p**place(N,1,p)[1]
                    # The chosen p-full coordinate is separated by a lower grid polynomial.
                    assert (f*p**L*b[i])%N==0
                    assert N//gcd(f*p**L*a[i],N)==p**(K-L)
                    cnt['lower']+=1

def algebra():
    for d in (1,2,3,4,5,6,7,8,9,10,12,15,18,20,21):
        ff=sp.Poly(sp.cyclotomic_poly(d,Z),Z)
        for a,b in [(1%d,b) for b in range(d)]+[(b,1%d) for b in range(d)]:
            c=9 if a else 25 if b else 1
            q=gcd(int(ff(c)),c**a-9,c**b-25)
            assert q<=225**int(d**.5)
            for p in sp.factorint(q):
                y=q;e=0
                while y%p==0:
                    y//=p;e+=1
                f=d
                while f%p==0:f//=p
                e0=1 if p==2 else lcm(fk.order(9,p),fk.order(25,p))
                assert e0==f
                assert (d%p!=0) or e==1
            cnt['places']+=1

def filter_test():
    # In Q[Z]/Phi_N all phases are represented exactly. Use a geometric kernel
    # followed by a long finite difference of a fixed polynomial mode.
    for N in (3,4,5,6,10,12):
        R=sp.Poly(sp.cyclotomic_poly(N,Z),Z)
        for u in range(1,N):
            m=N//gcd(u,N)
            for h in range(3):
                a=sp.Poly(sum(X**i for i in range(m)),X)**(h+1)
                terms=[(int(i),int(c)) for (i,),c in a.terms()]
                for s in (1,11,43):
                    A=0
                    B=[0]*N
                    for v,c in terms:
                        for i in range(h+1):
                            j=v+i*s
                            w=c*(-1)**(h-i)*comb(h,i)*comb(j,h)
                            A+=w
                            B[u*j%N]+=w
                    assert A==m**(h+1)*s**h
                    assert sp.Poly(sum(c*Z**i for i,c in enumerate(B)),Z).rem(R).is_zero
                    cnt['filters']+=1
    # Conjugate child zeros imply exact p-power in every coefficient over parent.
    for d in (3,5,7,9,15):
        M=sp.Poly(sp.cyclotomic_poly(d,Z),Z)
        for p in (3,5,7,11):
            if d%p==0:continue
            for t in (1,2,3):
                f=sp.Poly(sp.cyclotomic_poly(d*p,Z),Z)**t
                x=f.rem(M)
                assert not x.is_zero and all(v%p**t==0 for v in x.all_coeffs())
                assert gcd(*map(int,x.all_coeffs()))==p**t
                cnt['child']+=1

def weight():
    for J in (32,100,1000,6000):
        L=2+log(J)
        powers=[]
        for p in sp.primerange(2,J+1):
            q=p
            while q<=J:
                powers.append((q,p))
                q*=p
        sums=[0.]*(J+1)
        for d in range(1,J+1):
            sums[d]+=2*log(d)
        for q,p in powers:
            for d in range(1,J//q+1):
                sums[d]+=2*log(p)/q
                sums[d*q]+=log(p)*p/(p-1)
        for d in range(1,J+1):
            assert sums[d]<=12*L
            cnt['weighted rows']+=1
    for D in (1,2,3,10,40):
        for q in (1,3,5,7):
            for k,t in product(range(1,12),repeat=2):
                assert max(q*k,t)+(D-1)*t>=q*k+(D-1)*t
                cnt['overlap']+=1
    # Worst large parameters after cancelling L,H and d, by exact fractions.
    assert F(4,10**6)+F(2000,10**6)+F(25344,10**12)<1
    assert F(12*88,10**4)<1
    assert F(2*22,1-F(24,48))==88

if __name__=='__main__':
    for n in (6,9,10,12,15,18,20):
        local(n)
    algebra()
    filter_test()
    weight()
    print(cnt)

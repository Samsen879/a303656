#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/degree_descent.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, lcm, comb
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from rms_window import log, G

X,Y,Z=sp.symbols("X Y Z")
counts=Counter()


def norm(P):
    return int(sum(abs(i) for i in P.coeffs()))


def stabilizer(P,t):
    i,j=P.monoms()[0]
    return [(a,b) for a,b in product(range(t), repeat=2)
            if all(((r-i)*a+(s-j)*b)%t==0 for r,s in P.monoms())]


def order(P,x,y):
    Q=sp.Poly(P.as_expr().subs({X:X+x,Y:Y+y}).expand(),X,Y)
    return min(i+j for i,j in Q.monoms())


def image_curve(a,b,c,d,t):
    # Image under (X,Y) -> (X^t,Y^t) of c(X^a-1)+d(Y^b-1).
    u,v=gcd(a,t),gcd(b,t)
    R=sp.resultant(Z**(t//u)-X**(a//u),
            (c+d-c*Z)**(t//v)-d**(t//v)*Y**(b//v),Z)
    return sp.Poly(R,X,Y).primitive()[1]


def descent():
    T=(1,3,5,9)
    for L in (1,3,5):
        for a,b in ((1,1),(3,1),(1,5),(3,3),(5,5),(3,5),(9,1)):
            c,d=25**(L*b)-1,1-9**(L*a)
            g=gcd(c,d)
            c//=g
            d//=g
            U=sp.Poly(c*(X**a-1)+d*(Y**b-1),X,Y)
            assert U.eval({X:9**L,Y:25**L})==0
            pulled={}
            for t in T:
                st=stabilizer(U,t)
                s=len(st)
                assert s==gcd(t,a)*gcd(t,b)
                C=image_curve(a,b,c,d,t)
                R=sp.Poly(C.as_expr().subs({X:X**t,Y:Y**t}),X,Y)
                B=R.exquo(U)
                assert B.eval({X:9**L,Y:25**L})!=0
                assert C.eval({X:9**(L*t),Y:25**(L*t)})==0
                assert C.total_degree()*s==t*U.total_degree()
                # Whole norm at three specializations (constant coefficient included).
                for x,y in ((0,0),(1,2),(3,-2)):
                    f=sp.resultant(X**t-x**t,U.as_expr(),X)
                    w=sp.resultant(Y**t-y**t,f,Y)
                    assert abs(w)==abs(R.eval({X:x,Y:y}))**s
                    counts['norm values']+=1
                m=order(C,1,1)
                assert m>=1
                pulled[t]=R,C,st
                counts['images']+=1
                counts['nontrivial kernel']+=s>1
            for t,u in combinations(T,2):
                if gcd(t,u)>1: continue
                R,C,st=pulled[t]
                S,D,su=pulled[u]
                # In these examples no other common component is possible.
                assert sp.gcd(R,S).primitive()[1] in (U,-U)
                counts['common pullbacks']+=1
                for i,j,E,H in ((t,u,D,st),(u,t,C,su)):
                    J=stabilizer(E,i)
                    assert set(((j*r)%i,(j*s)%i) for r,s in H)<=set(J)
                    assert len(H)<=len(J)
                    m=order(E,1,1)
                    assert m*m*len(J)<=2*E.total_degree()**2
                    counts['injections']+=1


def cross():
    for L in (1,3,5,9):
        x,y=9**L,25**L
        A=X-x
        B=Y-y
        samples=(A,B,A+B,A+B+A*B,A**2+B,B**2+A,A+B+A*B**2)
        for P,Q in combinations(samples,2):
            F1,F2=sp.Poly(P,X,Y),sp.Poly(Q,X,Y)
            n,m=F1.degree(Y),F2.degree(Y)
            if not n+m: continue
            R=sp.Poly(sp.resultant(P,Q,Y),X)
            assert R and R.eval(x)==0
            assert x<=norm(R)<=norm(F1)**m*norm(F2)**n
            counts['cross resultants']+=1
    # Weighted extraction with heavy, non-good factors.
    for m in range(1,34):
        for a in range(m+1):
            for b in range(m+1-a):
                W=m-a-b
                d=a+10*b+40*W
                h=30*a+20*b+W
                good=sum(e for e,i,j in ((a,1,30),(b,10,20),(W,40,1))
                         if m*i<=4*d and j*m<=4*h)
                assert 2*good>=m
                counts['weight checks']+=1
                counts['weight discarded']+=good<m


def period():
    A=Counter()
    for p in fk.inert_primes(5,100000):
        D=lcm(*fk.periods(p))
        z=D
        for q in (3,5):
            while z%q==0: z//=q
        if z==1:
            q=1
            while all(pow(u,D,q*p)==1 for u in (9,25)):q*=p
            assert q>1 and p>D
            A[D]=A[D]*q if A[D] else q
            counts['inert exact labels']+=1
    for i in (1,2,4,8):
        lo=3**i
        nn=sum(lo<=D<lo**2 for D in A)
        E=0
        for D,q in A.items():
            if lo<=D<lo**2:
                y=log(q)/(D*log(3))
                z=log(q)/(D*log(25))
                assert z<y and y<i+1
                E+=y*y
        assert E<1
        assert nn<9*i*i
        counts['small boxes']+=1


def scales():
    c=9*(676*3+1)*comb(65*2,2)
    assert c<13000**2
    assert 10**57<3**(16*8)
    assert 48*10**5<3**16
    assert 64<3**16
    assert 5*10**57<3**(16*8)
    assert 50*192**2*8**2<=2*10**8
    assert 2**26>3**16
    assert (3*26*10**7*1001*2)**2*8 < (1000*10**10)**2
    for v,M,m,K in product((1,4,10**5),(1,17,10**45),(1,5,10**87),(3**16,2**150)):
        rho=24*v*M
        k=m*rho
        s=6*v*k
        r=m*M-1
        ell=4*K
        h=m*K*100
        E=h//m+144*v**2*M*ell
        R=(k*(k+1)+(s-r)*(s-r+1)-s*(s+1))//2
        assert 4*R>=k*k
        assert 2*k*R+s*(s+1)//2*(h+2*k+s*ell)<=300*v*v*m*E*R
        assert 3*m+4*k < 6*k-F(m,v)
        counts['inverse endpoints']+=1
    # Exponents represented in log base 3, chosen exactly.
    for b,L,E in product((16,23,37,64,80,173,250),
                         (1,2,10,10**3), (0,1,5,10,1000)):
        K=3**b
        lam=F(1,L)
        eta=F(1,E) if E else F(0)
        R=1000*b*L
        while R<=K:
            w=lam*R/64
            assert w>=1 and w<=K
            assert F(2*R+2,1)/(4*w)+1<50/lam
            assert F(2*K,1)/w+1<=3*K/w
            for u in (R,2*R):
                e0=F(u-10*b,3)
                assert e0>=F(u,4)
                assert e0-11*b>=F(u,5)>=6*w
                assert 6*w+7*w+F(3*w)+4<lam*R
                for r in (F(0),3*w):
                    assert 2*r<=F(u,5)
                    gap=lam*R-3*r-7*w
                    assert gap>=20*b
                    assert max(7*b,eta*u+7*b)<=2*eta*R+7*b
                    counts['pair endpoints']+=1
            N=(3*K/w)**2*(2*eta*R+7*b+1)**2*50/lam
            assert N<=2*10**8*K*K*(eta+F(b,R))**2/lam**3
            counts['packing scales']+=1
            R*=2


if __name__=="__main__":
    cross()
    descent()
    period()
    scales()
    print(counts)

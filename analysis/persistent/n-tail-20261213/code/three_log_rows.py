#!/usr/bin/env python3
"""Here: python3 -I -B -S code/three_log_rows.py"""
from math import gcd, prod, factorial, comb, isqrt
from itertools import product
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log
from hankel_box import det

C=Counter()
p=1000003


def choose(x,a):
    return comb(x,a) if x>=0 else (-1)**a*comb(a-1-x,a)


def select(cols,n):
    B={}
    keep=[]
    for coord,col in cols:
        for i in range(n):
            if col[i]:
                if i not in B:
                    a=pow(col[i],-1,p)
                    B[i]=[(x*a)%p for x in col]
                    keep.append(coord)
                    break
                a=col[i]
                col=[(x-a*y)%p for x,y in zip(col,B[i])]
        if len(B)==n:break
    return keep


def matrix(T,U,k,u,L,z):
    I,J=36,10
    N=T*T*U
    idx=list(product(range(T),range(T),range(U)))
    points=list(product(range(I),range(I),range(J)))
    assert I*I*J>27*N
    # Check a uniform bound on all projected cardinalities.
    # If q>4T use j=0, otherwise the (k,-u) step is transverse.
    assert I*I*4*T>2*T*(4*T+I) and k>4*T and L>8*I*T and I*J>2*T
    for a,b in product(range(-4*T,4*T+1),repeat=2):
        if gcd(a,b)!=1:continue
        assert a*u+b*k!=0
        assert len({a*j-b*i-h*L*(a*u+b*k) for i,j,h in
                    product(range(3),range(3),range(J))})>2*T
        C['linear projections']+=1

    if z is None:
        z=pow(9,k*L,p)*pow(25,-u*L,p)%p
    def cols(approx=False):
        for i,j,h in points:
            X,Y=i+k*L*h,j-u*L*h
            Z=pow(9,i,p)*pow(25,j,p)*pow(z,h,p)%p
            if not approx:
                yield (i,j,h),[pow(X,a,p)*pow(Y,b,p)*pow(Z,v,p)%p for a,b,v in idx]
            else:
                # Rational test coefficients for the real Taylor projection.
                # y = (q-7x)/11, q = 7X+11Y, exp(vq).
                q=(7*X+11*Y)%p
                M=T*U//8
                row=[]
                for a,b,v in idx:
                    row.append(X**a*pow(11,-b,p)*sum(comb(b,g)*(-7*X)**(b-g)*pow(q,g,p)
                               *sum(pow(q*v,h,p)*pow(factorial(h),-1,p) for h in range(M-g))
                               for g in range(min(b+1,M)))%p)
                yield (i,j,h),row

    keep=select(cols(),N)
    assert len(keep)==N,(T,U,k,u,L,z,len(keep))
    C['full rank']+=1
    translated=[(h0,[pow(i+k*L*h+3*7,a,p)*pow(j-u*L*h-3*11,b,p)
                   *pow(9**i*pow(25,j,p)*pow(z,h,p)*13**3,v,p)%p for a,b,v in idx])
                for h0,(i,j,h) in enumerate(keep)]
    assert len(select(translated,N))==N
    C['translations']+=1
    if T*U>=8:
        def short():
            for r,A in enumerate(cols(True)):
                if r>=2*N:break
                yield A
        b=select(short(),N)
        assert 0<len(b)<=2*T*(T*U//8)
        C['truncated ranks']+=1
    if N<=20 and z in (2,5,17):
        A=[]; B=[]
        for i,j,h in keep:
            X,Y=i+k*L*h,j-u*L*h
            Z=9**i*25**j*z**h
            A.append([X**a*Y**b*Z**v for a,b,v in idx])
            B.append([choose(X,a)*choose(Y,b)*Z**v for a,b,v in idx])
            C['negative Y']+=Y<0
        u0=det(A)
        assert u0 and u0==det(B)*prod(factorial(a)*factorial(b) for a,b,v in idx)
        C['integer bases']+=1


def checks():
    for n,r,VH,i0 in product((1,2,999,10**30),(1,3,10**10),(1,30,10**300),(1,100,100000)):
        H=F(VH*7+1,7)
        k=10**8*n*r
        L=10**60*k*n**4*int(H+1)*10**i0
        if i0>=10000:
            # Upper dyadic logarithm, so no long series summation is needed.
            B=2*L.bit_length()
        else:
            B=max(60, (2*L*k).bit_length())
        U=10**8*n*B
        J=10**18*n*n*U
        I=-(-10**18*n*H*U//1)
        T=10**7*n*I
        N=T*T*U
        M=T*U
        V=10*k*L*J
        Q=100*(I+J*H)
        assert I**2*J==10**4*N and T>U
        assert M<=2*10**41*n**4*H*B*B
        assert 10**6*k*M<L and 8*10**7*n*I<L
        assert 5*Q<V and 50000*Q<=T
        assert F(10*J,1)*H<=T
        assert F(2*n*(1+isqrt(M)),M)+F(2*n*T*B,M)+F(18*n*I*U,M)+3*J*U*H/M<F(1,1000)
        assert F(2*(1+isqrt(M)),M)<F(1,1000)
        assert 16*(4*B+3*(isqrt(M)+1))+1010 < M//4
        assert 18*I*U+6*J*U*H+isqrt(M)+1<M//1000
        C['bounds']+=1
    assert F(1,8)*log(2)>F(85,1000)
    assert 2*10**41*200**2*10**6<=10**53
    assert 4*10**16*200**2*10**8<10**53
    for m in (F(1),F(2),F(4),F(5),F(16),F(34350,2191)):
        assert (4*m/(m+3)<3*m/(m+1))==(m<5)
    for T,U in product(range(1,10),range(1,10)):
        # finite coefficients for the weighted Hilbert count, excluding roots
        # of unity in the specialization by taking the full formal product
        n=3*T*U
        B=[1]+[0]*(10*n)
        for r in (1,U,U,T):
            for j in range(r,len(B)):
                B[j]+=B[j-r]
        for _ in range(3):B=[b-c for b,c in zip(B,[0]*n+B)]
        assert B[-1]==27*T*T*U
        C['weights']+=1


def layers():
    # Test simultaneous collisions with I=3L down to I=L.
    for I,L,J,k,u in [(36,12,10,23,16),(36,24,10,63,43),(40,40,5,43,29)]:
        for a,b in product(range(-7,8),repeat=2):
            if gcd(a,b)!=1:continue
            q=max(abs(a),abs(b))
            step=a*u+b*k
            assert step and q<k and I<=3*L
            freq=Counter(a*j-b*i-l*L*step for i,j,l in product(range(I),range(I),range(J)))
            assert max(freq.values())<=(1+F(2*q*I,L))*(1+F(I,q))<=14*I
            assert 14*len(freq)>=I*J
            C['layer directions']+=1
            C['overlap']+=max(freq.values())>1+(I-1)//q
    assert C['overlap']
    for n,H,B,r,m in product((1,100,10**30),(F(17,7),10**300),(60,1200,10**10),(1,10**6),(1,3)):
        k=m*10**8*n
        e=n*k*r
        L=r*10**20*e*H*(F(B,200))
        U=10**8*n*B
        I=-(-10**18*n*H*U//1)
        J=10**18*n*n*U
        T=10**7*n*I
        V=10*L*k*J
        Q=100*(I+J*H)
        assert k*k>=10**8*e//r and I<=3*L and 3*I<k*L
        assert V>5*Q and T<V and 3*I+3*k*L*J<V/2
        assert 10**6*10**46<10**54
        C['tight L']+=1


if __name__=="__main__":
    layers()
    checks()
    for T,U in ((1,2),(2,2),(2,3),(2,4),(3,2),(3,3),(4,4),(5,4)):
        for k,u in ((23,16),(63,43)):
            for z in (2,5,17,None):
                matrix(T,U,k,u,10**5,z)
    print(C)

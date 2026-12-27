#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rows.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,fk,divisors

def split_factor(h,k,b):
    assert h*k%b==0
    u=gcd(b,h)
    w=b//u
    assert h%u==0 and k%w==0
    return u,w

def witness(M,A,B,q,n,d,X,U,stat):
    # Here U is rational. Test by squaring, also when e is not square.
    v=gcd(n,d)
    e=d//v
    C=gcd(A,B)
    assert q*q>=A*U**24 and A>1 and C<U
    assert B*B*U**2>A*X and B*B<A*X*U**2
    assert M< X<=2*M and M*C==n*A*B and n*n*A**3<=X*U**4
    assert A*B%(e*C*C)==0
    if e*U**10>=A:
        assert A*A*U**14<=q*q*e
        stat['progression']+=1;return
    if A*B%q==0:
        b=q
        z=1
        stat['known']+=1
    else:
        assert n%(v*q)==0
        b=e
        for r,t in fac(A*B//(e*C*C)).items():
            assert r<=q
            for j in range(t):
                if b*b*e*q*q>=A*A*U**6:break
                b*=r
        assert b%e==0
        z=b//e
        assert z==1 or b*b*e<A*A*U**6
        stat['extended' if z>1 else 'from d']+=1
    u,w=split_factor(A,B,b)
    m=lcm(q*d,u,w)
    assert M%m==0 and q*d<=m<=M
    assert A*A*U**6<=e*q*q*b*b
    assert d*d*A*A*z*z*U**6<=e*X

def examples():
    if len(sys.argv)==1:
        for p in fk.inert_primes(7,250000):
            h,g=fk.periods(p)
            yield p,Cell(h,g).ell,h,g
        return
    from struct import iter_unpack
    with open(sys.argv[1],'rb') as f:
        while chunk:=f.read(1<<22):
            for p,q,h,g in iter_unpack('<4I',chunk):
                M=(p-1)//2
                if max(h,g)==M:continue
                B=M//min(h,g)
                if B*B*9<M*8:continue
                yield p,q,h,g

def actual():
    stat=Counter();pairs=0
    for p,q,h,g in examples():
        M=(p-1)//2
        X=1<<(p.bit_length()-1)
        A=M//max(h,g);B=M//min(h,g)
        U=F(21,20)
        if A<=1 or q*q<A*U**24 or gcd(A,B)>=U:continue
        if not B*B*U**2>A*X or not B*B<A*X*U**2:continue
        assert (h,g)==fk.periods(p) and Cell(h,g).ell==q
        if pairs<3:print('first',p,h,g,q,A,B)
        n=gcd(h,g);pairs+=1
        for d in divisors(Cell(h,g).r):witness(M,A,B,q,n,d,X,U,stat)
    print('actual',pairs,stat)
    return stat

def artificial():
    stat=Counter();N=0
    # Build M=nAB, X near B^2/A, with q either in AB or in n.
    # C=1 here, regardless of primality of 2M+1.
    U=F(51,50)
    primes=[p for p in fk.primes_upto(197) if p>=11]
    for A in (3,5,7,9,15,27,35,63,81,105,121,143):
        for f in (1,3,5,9,13,17,19,23):
            for a in (47,71,113,151,193):
                for w in primes:
                    B=f*w*a*43
                    if gcd(A,B)>1:continue
                    X=(B*B+A-1)//A
                    n=(X*3//4)//(A*B)|1
                    if n<1:continue
                    M=n*A*B
                    if not M<X<=2*M:continue
                    H=B*n;g=A*n
                    y=Cell(H,g)
                    q=y.ell
                    assert q*q>=A*U**24
                    for d in (1,y.r,gcd(y.r,n),gcd(y.r,f*n),gcd(y.r,A),gcd(y.r,f)):
                        witness(M,A,B,q,n,d,X,U,stat)
                    N+=1
    assert len(stat)==4
    print('artificial',N,stat)

def sums():
    # qd/totient and the harmonic sum over admissible pairs.
    from math import prod
    for X in (61,137,221):
        t=max(len(divisors(m)) for m in range(1,X+1))
        P=sum(F(1,d) for d in range(1,X+1))
        for b in range(1,X+1,2):
            z=F(0)
            for m in range(b,X+1,b):
                phi=prod((q-1)*q**(e-1) for q,e in fac(m).items())
                z+=F(b,phi)*sum(lcm(b,i,j)==m for i in divisors(m) for j in divisors(m))
            assert z<=t**3*P
            assert sum(F(len(divisors(e*j)),j) for e in divisors(b)
                for j in range(1,X//e+1))<=t*t*P*P
    assert -2+4*F(1,12)+F(1,12)<=-F(3,2)
    assert -F(3,2)+3*F(1,12)<-1
    print('sum tests passed')

if __name__=='__main__':
    assert __debug__
    actual();artificial();sums()

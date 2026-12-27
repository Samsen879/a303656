#!/usr/bin/env python3
"""Here: python3 -I -B -S code/weighted.py"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,prod,lcm,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,divisors,fk,fee
from psd4 import E


def divisor(a,b,q):
    c=gcd(a,b);r=c
    assert a<=b and max(fac(b//c),default=1)<=q
    for t,v in sorted(fac(b//c).items()):
        for _ in range(v):
            if r>=a:break
            r*=t
        if r>=a:break
    assert b%r==0 and a<=r<=a*q and a*a*r<=a**3*q
    return r


def schur():
    n=cases=0;moment=0
    for j in range(8,17):
        X=2**j
        rows=defaultdict(list);z=F()
        for p in fk.inert_primes(X+1,2*X):
            x=Cell(*fk.periods(p));q=x.ell
            M=(p-1)//2;A,B=sorted((M//x.h,M//x.g))
            n+=1
            # Real lower endpoint X=p-1/2, including the loss from p-1.
            assert F(1,x.H)<F(7*A,3)/F(2*p-1,2)
            b=divisor(A,B,q)
            assert B%b==0 and M%lcm(A,b)==0 and F(1,q)<=F(A,b)
            if b!=A:cases+=1
            z+=F(A*A*len(divisors(M))**3,q)
            rows[q].append((x,M))
        price=F()
        for q,w in rows.items():
            for x,M in w:
                h=0;m=M//q
                for y,N in w:
                    p=E(x,y)
                    assert p>=fee(x,y)
                    h+=len(divisors(N//q))*gcd(m,N//q)
                    price+=p;moment+=1
                assert h*q<=(1+j)*X*len(divisors(m))**2
        assert price<=8*(1+j)*z/X
    assert F(7,3)**2*F(4,3)<8
    print('orders/strict divisors/E pairs',n,cases,moment)


def extract(n,X,k):
    S=[]
    for l,e in fac(n).items():S.extend([l]*e)
    S.sort(reverse=True)
    large=0;blocks=[]
    for t in S:
        if t**k>X:large+=1;continue
        if not blocks or (blocks[-1]*t)**k>X:blocks.append(1)
        blocks[-1]*=t
    assert large<=k and len(blocks)<=2*k+1
    assert all((a*b)**k>X for a,b in zip(blocks,blocks[1:]))
    s=max((len(divisors(b)) for b in blocks),default=1)
    assert len(divisors(n))**3<=2**(3*k)*s**(6*k+3)


def short():
    ct=0
    for k in (1,2,3,4,5,7,12,30,100):
        for n in list(range(1,3000))+[3**30*5**14*7**7,3**140,3*5*7*11*13*17*19*23]:
            extract(n,n,k);ct+=1
    for k in (1,2,3,4,6,8,16,103,606):
        for v in range(1,16):
            assert (v+1)**k<=comb(v+2**k-1,v)
    print('packing tests',ct)


def endpoint():
    for k in (100,120,500,1000,10000):
        R=6*k+6;L=1<<(R+20)
        assert 2**(R+1)+500<L//4
        assert 4*F(1,8)-4*F(1,k)+3*F(1,k)==F(1,2)-F(1,k)
        assert 2*L*20*(R+20)*k<L**16
        assert 2000*k*(R+20)<L**3
        assert 100*k*L*(L+500)*20*(R+20)<L**14
        assert k+1<L//10
        assert 4*2**(R+1)+10**6<L
    print('logarithmic cutoffs checked')


def common():
    # For small q, remove precisely the part already in [a,b].
    n=0
    for k in range(1,3000,2):
        for a in divisors(k):
            for b in divisors(k):
                if a>b:continue
                d=k//gcd(a,b)
                if d==1:continue
                q=max(fac(d));t=divisor(a,b,q)
                u=lcm(a,t);r=d//gcd(d,u)
                assert k%(u*r)==0 and r*u>=d
                assert F(a*a,a*t*phi0(u))<=F(len(divisors(a))*len(divisors(t))*gcd(a,t),a*t)
                n+=1
    print('low part inequalities',n)


def phi0(n):
    return prod((p-1)*p**(e-1) for p,e in fac(n).items())


def balanced():
    ct=steps=before=0
    for M in range(1,3000,2):
        for a in divisors(M):
            for t in divisors(M):
                if a>t:continue
                c=gcd(a,t);D=M//c
                if D==1:continue
                q=max(fac(D))
                for w in (1,2,3,5,7,10,12,15,20,24):
                    if w*w>q:continue
                    b=c
                    if b*b*q>=a*a*w:before+=1
                    for p,e in sorted(fac(t//c).items()):
                        for _ in range(e):
                            if b*b*q>=a*a*w:break
                            b*=p;steps+=1
                    assert t%b==0 and a*a*w<=b*b*q<=a*a*w*q*q
                    u=lcm(a,b)
                    assert (a*a)**2*w<=(b*b*q*a*a)
                    left=F(a*a,a*b*phi0(u))**2
                    right=F(len(divisors(a))*len(divisors(b))*gcd(a,b),a*b)**2
                    assert left*w<=right*q
                    ct+=1
    print('balanced windows, from C, steps',ct,before,steps)


if __name__=='__main__':
    schur();short();endpoint();common();balanced()
    j=10**4
    assert 2*(1+j**20)*F(1,j**30)+F(1,j**60)<F(1,10**18)
    u=F("0.038818519988250876");s=F("0.008420117507");p=F("0.027436163224336")
    assert u>s and (u-s)**2>4*p*s
    assert F("0.005181480011749123")+u==F(11,250)-F(1,10**18)
    print('W13 checks PASS')

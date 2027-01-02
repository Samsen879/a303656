#!/usr/bin/env python3
"""Here: python3 -I -B -S code/split.py"""
import sys
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'n-tail-20261213'/'code'))
from splitting import det, tr, phi, divisors, fac, fk

S = 10**16

def root(x):
    f = F(x)
    a = isqrt(f.numerator*S*S//f.denominator)
    return F(a,S),F(a+1,S)

def loglo(a):
    t = F(a-1,a+1)
    assert 0 <= t < 1
    return 2*sum(t**(2*j+1)/(2*j+1) for j in range(16))

def constants():
    for a,beta,w,D,M,B in ((F(4,3),F(4),F(6,5),F(171,10),F(29,40),F(9,2)),
                            (F(9,8),F(13,2),F(49,50),F(413,10),F(59,100),F(32,5))):
        s = beta + F(1,2)
        assert s/6-1+1/s+1/(s-1)<F(2,3)<loglo(2)
        r,t= root(2*a)[1], root(1/a)
        z=loglo(a)
        assert 4*(r-1)*(1-t[0])/z <= w
        assert (r+1)*(1+t[1])/z <= D
        assert (2*a-1)*(1-1/a)/(2*z) <= M
        assert (D+(beta**2-F(1,4))*w)/(2*beta) <= B
        assert ((2*a)**2+1)*(1+a**-2)/z < 100
        print('weight',a,'OK',M,B)

def lattice():
    ct=signs=0
    for m in range(1,32,2):
        k = m//prod(fac(m))
        # Product (1+2*zeta_m^(k*i)) over i coprime to m via mebius inversion
        # from product over all m-th roots of unity.
        z=F(1)
        for t in divisors(m):
            if any(e>1 for e in fac(m//t).values()):continue
            b=gcd(t,k)
            z *= F(1+2**(t//b))**(b*(-1)**len(fac(m//t)))
        assert z.denominator==1 and z%4==3
        assert (1+2*tr(m,k))%4==3
        for n in (m,4*m):
            f=phi(n)
            B=abs(det([[tr(n,i+j) for i in range(f)] for j in range(f)]))
            assert B<=f**f
            for u,v in product(divisors(m),repeat=2):
                d=u*v*f
                if n==m:
                    assert z**(u*v)%4==3
                    signs+=1
                if d>96:continue
                basis=list(product(range(f),range(u),range(v)))
                def at(l,r):
                    i,j,k=(s+t for s,t in zip(l,r))
                    if j%u or k%v:return 0
                    return tr(n,i)*u*v*3**(j//u)*5**(k//v)
                disc=abs(det([[at(l,r) for l in basis] for r in basis]))
                num=3**((u-1)*v*f)*5**((v-1)*u*f)
                assert disc==B**(u*v)*u**d*v**d*num
                assert disc<=d**d*num
                assert disc%2==(n==m)
                ct+=1
    print('K,L trace matrices',ct,'K norm signs',signs)

def local():
    n=first=0
    for p in fk.primes_upto(257):
        for f in range(1,13):
            t=p**f
            # Euler coefficient measured in units of log(N P) after
            # pulling out the common factor 1/d.
            for k in range(1,16):
                above=1 if p==2 else 2 if t%4==1 or not k%2 else 0
                assert 2-above==1-(0 if p==2 else 1 if t%4==1 else -1)**k
                n+=1
            if f==1:
                assert sum((x*x+1)%p==0 for x in range(p))==(1 if p==2 else 2 if p%4==1 else 0)
                first+=1
    print('local coefficients',n,'root counts',first)

def real():
    # Rigorous test of (3), use log p <= log(2X) <= (1+floor(log2(2X)))*.7
    # and log(4dc) >= loglo(4d), sqrt X >= root(X)[0].
    primes=[(p, (p-1)//2, *fk.periods(p)) for p in fk.inert_primes(7,2**17)]
    groups=theta=rootct=0
    cases=(1,3,5,7,9,11,13,15,21,25,27,33,35,45,63,105)
    for m in cases:
        for u,v in product(divisors(m),repeat=2):
            d=phi(m)*u*v
            rows=[]
            for p,t,h,g in primes:
                if t%m:continue
                ok=t//h%u==t//g%v==0
                assert ok==(pow(3,(p-1)//u,p)==pow(5,(p-1)//v,p)==1)
                if p<=257:
                    roots=[sum(pow(x,a,p)==b for x in range(1,p)) for a,b in ((u,3),(v,5))]
                    assert roots[0]*roots[1]==u*v*int(ok)
                    rootct+=1
                if ok:rows.append(p)
                groups+=1
            for X in [2,3,F(7,2),7,F(11,2)]+[2**j for j in range(2,17)]:
                cnt=sum(X<p<=2*X for p in rows)
                greater=cnt*F(7,10)*int(2*X).bit_length()
                z=root(X)[0]*loglo(4*d)
                assert greater<=F(1,2*d)+min(F(29,40*d)*X+F(9,2)*z,F(59,100*d)*X+F(32,5)*z)
                theta+=1
    print('index comparisons',groups,'root counts',rootct,'theta tests',theta)

if __name__=='__main__':
    constants();lattice();local();real()

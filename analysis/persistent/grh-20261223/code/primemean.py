"""Replay here: python3 -I -B -S code/primemean.py"""
from fractions import Fraction as F
from math import prod,factorial,isqrt,gcd
from itertools import product
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds,expbounds
from anglealgebra import pieces,I


def constants():
    lo,hi=logbounds(2)
    assert 27*lo>16 and 30*hi<21
    for a in [2**30,2**31,10**12,10**18]:
        A=F(a)
        assert 4*logbounds(a)[1]<A/100
        assert A**6>=5**16*factorial(16)
        assert A**10>100*A**3
        assert F(2,1)>=1+(1+1/A)**2/2
        assert 4*(F(40,A**10)+F(a+2,A**10))+4*(a+14)*(F(1,A**8)+F(1,A**10))+F(72,A**10)<1/A**2
        # q sum after the mesh and the square-root triangle inequality
        assert 100*A>2*A+40*(A+2)+4
        assert 3*(A+1)*(A+2)**2<=A**28
        # lower bound at a fixed q: use x>=a^10, e^(a/2)>=a^10
        assert 2*F(28*a*a,a**10)+F(a,a**10)<1
        assert 2*F(40*a*a,a**10)+F(a,a**10)<F(1,3)
        assert F(18*a**3,a**10)<F(1,2)
        assert logbounds(a)[1]**2<A and 17**2<A and 4*A< A**10
        assert 2*logbounds(a)[1]+17<=4*isqrt(a)
        # e^( -X^3/8 ) <= 1/X^10, X>=a.
        assert 8*10*A<A**3
        assert (1024*logbounds(a)[1])<A**2
    count=0
    for k in range(1001):
        alpha=F(k,1000)
        for h in (1,2):
            r=F(1) if h==1 else (1+alpha)/2
            m=4//h
            P=r*h*h/2
            assert m*m/r==8/P and F(1,2)<=P<=2
            assert h*h*r*P*2==4*P*P
            assert 2*P/h==(1 if h==1 else 1+alpha)
            assert m*m/(2*r)<=8
            if h==2:
                for y in (F('0.49'), F('0.67'), F(1)):
                    v=(1+alpha*y)/r
                    assert 2*y<=v<=2 and F(1,v)<=F(4,5)
            count+=1
    print('constants PASS, four scales, two normalizations',count)


def local():
    ct=0
    # Directly expand the common divisor sum, and the tilted Euler factors.
    for p in fk.primes_upto(251)[1:]:
        v=I(p)
        for b in [F(1,p),F(17,16*p)]:
            a=p*b*b
            assert b<=a<F(1,2)
            p0=1+v*((1+2*b/(1-b))/(1-a)-1)
            p1=(1+v*b/(1-b))**2
            assert p1-1<=4*b+36*a*a
            assert p0-1<=2*a+4*b+36*a*a
            for n in range(1,5):
                H=K=F(0)
                for i,j in product(range(n+1),repeat=2):
                    m=min(i,j)
                    t=b**(i+j)*I(p**i)*I(p**j)
                    g=sum(pieces(p**k)[0] for k in range(m+1))
                    assert g==p**m/I(p**m)
                    H+=t*g;K+=t;ct+=1
                assert K<=H<=p0 and K<=p1
    print('local factor checks',ct)


def tables():
    ct=groups=0
    for q in [7,11,17,31,37,53,67,89,127,151,257]:
        small=fk.primes_upto(q-1)[1:]
        lows=sorted(set(small[:3]+small[-2:]))
        G=defaultdict(F);rows=[]
        for ex in product(range(2),repeat=len(lows)):
            r=prod(p**i for p,i in zip(lows,ex))
            for a in (1,2):
                D=r*q**a
                z=I(r)/D
                c=F(D%17+1)
                for d in divisors(r):
                    G[d]+=z*c
                rows.append((r,z*c))
        def cost(d):
            if d==1:return 0,F(1)
            p=max(fac(d))
            if p**100<=q**49:return 0,F(1)
            return 1,F(1,p+1)
        J=defaultdict(F)
        for d,y in G.items():
            i,w=cost(d)
            J[i]+=pieces(d)[0]*w*y*y
        L=defaultdict(F)
        for (r,z),(t,m) in product(rows,repeat=2):
            n=gcd(r,t)
            g=n/I(n)
            d0=prod(p**k for p,k in fac(n).items() if p**100<=q**49)
            assert d0/I(d0)==sum(pieces(d)[0] for d in divisors(n) if cost(d)[0]==0)
            L[0]+=z*m*d0/I(d0)
            L[1]+=z*m*sum(pieces(d)[0]*cost(d)[1] for d in divisors(n) if cost(d)[0])
            assert d0/I(d0)<=g
            ct+=1
        assert L==J
        groups+=1
    print('two kernels checked at',groups,'tops, ordered pairs',ct)


def tilt():
    count=0
    for q in (43,53,67,89,113):
        primes=[p for p in fk.primes_upto(q-1) if p>31 and p*p>q][:8]
        # A rational tilt u_p in [1,p^(1/8)] and an integer mass.
        u={p:F(p+1,p) for p in primes}
        prob={p:2*u[p]/(p+2*u[p]) for p in primes}
        assert all(u[p]**8<=p for p in primes)
        Z=prod(1+2*u[p]/p for p in primes)
        check=mean=var=mm=F(0)
        direct=[F(0)]*2;weighted=direct[:];diag=F(0)
        for ex in product(range(2),repeat=len(primes)):
            r=prod(p**i for p,i in zip(primes,ex))
            z=prod((prob[p] if i else 1-prob[p]) for p,i in zip(primes,ex))
            w=prod(u[p]**i for p,i in zip(primes,ex))
            assert z==F(2**sum(ex),r)*w/Z
            T=sum(i*p for p,i in zip(primes,ex))
            mean+=z*T;mm+=z*T*T;check+=z
            if r>1:
                f=(r*q)%11+1
                for h in (1,2):
                    direct[h-1]+=I(r)*f**h/r
                    weighted[h-1]+=Z*z*f**h/w
                diag+=(I(r)*f/(r*q))**2*sum(pieces(d)[0]/(max(fac(d))+1) for d in divisors(r) if d>1)
            count+=1
        var=mm-mean**2
        assert mean==sum(p*prob[p] for p in primes)
        assert var==sum(p*p*prob[p]*(1-prob[p]) for p in primes)
        assert check==1 and direct==weighted and diag>=direct[1]/(16*q**3)
    print('tilted masses and moments',count,'PASS')


if __name__=='__main__':
    constants();local();tables();tilt()

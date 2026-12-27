#!/usr/bin/env python3
"""Here: python3 -I -B -S code/dense_path.py"""
from math import gcd,prod,comb
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import log,exp,lift

def prefix(n,y):
    a=1
    for q,e in sorted(fac(n).items()):
        if q>y*a:break
        a*=q**e
    return a

def dense(st):
    # A finite Euler product split by the maximal prefix, using rational weights.
    P=fk.primes_upto(43)
    for y in (2,3,5,7):
        for n in range(1,2401):
            a=prefix(n,y)
            D=divisors(n)
            assert (a==n)==all(j<=i*y for i,j in zip(D,D[1:]))
            ok=[m for m in D if prefix(m,y)==m and all(q>y*m for q in fac(n//m))]
            assert ok==[a]
            if a==n:
                for d in D:
                    assert prefix(n//d,y*d)==n//d
                    st['removed']+=1
            st['prefix']+=1
        for s in (1,2):
            # Use an actual bounded exponent Euler model for a finite identity.
            A=P[:5];E=(0,1,2)
            v={q:F(q+1,q) for q in A}
            local={q:[F(1),v[q]/q**s,v[q]/q**(2*s)] for q in A}
            den={q:sum(local[q]) for q in A}
            from itertools import product
            values=Counter()
            for es in product(E,repeat=len(A)):
                n=prod(q**e for q,e in zip(A,es))
                prob=prod(local[q][e]/den[q] for q,e in zip(A,es))
                values[prefix(n,y)]+=prob
            assert sum(values.values())==1
            for a,w in values.items():
                assert w==F(prod(v[q] for q in fac(a)))/a**s/prod(den[q] for q in A if q<=y*a)
                st['weighted identities']+=1
def sieve(st):
    for x in (128,512,2048):
        for a in (1,3,22,33,105,245,1155):
            for z in (5,11,19):
                P=fk.primes_upto(z)
                c={q:1+(2*a%q!=0) for q in P}
                for j in (2,4,6):
                    E=[e for e in divisors(prod(P)) if len(fac(e))<=j]
                    main=sum(F((-1)**len(fac(d))*prod(c[q] for q in fac(d)),d) for d in E)
                    A=prod(1-F(c[q],q) for q in P)
                    assert A<=main and A<=prod((1-F(1,q))**2 for q in P)*prod(F(q,q-1) for q in fac(2*a))
                    t=[sum(n*(2*a*n+1)%p==0 for p in P) for n in range(x,2*x)]
                    ub=sum(sum((-1)**k*comb(m,k) for k in range(j+1)) for m in t)
                    assert t.count(0)<=ub and abs(x*main-ub)<=2**j*len(E)<=2**j*z**j
                    st['two sieves']+=1
                    st['strict']+=t.count(0)<ub

def constants():
    b=10**8-2
    assert log(b)*7>128
    assert log(2)*8<6 and 8*log(4)>10
    assert log(2)*2>1 and log(5)>F('1.55')
    assert 1-1/exp(F(1,4))>F('.2')
    assert 1+F(4,10000)*31<30*(1-1/exp(F('.039')))
    assert exp(F('1.55')+F(1,10000))<6
    assert 540*F('1.6')<1200
    assert 1200*(5*4+6)<33000
    assert 40*log(6)>40 and 3*(2*b+6)<F(40*b,6)
    assert 40*b*log(2)+log(2)<b*b/20
    assert (8*b+2)*800**2<9*10**6*b
    assert 12*2*10**7<4*10**8
    assert 24*10**7<4*10**8
    assert log(2)*2>1 and log(2)*F(3,2)>1
    assert 3*10**13*3<10**14
    assert (log(3)+log(2)*2)*F(1,2)<F(3,2)
    assert 3*log(2)>2 and F(4,3)<2
    assert 2*4*10**8*33000<3*10**13
    assert 10**14*2**300 < 14*(b-1)**14
    assert log(F(5,4))>F(5,4)*F('.167')+F('.001')
    assert F('1.375')**2<2 and (F('1.375')**2*F(3,4))**10<64**2
    assert 4*10**9*log(2)+100000<29*b
    assert 20+8*log(10)<39
    assert b*b/2>110*b
    assert log(10**8)+2*log(b+2)+8*b*log(2048*(b+2))+4*b*log(8*b)<25*b*log(b)
    assert 100*log(b)<b/2
    assert log(128)>4
if __name__=='__main__':
    assert __debug__
    constants()
    st=Counter()
    dense(st);sieve(st)
    print(st)

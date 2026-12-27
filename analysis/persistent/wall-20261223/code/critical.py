#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/critical.py"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import sys

src=Path(__file__).resolve().parent
sys.path.insert(0,str(src))
from targets import fk,iroot
from majority import log_bounds


def log_interval(x):
    y=x.bit_length()-1
    return tuple(a*y+b for a,b in zip(log_bounds(F(2)),log_bounds(F(x,2**y))))


def constants():
    assert F(86,1000)/6>F(1,70)
    assert 2**32*(133+F(41,20)*13)**3 < (2**18)**3
    assert 2**18+32<2**19
    assert 9*2**16 < 2**20
    assert 1+70/F(69,100)<128
    for j in range(4,1001):
        b=F(j,3*(j-1))
        assert F(1,3)<b<=F(4,9)<F(453,1000)
        assert j*F(1,3)==b*(j-1)
        assert 1-b+b/j==F(2,3)
    # Check the optimisation algebra at all cubes and sixth powers below 500.
    for m in range(1,500):
        M=m**6
        for a,S,c in [(F(3,2),1,44),(F(2),F(4,3),4),(F(2),F(1),4)]:
            y=m**int(6/a)
            assert int(6/a)*a==6
            div=m**int(6*S/a)
            assert int(6*S/a)==6*S/a
            assert M%div==0
            K=c*a/(a-S)
            assert (K+1)*M/div in (133*m**2,13*m**2,9*m**3)
    print("critical constants PASS")


B=10**24


def interval(xs, power, V):
    low=sum(n*B//d for n,d in xs)
    high=sum((n*B+d-1)//d for n,d in xs)
    assert high-low<=len(xs)
    bottom=low*V[0]/(power+1)
    top=high*V[1]/power
    return bottom,top


def digits(L):
    assert int(L[0]*10**6)==int(L[1]*10**6)
    return int(L[0]*10**6)


def sample():
    rows={}
    for line in (src/"receipts"/"orbits.txt").read_text().splitlines():
        p,h,g,e3,e5,s1,z1,s2,z2=map(int,line.split())
        assert (h,g)==fk.periods(p) and (p-1)%lcm(h,g)==0
        assert (pow(3,h,p),pow(5,g,p))==(e3%p,e5%p)
        m=s1 if e3==e5==1 else max(s1,s2,gcd(h,g))
        rows[p]=(m,h*g,max(h,g))
    for X in (1000,10000,100000,1000000):
        V=log_interval(X)
        Y=iroot(X*B**3,3)
        Z=iroot(X*B**2,2)
        smooth={p:max(l**a for l,a in fk.factorize(p-1).items())
                    for p in fk.inert_primes(X+1,2*X)}
        for j in (4,7,0):
            b=F(j,3*(j-1)) if j else F(1,3)
            top=iroot(X**b.numerator,b.denominator)
            panel=[rows[p] for p,f in smooth.items() if f<=top]
            q=interval([(m,K) for m,K,H in panel],Y,V)
            r=interval([(1,H) for m,K,H in panel],Z,V)
            if j:
                val=tuple(q[i]**j/23**(j-1)/V[1-i] for i in range(2))
                assert val[1]<1
            print(X,j,len(panel),digits(q),digits(r),flush=True)


if __name__=="__main__":
    constants()
    sample()

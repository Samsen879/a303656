#!/usr/bin/env python3
"""In results directory: python3 -I -B -S code/bands.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,divisors,fk
from weighted import phi0


def checks():
    for k in (100,101,120,400,500,1000,10000):
        t=F(1,3*k);e=3*t
        a=F(1,5)-e
        one=F(1,2)-2*a-t
        assert 2*one>a+t and one>2*t
        assert 1-2*a-2*t>F(1,2)+a/2+t
        assert 3*(a+t)+2*t<F(1,2)+a/2-t
        assert 2**(12*k)>72*k and 96*k+416==16*(6*k+26)
        assert 2*F(1,5)+F(1,2)<1-2*t
    n=0
    for u in range(1,501,2):
        for v in range(1,501,2):
            l=lcm(u,v);c=gcd(u,v)
            assert F(1,phi0(l))<=F(c*len(divisors(u))*len(divisors(v)),u*v)
            n+=1
    print('coindex divisor checks',n)


def subsets():
    # Exact logarithmic coordinates. 1 = 1/600 here, t=2.
    # Each part is the exponent of a large factor of B/C.
    count=Counter()
    for a in range(69,115):
        half=300;gap=2
        lo=half-2*a-gap
        assert lo>2*gap
        def rec(seq,s):
            if 2*s>600+a+2*gap:return
            if 2*(s+2*gap)>=600+a-2*gap:
                opts={0}
                for x in seq:opts|={y+x for y in opts}
                hits=[z for z in opts if a+gap<=z<=half-a-gap]
                assert hits,(seq,a)
                count[len(seq)]+=1
            for x in range(seq[-1] if seq else lo+1,
                           min(a+gap,(600+a+2*gap)//2-s)+1):
                if not seq or seq[-1]+x>=half-a-gap or len(seq)<4:
                    # Keep every pair through length four, then only
                    # prefixes with the last pair at or above the band.
                    rec(seq+[x],s+x)
        rec([],0)
    print('large-factor strips',sorted(count.items()))


def actual():
    n=0;counts=Counter()
    for j in range(8,20):
        X=1<<j
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p)
            M=(p-1)//2
            a,b=sorted((M//h,M//g));c=gcd(a,b)
            D=lcm(h,g);q=max(fac(D))
            assert gcd(a//c,b//c)==1 and M==D*c and D% (b//c)==0
            if a**200<=X**23 or a**100>X**19:continue
            n+=1
            if q**300>=a**300*X:counts['top']+=1
            elif c**300>=X:counts['common']+=1
            elif b**300*X<=(a*X)**150:counts['intersection']+=1
            elif b**300>=(a*X)**150*X:counts['short']+=1
            else:
                assert any((u*v)**300>=a**300*X and (a*u*v)**300<=X**149
                           for u in divisors(a) for v in divisors(b))
                counts['band']+=1
    print('true labels',n,sorted(counts.items()))


def projections():
    # z=0 is a separate intersection of cosets. All four parity pairs.
    checks=0
    for p in fk.inert_primes(7,401):
        h,g=fk.periods(p);D=lcm(h,g)
        for s in (1,3):
            for t in (1,5):
                U={s*pow(9,i,p)%p for i in range(h)}
                W={-t*pow(25,i,p)%p for i in range(g)}
                assert F(len(U&W),h*g) in (0,F(1,D))
                checks+=1
    print('zero target checks',checks)


if __name__=='__main__':
    checks();subsets();actual();projections()


def edge():
    t=[16381,16369,16363,16361,16349];a=t[0];b=prod(t[1:4])
    X=2**70;M=prod(t)
    assert all(fac(p)=={p:1} for p in t)
    assert X//2<M<X and a**5<X and a**100>X**19
    assert b**300*X>(a*X)**150 and b**300<(a*X)**150*X
    assert not any((u*v)**300>=a**300*X and (a*u*v)**300<=X**149
                   for u in divisors(a) for v in divisors(b))
    print('edge fails as expected',M,a,b)


if __name__=='__main__':edge()


def actual_weights():
    n=cross=0
    for j in range(9,18):
        X=1<<j
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p);H=max(h,g);d=min(h,g);M=(p-1)//2
            a,b=M//H,M//d
            assert F(H**3,(h*g)**2)==F(b*b,a*M)
            assert F(gcd(h,g),h*g)==F(gcd(a,b),M)
            if (a*X)**150*X<=b**300:
                assert a**150*d**300*X<=X**150
            if a**200>X**23 and a**100<=X**24:
                n+=1
                for u in divisors(a):
                    for v in divisors(b):
                        if (u*v)**300>=a**300*X and (a*u*v)**300<=X**149:
                            assert M%lcm(u,v)==0
                            cross+=1
    for k in [100,101,123,500,1000,10000]:
        t=F(1,3*k);e=3*t
        assert (F(1,2)+2*(F(1,4)-e))==1-6*t
        assert F(1,8)-e>2*t
        assert (96*k+417)**2<2**(12*k)
        assert 24**3>2*F(41,20)**3 and 3**3>2*F(41,20)**3
    assert 4*3*10**7+28*10**7<10**12
    print('absolute weight checks, band hits',n,cross)


if __name__=='__main__':actual_weights()

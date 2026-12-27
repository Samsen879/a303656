#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/halves.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm, prod, isqrt, factorial
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from switch import fk, mu, phi


def numerical():
    def s(n):
        return sum(F((-1)**j,2**(j+1)*factorial(j)) for j in range(n+1))
    lo,hi = s(19), s(20)
    assert F(30326532985631,10**14) < lo < hi < F(30326532985632,10**14)
    assert hi < F(304,1000) < F(1,3)
    assert 2*lo+F(1,2)-F(3,2**100) > 1
    print("b* bounds",lo,hi)
    # The excess sigma_b / C at b=.304. log(.5/b)=2 atanh((.5-b)/(.5+b)).
    x = F(500-304,500+304)
    upper = sum(2*x**(2*j+1)/(2*j+1) for j in range(16)) + 2*x**33/(33*(1-x*x))
    assert 1-2*upper > F(48,10000)
    print("1-2log(.5/.304) >", float(1-2*upper), "(display decimal)")
    for t in range(2,2001):
        assert F(t,(t-1)**2) <= F(1,t)+F(6,t*t)
        assert F(t*t,(t-1)**3) <= F(8,t)


def sieve():
    tests = roots = 0
    for B,z in product((2,4,6,12,30,42,54,70,1050,2310),(4,9,16,25,36,49)):
        def w(t):
            return 1 if B%t == 0 else 2
        I = [i for i in range(1,z+1) if mu(i)]
        h = {i:prod((F(w(t),t-w(t)) for t in fk.factorize(i)),start=F(1)) for i in I}
        def g(i):
            return prod((F(w(t),t) for t in fk.factorize(i)),start=F(1))
        G = sum(h.values())
        coeff = {i:sum(mu(r//i)*mu(r)*h[r] for r in I if r%i == 0)/G/g(i)
                 for i in I}
        assert coeff[1] == 1 and max(map(abs,coeff.values())) == 1
        assert sum(coeff[i]*coeff[j]*g(lcm(i,j)) for i,j in product(I,I)) == 1/G
        harmonic = sum(F(1,t) for t in range(1,isqrt(z)+1))
        pair = sum(F(1,i*j) for i,j in product(range(1,isqrt(z)+1),repeat=2)
                   if gcd(i,B) == gcd(i,j) == 1)
        assert G >= pair >= F(phi(B),2*B)*harmonic**2
        for t in I:
            count = sum(i*(B*i+1)%t == 0 for i in range(t))
            assert count == t*g(t)
            roots += 1
        tests += 1
    print("Selberg variants", tests, "CRT root counts", roots)


@lru_cache(maxsize=200000)
def mark(t):
    # lower dyadic grid, additive on products
    return (t**256).bit_length()-1


def cut(X, numerator, denominator=1000):
    lo,hi = 1,2
    while hi**denominator <= X**numerator:
        hi *= 2
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**denominator <= X**numerator:
            lo = m
        else:
            hi = m
    return lo


def identity(p, d, k, M, beta):
    n = (p-1)//(2*d)
    factors = fk.factorize(n)
    ts = [t for t,v in factors.items() if t>5]
    if any(factors[t]>1 for t in ts):
        return (0,0,0)
    N = prod(ts)
    assert n%N == 0 and n%2 and n*2*d == p-1
    # Delta=1/32. Clear the common denominator.
    D = M//32
    def gm(x):
        return max(0,D-abs(x-(M//2-2*D)))
    def gp(x):
        return gm(M-x)
    def ps(a):
        return 2*a*gm(a)
    def ng(a):
        return 2*(M-a)*gm(a)
    vec = [(0,False)]
    for t in ts:
        vec += [(a+mark(t),bad or t>beta) for a,bad in vec]
    signed = sum(-ng(a) if bad else ps(a) for a,bad in vec)
    largest = [t for t in ts if t>beta]
    if not largest:
        return (0,0,0)
    if len(largest) > 1:
        assert signed <= 0
        return (0,1,0)
    z = sum(mark(t) for t in ts)
    assert z<=M
    vals = [a for a,bad in vec if not bad]
    assert len(vals)*2 == len(vec)
    assert signed == sum(ps(a)-ng(z-a) for a in vals)
    L = sum(2*a*(gm(a)-gp(a)) for a in vals)
    assert abs(signed-L) <= 4*(M-z)*M*len(vals)
    return (1,0,int(signed>0))


def counts(k):
    X = 2**k
    sizes = (304,310,333,370,399,453)
    ys = [cut(X,b) for b in sizes]
    beta = cut(X,1,3)
    D = (1,3,5,21,105)
    table = {d:Counter() for d in D}
    for p in fk.inert_primes(X+1,2*X):
        max_power = max(t**e for t,e in fk.factorize(p-1).items())
        for d in D:
            if (p-1)%(2*d):
                continue
            row = table[d]
            row[0] += 1
            for b,y in zip(sizes,ys):
                row[b] += int(max_power <= y)
            for a,v in enumerate(identity(p,d,k,256*k,beta)):
                row[a+1] += v
    for d in D:
        z = table[d]
        print(k,d,*(z[b] for b in (0,)+sizes+(1,2,3)),flush=True)


if __name__ == "__main__":
    numerical()
    sieve()
    print("k d total S304 S310 S333 S370 S399 S453 unique-large multi-large positive-bad")
    for k in (12,15,18,20,22):
        counts(k)

#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/background.py"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk


def vectors(bound):
    for i in range(0,bound+1):
        for j in range(-bound,bound+1):
            if (i or j > 0) and gcd(i,j) == 1:
                yield i,j


@lru_cache(None)
def phi(n):
    return prod((q-1)*q**(a-1) for q,a in fk.factorize(n).items())


def small():
    steps = tests = choices = 0
    for p in fk.inert_primes(7,199):
        n = (p-1)//2
        orders = [0]+[fk.order(x,p) for x in range(1,p)]
        for m in [1,2,3,9,15,30]:
            d = gcd(m,n)
            full,good = [],[]
            for x in (3,5):
                values = {(x*pow(a,2*m,p) % p)**2 % p for a in range(1,p)}
                assert len(values) == n//d
                full.append(sorted(values))
                target = gcd(n//orders[x*x%p],d)
                keep = [t for t in values if n//orders[t] == target]
                assert len(keep)*n >= len(values)*phi(n)
                good.append(keep)
            choices += prod(map(len,good))
            for i,j in vectors(3):
                dist = Counter(pow(u,i,p)*pow(v,j,p)%p for u,v in product(*full))
                assert len(dist) == n//d and set(dist.values()) == {n//d}
                base = pow(9,i,p)*pow(25,j,p)%p
                ind = gcd(n//orders[base],d)
                for x in dist:
                    assert gcd(n//orders[x],d) == ind
                for e,k in Counter(orders[x] for x in dist).items():
                    assert k <= phi(e)
                    assert phi(e)**2 >= e
                tests += 1
                steps += sum(dist.values())
    print("small ordered-pair evaluations",steps,"uniformity tests",tests,
          "retained pairs",choices,flush=True)


def larger():
    # A deterministic toy choice on every inert p in the stated interval.
    rng = Random(303656)
    first = 10**9
    pp = [p for p in range(first+3, first+4097, 4) if fk.is_inert(p)]
    assert all(p < 2**30 for p in pp)
    for m in (1,30,210):
        attempts = wchecks = trunc = both = 0
        max_count = Counter()
        for p in pp:
            n = (p-1)//2
            d = gcd(m,n)
            divisors = prod(k+1 for k in fk.factorize(n).values())
            # L=21 <= 1+log(2^30). Using this smaller value strengthens
            # the individual lower bound in this numerical example.
            den = 128*21**3*m*divisors
            bound = isqrt(n//den)
            old = fk.periods(p)
            target = tuple(n//gcd(n//h,d) for h in old)
            while True:
                attempts += 1
                residues = [rng.randrange(1,p) for _ in range(2)]
                b,c = [x*pow(w,2*m,p)%p for x,w in zip((3,5),residues)]
                u,v = b*b%p,c*c%p
                if (fk.order(u,p),fk.order(v,p)) != target:
                    continue
                good = True
                for i,j in vectors(bound):
                    e = fk.order(pow(u,i,p)*pow(v,j,p)%p,p)
                    if e*max(i,abs(j))**2*den <= n:
                        good = False
                        break
                    wchecks += 1
                if good:
                    break
            for a,x in [(b,3),(c,5)]:
                assert pow(a,n,p) == pow(x,n,p)
                assert pow(a*pow(x,-1,p)%p,(p-1)//gcd(p-1,2*m),p) == 1
            for i,j in vectors(4):
                e = fk.order(pow(u,i,p)*pow(v,j,p)%p,p)
                E = fk.order(pow(9,i,p)*pow(25,j,p)%p,p)
                assert gcd(n//e,d) == gcd(n//E,d)
                assert e*max(i,abs(j))**2*den > n
                max_count[i,j,e] += 1
                trunc += 1
            both += target == (n,n)
        assert max(max_count.values()) < 128*21**2*m
        print("m,p,attempts,short checks,index checks,both full,max count",
              m,len(pp),attempts,wchecks,trunc,both,max(max_count.values()),flush=True)


if __name__ == "__main__":
    small()
    larger()
    print("PASS")

#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/switch.py"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product
from math import factorial, gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from shifted import fk


def constants():
    def partial(n):
        return sum(Fr((-1)**j, 2 * 4**j * factorial(j)) for j in range(n+1))
    lo, hi = partial(15), partial(16)
    assert Fr(38940039153570, 10**14) < lo < hi < Fr(38940039153571, 10**14)
    print("b bounds", lo, hi)
    # e in (0, 1/10000], delta/e < 1/10**6.
    e = Fr(1, 10000)
    assert hi + 2*e + e/4 < Fr(39, 100)
    assert Fr(1, 2) - hi - 2*e - 7*e/4 > Fr(10, 100)
    # log 2 >= 2/3 by integration around 3/2. log 6 < 2.
    assert Fr(200, 3) - 2*e > 60
    assert 1/(hi+e)-Fr(4, 10**6) > Fr(5, 2)
    assert (Fr(5, 2)-Fr(1, 60)-Fr(1, 2)) > Fr(7, 4)
    assert Fr(6, 8*20) > Fr(1, 100)
    assert (Fr(1, 2)-e)*(1+e) < Fr(1, 2)-e/2
    print("S6 S7 S14 S15 constants PASS")


def divs(ds):
    return [prod(t) for t in product(*[(1, p) for p in ds])]


def mu(n):
    ds = fk.factorize(n)
    return (-1)**len(ds) if all(e == 1 for e in ds.values()) else 0


def phi(n):
    return prod((p-1)*p**(e-1) for p, e in fk.factorize(n).items())


def square(z, s):
    I = [i for i in range(1, z+1) if gcd(i, 6*s) == 1 and mu(i)]
    G = sum(Fr(1, phi(i)) for i in I)
    L = {i: i/G*sum(Fr(mu(t//i)*mu(t), phi(t)) for t in I if t%i == 0)
         for i in I}
    c = Counter()
    for i, a in L.items():
        for t, b in L.items():
            c[lcm(i, t)] += a*b
    assert L[1] == 1 and max(map(abs, L.values())) == 1
    for k, y in c.items():
        assert k <= z*z and mu(k) != 0 and gcd(k, 6*s) == 1
        assert abs(y) <= 3**len(fk.factorize(k))
    assert sum(y/k for k, y in c.items()) == 1/G
    assert G >= Fr(phi(6*s),6*s)*sum(Fr(1, i) for i in range(1,z+1))
    return L, c


def principal():
    # A toy box intentionally sharing prime factors with some sieve moduli.
    Q, B = (7, 11, 43), (5, 13)
    D, T = (5, 7, 11), tuple(t for t in fk.primes_upto(113) if t > 37)
    H = sum(Fr(1, t) for t in D)
    H1 = sum(Fr(1, t) for t in T)
    H2 = (H-sum(Fr(1, t*t) for t in D))/H**2
    A, U = 1000, 1140
    Rs = range(A+1, U+1, 2)
    w1 = {r: sum(r%t == 0 for t in T) for r in Rs}
    w2 = {r: (1-sum(r%t == 0 for t in D)/H)**2 for r in Rs}
    checks = samples = shared = 0
    ks = set()
    for z, s in product((13, 19, 23, 37, 53), (5, 13, 47)):
        L, c = square(z, s)
        ks.update(c)
        left = right = hit = 0
        for q, b, r in product(Q, B, Rs):
            p = 1+6*q*b*r
            w = w1[r]+w2[r]
            left += w*sum(x for k, x in L.items() if p%k == 0)**2
            right += w*sum(x for k, x in c.items() if p%k == 0)
            hit += w*fk.is_prime(p)
            samples += 1
        assert left == right and left >= hit
    for k in ks:
        fac = fk.factorize(k)
        F = divs(fac)
        t1 = sum(Fr(1, t) for t in T if k%t)
        h = sum(Fr(1, t) for t in D if k%t)
        h2 = sum(Fr(1, t*t) for t in D if k%t)
        t2 = 1-2*h/H+(h*h+h-h2)/H**2
        assert 0 <= H1-t1 <= Fr(len(fac), 37)
        assert abs(t2-H2) <= (H-h)*(2/H+(2*H+2)/H**2)
        main = Fr((U-A)*phi(k), 2*k)
        diff1 = sum(w1[r] for r in Rs if gcd(r, k) == 1)-main*t1
        diff2 = sum(w2[r] for r in Rs if gcd(r, k) == 1)-main*t2
        assert abs(diff1) <= len(F)*len(T)
        assert abs(diff2) <= len(F)*(1+len(D)/H)**2
        # By CRT, a prime t | k contributes t-2 or -1 to the sum
        # of nontrivial characters on a unit, according to its residue.
        conductor = {f: tuple(fk.factorize(f)) for f in F}
        ph = phi(k)
        for q, b, r in product(Q, B, Rs):
            p = 1+6*q*b*r
            if gcd(q*b*r, k) != 1:
                assert p%k != 0
                shared += 1
            else:
                count = sum(prod(t-2 if p%t == 0 else -1 for t in ts)
                            for ts in conductor.values())
                assert count == ph*(p%k == 0)
            checks += 1
    print("Selberg samples", samples, "moduli", len(ks),
          "orthogonality", checks, "nonunits", shared)


def candidates(p, X):
    """All (q,l,R) in the scaled half-window test; the two last fields mark the cuts."""
    n = (p-1)//2
    fac = fk.factorize(n)
    powers = all((t**v)**100 <= X**39 for t, v in fac.items())
    for q in fac:
        if q**100 <= X**27 or q**100 > X**39:
            continue
        for l in fac:
            M = q*l
            if not (3 < l < q and M**100 > X**38 and M*M <= X):
                continue
            assert n % (3*M) == 0
            R = n//(3*M)
            assert R%2 and p == 1+6*M*R
            ok = powers and max(fk.factorize(R), default=1) < q and gcd(R,M) == 1
            ds = [d for d in fac if 3 < d and d**100 <= X**17 and R%d == 0
                  and fac[d] == 1]
            yield (q, l, R, ok, sorted(ds))


def panels(k):
    X = 2**k
    for p in fk.primes_upto(2*X):
        if p <= X or p%12 != 7:
            continue
        yield p, list(candidates(p, X))


def count():
    for k in (14, 16, 18, 20, 22, 23):
        data = [Counter(), Counter()]
        for p, records in panels(k):
            t = data[int(2*p > 3*2**k)]
            t["p"] += 1
            t["pairs"] += len(records)
            t["smooth"] += sum(ok for _, _, _, ok, _ in records)
            t["d"] += sum(int(ok and bool(ds)) for _, _, _, ok, ds in records)
            t["unique"] += int(any(ok and ds for _, _, _, ok, ds in records))
        print(k, *[tuple(t[key] for key in ("p", "pairs", "smooth", "d", "unique"))
                    for t in data], flush=True)


if __name__ == "__main__":
    constants()
    principal()
    count()

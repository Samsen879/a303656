#!/usr/bin/env python3
"""Independent finite checks for long_window_entrance.md; stdlib only.

No finite experiment proves its asymptotic estimates.  This program checks
actual lattice counts, exact hyperbola/CRT identities, local factors, and the
pointwise conversion from representation weight to the Boolean joint.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt, lcm, log
import argparse


def primes(n):
    flag = bytearray(b'\1') * (n + 1)
    flag[:2] = b'\0\0'
    for p in range(2, isqrt(n) + 1):
        if flag[p]:
            flag[p*p:n+1:p] = b'\0' * ((n-p*p)//p + 1)
    return [p for p in range(2, n + 1) if flag[p]]


def representations(n):
    # Enumerate actual signed lattice coordinates, not prime-factor formulas.
    r = [0] * (n + 1)
    for x in range(isqrt(n) + 1):
        for y in range(isqrt(n - x*x) + 1):
            r[x*x+y*y] += (1 if x == 0 else 2)*(1 if y == 0 else 2)
    return r


def chi(n):
    return 0 if n % 2 == 0 else 1 if n % 4 == 1 else -1


def crt(a, q, b, r):
    g = gcd(q, r)
    if (b-a) % g:
        return None
    t = ((b-a)//g * pow(q//g, -1, r//g)) % (r//g) if r//g > 1 else 0
    return (a+q*t) % lcm(q, r), lcm(q, r)


def progression(alpha, A, B, d):
    aq = (alpha, 216)
    for ar in [(0, A), (-24, B), (0, d)]:
        aq = crt(*aq, *ar)
        if aq is None:
            return None
    return aq


def eta(q, a):
    counts = [0] * q
    for x in range(q):
        counts[x*x % q] += 1
    return sum(v*counts[(a-u) % q] for u, v in enumerate(counts))


def factors(n):
    fs = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            fs.append((p, k))
        p += 1
    if n > 1:
        fs.append((n, 1))
    return fs


def psi(n):
    value = Q(1)
    for p, k in factors(n):
        assert p % 4 == 1
        value *= k + 1 - Q(k, p)
    return value


def F(n):
    value = psi(n)/n
    for p, _ in factors(n):
        value /= 1+Q(1, p)
    return value


def local_factor_check():
    for p in primes(200):
        if p % 4 != 1:
            continue
        g1, g2 = 2*F(p), 2*F(p*p)
        gstar = (g1-g2)/(1-g2)
        Y = Q(p*p+2*p-4, 2*p*(p-1))
        assert gstar == Q(4*(p-1), p*p+2*p-4)
        assert Q(1, 2) < Y < 1 and Y*gstar == Q(2, p)
        assert 0 < g2 < 1


def exact_hyperbola_check(r, Y=40000):
    T = isqrt(Y)
    assert T*T == Y
    for alpha in (73, 181):
        for A, B in ((1, 1), (5, 1), (25, 1), (5, 13), (1, 25)):
            direct = sum(r[m]*r[m+24] for m in range(alpha, Y+1, 216)
                         if m % A == 0 and (m+24) % B == 0)
            expanded = 0
            for d in range(1, T+1):
                if chi(d) == 0:
                    continue
                aq = progression(alpha, A, B, d)
                assert (aq is not None) == (gcd(d, 6*B) == 1)
                if aq is None:
                    continue
                a, q = aq
                assert q == 216*B*lcm(A, d)
                # alpha is never 0 modulo 216, so a is positive here.
                first = sum(r[m+24] for m in range(a, Y+1, q))
                second = sum(r[m+24] for m in range(a, d*T+1, q))
                expanded += 4*chi(d)*(2*first-second)
                if d in (1, 3, 5, 7):
                    predicted = Q(1, 81)*psi(B)/B/lcm(A, d)
                    for p, _ in factors(A*d):
                        predicted *= 1-Q(chi(p), p)
                    assert Q(eta(q, (a+24) % q), q*q) == predicted
            assert expanded == direct, (alpha, A, B, expanded, direct)


def boolean_minorant_check(r, limit=20000, v=17):
    ps = [p for p in primes(v) if p % 4 == 1]
    rho = []
    for k in range(len(ps)+1):
        for subset in combinations(ps, k):
            d, w = 1, Q((-1)**k)
            for p in subset:
                d *= p
                w *= Q(p*p+2*p-4, 2*p*(p-1))
            rho.append((d, w))
    # This finite rho is full inclusion-exclusion, not the asymptotic Brun
    # weight. It verifies the pointwise weighted transformation exactly.
    Nmax = (limit+24)**2
    kmax = 0
    while v**(kmax+1) <= Nmax:
        kmax += 1
    conversion = Q(1, 16*2**kmax)
    checked = 0
    for alpha in (73, 181):
        for m in range(alpha, limit+1, 216):
            assert gcd(m, m+24) == 1
            N = m*(m+24)
            f = factors(N)
            sf = all(k == 1 for p, k in f if p % 4 == 1)
            boolean = int(r[m] != 0 and r[m+24] != 0)
            weight = sum((w for d, w in rho if N % d == 0), Q(0))
            omega_v = sum(1 for p in ps if N % p == 0)
            assert weight <= Q(1, 2**omega_v)
            if sf and boolean:
                omega = sum(1 for p, _ in f if p % 4 == 1)
                assert r[m]*r[m+24] == 16*2**omega
            assert boolean >= conversion*int(sf)*r[m]*r[m+24]*weight
            checked += 1
    return checked


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--N', type=int, default=2_000_000)
    args = ap.parse_args()
    assert args.N >= 40000
    r = representations(args.N+24)
    local_factor_check()
    exact_hyperbola_check(r)
    k = boolean_minorant_check(r)
    print('PASS: local Euler identities, 10 exact hyperbola/CRT sums,')
    print(f'      216 phase local densities, {k} pointwise Boolean minorants.')
    print('Diagnostic only: actual weighted mean and predicted 8/27.')
    for alpha in (73, 181):
        weighted = sum(r[m]*r[m+24] for m in range(alpha, args.N+1, 216))
        joint = sum(bool(r[m] and r[m+24]) for m in range(alpha, args.N+1, 216))
        print(alpha, 'N=', args.N, 'weighted/N=', weighted/args.N,
              'prediction=', 8/27, 'actual Boolean pairs=', joint)


if __name__ == '__main__':
    main()

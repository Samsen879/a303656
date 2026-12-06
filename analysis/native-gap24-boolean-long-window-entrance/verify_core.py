#!/usr/bin/env python3
"""Small, standalone actual-integer controls. Python standard library only.
Finite identities do not prove any asymptotic theorem in the accompanying notes.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt


def factors(n):
    out, p = [], 2
    while p*p <= n:
        k = 0
        while n % p == 0:
            n //= p; k += 1
        if k: out.append((p, k))
        p += 1
    if n > 1: out.append((n, 1))
    return out


def is_norm(n):
    # Independent of the factorization criterion used for divisor weights.
    return any((lambda y: y*y == n-x*x)(isqrt(n-x*x))
               for x in range(isqrt(n)+1))


def inert_divisors(fs, panel=None):
    out = {1: 1}
    for p, k in fs:
        if p % 4 != 3 or p <= 3 or (panel is not None and p not in panel):
            continue
        old = list(out.items())
        for j in range(1, k+1):
            for d, sign in old: out[d*p**j] = sign*(-1)**j
    return out


def odd_kernel(fs, panel=None):
    q = 1
    for p, k in fs:
        if p > 3 and p % 4 == 3 and k % 2 and (panel is None or p in panel):
            q *= p
    return q


def panel_check(a):
    X, s, t, panel, E0, Z = 20000, 730, 754, {7, 11}, 64, 200
    N, md, me, joint, q1s, q2s, physical = 0, Counter(), Counter(), Counter(), Counter(), Counter(), 0
    weights_d, weights_e = {}, {}
    for n in range(X+1, 2*X+1):
        if n % 216 != a: continue
        m1, m2 = n-s, n-t
        assert gcd(m1, m2) == 1 and m1 % 4 == m2 % 4 == 1 and m1*m2 % 3
        f1, f2 = factors(m1), factors(m2)
        ds, es = inert_divisors(f1), inert_divisors(f2, panel)
        q1, q2 = odd_kernel(f1), odd_kernel(f2, panel)
        assert is_norm(m1) == (q1 == 1)
        kernel = sum(x*y for d, x in ds.items() for e, y in es.items() if gcd(d, e) == 1)
        assert kernel == int(q1 == q2) == int(is_norm(m1) and q2 == 1)
        physical += kernel; N += 1; q1s[q1] += 1; q2s[q2] += 1
        md.update(ds.keys()); me.update(es.keys()); weights_d.update(ds); weights_e.update(es)
        for d in ds:
            for e in es:
                if gcd(d, e) == 1:
                    assert d*(m1//d)-e*(m2//e) == 24
                    joint[d, e] += 1
    full, long = F(0), F(0)
    for d in md:
        for e in me:
            if gcd(d, e) != 1: continue
            term = weights_d[d]*weights_e[e]*F(N*joint[d, e]-md[d]*me[e], N*N)
            full += term
            if e <= E0 and d*e > Z: long += term
    assert full == F(physical, N)-sum(F(v*q2s[q], N*N) for q, v in q1s.items())
    expected = {71: (92, F(-209, 8464), F(-105, 4232)),
                179: (93, F(-203, 8649), F(-208, 8649))}
    assert (N, full, long) == expected[a]
    print('actual panel', a, 'N=', N, 'full=', full, 'long=', long)


def literal_shared_kernel():
    X, c, n = 10**9, 12, 1000027583
    s, t = 3**c+1, 3**c+5**6
    m1, m2 = n-s, n-t
    assert 4*X <= 3**(2*c) and 2*3**c <= X and 5**12 <= X
    assert X < n <= 2*X and n % 216 == 71 and t-s == 15624
    assert m1 == 217*(198**2+2137**2) and m2 == 217*(1026**2+1885**2)
    assert gcd(m1, m2) == 217 and odd_kernel(factors(m1)) == odd_kernel(factors(m2)) == 217
    assert not is_norm(m1) and not is_norm(m2)
    print('actual determinant witness', n, 'gcd=', gcd(m1, m2), 'both Boolean values=0')


def exact_local_checks():
    for p in (5, 13, 17, 29):
        g1, g2 = F(2*(2*p-1), p*(p+1)), F(2*(3*p-2), p*p*(p+1))
        Y = F(p*p+2*p-4, 2*p*(p-1))
        assert Y*(g1-g2)/(1-g2) == F(2, p) and F(1, 2) < Y < 1
    for theta in (F(9, 10), F(11, 12), F(1)):
        e = theta-F(5, 6); delta, eta = e/16, e/4
        assert delta+2*eta < F(1, 8)
        assert F(5, 6)+2*delta+3*eta < theta and delta < eta/2
    assert F(13, 75)+F(6, 169)+F(3, 26) < F(1, 3)
    print('exact local sieve factors and window exponent budgets: PASS')


if __name__ == '__main__':
    exact_local_checks()
    for a in (71, 179): panel_check(a)
    literal_shared_kernel()
    print('PASS. Actual finite controls only; no numerical asymptotic threshold claimed.')

#!/usr/bin/env python3
"""Independent exact checks of the low-effective-conductor Euler budget.

Only the standard library is used. This checks finite algebraic identities
and rational inequalities, not the unproved signed high-conductor gate.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, gcd
import json


@lru_cache(None)
def factor(n):
    assert n >= 1
    out = []
    p = 2
    while p*p <= n:
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        if a:
            out.append((p, a))
        p += 1
    if n > 1:
        out.append((n, 1))
    return tuple(out)


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d*p**j for d in ds for j in range(a+1)]
    return sorted(ds)


def tau(n):
    z = 1
    for p, a in factor(n):
        z *= a+1
    return z


def sigmainv(n):
    return sum((F(1, d) for d in divisors(n)), F(0))


def f(n):
    return F(2**len(factor(n))*tau(n), n)*sigmainv(n)


def y(p):
    return F(p+1, 2*p-1)


def local(Q, g, k0, p):
    a = dict(factor(Q)).get(p, 0)
    if a:
        return F(2, p)*F(a+2, a+1)*sigmainv(p**(a+1))/sigmainv(p**a)
    if ((g*Q)**2-k0*k0) % p == 0:
        return 1+F(4*(p+1), p*p)
    return F(8*(p+1), p*p)


def main():
    primes = (5, 13, 17)
    squarefree = [1]
    for p in primes:
        squarefree += [p*d for d in squarefree]
    cases = [(1, 2, 12), (5, 4, 6), (25, 12, 2),
             (65, 2, 12), (169, 4, 6), (13, 1, 12),
             (125, 2, 12)]
    exact_branches = cutoff_checks = 0
    zero_deflation_detected = False
    summaries = []
    for Q, g, k0 in cases:
        A0 = (g*Q)**2-k0*k0
        assert A0 and gcd(Q, 6*k0) == 1
        total = F(0)
        for d in squarefree:
            ys = F(1)
            predicted = f(Q)
            for p, _ in factor(d):
                ys *= y(p)
                predicted *= local(Q, g, k0, p)
            actual = F(0)
            wrong_no_deflation = F(0)
            for t in range(d):
                if (t*t-1) % d:
                    continue
                D = gcd(k0+g*Q*t, d*Q)
                n = d*Q//D
                assert gcd(D, n) == gcd(D, Q) == 1
                actual += f(n)
                wrong_no_deflation += f(d*Q)
                ds = divisors(n)
                for B in set([1, n, *ds]):
                    lhs = sum((sum(divisors(c)) for c in ds if c <= B), 0)
                    rhs = B*tau(n)*sigmainv(n)
                    assert lhs <= rhs
                    cutoff_checks += 1
                exact_branches += 1
            assert actual == predicted
            zero_deflation_detected |= actual != wrong_no_deflation
            total += ys*actual
        product = f(Q)
        for p in primes:
            product *= 1+y(p)*local(Q, g, k0, p)
        assert total == product
        summaries.append({'Q':Q,'g':g,'k0':k0,'exact_weighted_Euler_sum':str(total)})

    assert zero_deflation_detected
    for p in (5, 13, 17, 29, 37, 41, 53, 101):
        generic = 1+y(p)*F(8*(p+1), p*p)
        assert generic <= F(p, p-2)**2
        # Independent expansion of the claimed positive numerator.
        discrepancy = 1-generic*F(p-2, p)**2
        assert discrepancy == F(4*(p**3+7*p*p-8*p-8), p**4*(2*p-1))
        exception = 1+y(p)*(1+F(4*(p+1), p*p))
        if p == 5:
            assert exception == F(173, 75)
        else:
            assert exception < 2
        for a in range(1, 10):
            assert local(p**a, 2, 12, p) <= F(8*(p+1), p*p)
    for k in (1, 2, 4, 7, 9):
        for a in range(100):
            assert (a+1)**k <= comb(a+2**k-1, 2**k-1)
    print(json.dumps({'status':'PASS', 'exact_branches':exact_branches,
                      'effective_cutoff_checks':cutoff_checks,
                      'wrong_no_deflation_negative_control_detected':zero_deflation_detected,
                      'cases':summaries,
                      'claim_scope':'finite algebra and controls; not SG'}, indent=2))


if __name__ == '__main__':
    main()

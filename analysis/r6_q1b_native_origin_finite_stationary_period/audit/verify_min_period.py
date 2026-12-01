"""Exact minimum H_V period: cap formula versus native Gaussian energies.

The energy side discovers actual eventual power cycles by walking residues;
it never uses the order-ratio zero criterion or the proposed cap formula.
The cap side computes unit orders by Euler divisors and modular powers.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import gcd, lcm


@cache
def factor(n):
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


def val(n, p):
    assert n > 0
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d*p**j for d in ds for j in range(a+1)]
    return ds


def mobius(n):
    fs = factor(n)
    return 0 if any(a > 1 for p, a in fs) else (-1)**len(fs)


@cache
def unit_order(b, n):
    assert gcd(b, n) == 1
    if n == 1:
        return 1
    t = 1
    for p, a in factor(n):
        t *= (p-1)*p**(a-1)
    for q, _ in factor(t):
        while t % q == 0 and pow(b, t//q, n) == 1:
            t //= q
    assert pow(b, t, n) == 1
    return t


def cap_period(V):
    primes = dict(factor(V))
    ans = 1
    for p, a in primes.items():
        if p == 2:
            continue
        caps = [a]
        for b in (3, 5):
            if p == b:
                continue
            r = unit_order(b, p)
            w = val(b**r-1, p)
            M = max((val(unit_order(b, q), p)
                     for q in primes if q != p and q != b), default=0)
            caps.append(w+M)
        ans *= p**min(caps)
    K = {b: max((val(unit_order(b, q), 2)
                 for q in primes if q != 2 and q != b), default=0)
         for b in (3, 5)}
    u = min(primes.get(2, 0), 2+max(1, K[3]), 2+K[5])
    c2 = 0 if u <= 1 or (u == 2 and K[3] == 0) else u
    ans *= 2**c2
    assert V % ans == 0
    return ans


def actual_cycle(b, n):
    # Direct residue dynamics, including the complete nonunit transient.
    seen, seq = {}, []
    x = 1 % n
    while x not in seen:
        seen[x] = len(seq)
        seq.append(x)
        x = b*x % n
    return seq[seen[x]:]


@cache
def actual_pair_collision(n):
    A, B = actual_cycle(3, n), actual_cycle(5, n)
    C = Counter((a+b) % n for a in A for b in B)
    return F(sum(c*c for c in C.values()), (len(A)*len(B))**2)


@cache
def actual_gaussian_primitive_energy(d):
    primitive = sum(mobius(d//c)*c*actual_pair_collision(c)
                    for c in divisors(d))
    assert primitive >= 0
    w = 1 if d % 2 else 0 if d % 4 else 4
    return F(w, d*d)*primitive


def main():
    for V in range(1, 501):
        active = [d for d in divisors(V)
                  if actual_gaussian_primitive_energy(d) > 0]
        true_period = lcm(*active)
        predicted = cap_period(V)
        assert true_period == predicted, (V, true_period, predicted)
        assert actual_gaussian_primitive_energy(predicted) > 0
    print('V=1..500: all exact minimum periods and active top caps passed')
    controls = ((28, 28, F(1, 3024)), (56, 56, F(1, 1512)),
                (112, 56, F(0)), (216, 24, F(0)))
    for V, period, energy in controls:
        assert cap_period(V) == period
        assert actual_gaussian_primitive_energy(V) == energy
        print('V, minimal period, top primitive Gaussian energy:', V, period, energy)
    assert actual_gaussian_primitive_energy(24) == F(1, 48)


if __name__ == '__main__':
    main()

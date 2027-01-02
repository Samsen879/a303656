"""Small number-theory helpers shared by the review scripts (standard library + numpy only)."""
from math import gcd
import numpy as np


def primes_upto(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0].tolist()


def factor(n):
    """Trial-division factorisation (n small)."""
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mult_order(a, p, group_order=None, fac=None):
    """Multiplicative order of a mod prime p."""
    a %= p
    if a == 0:
        raise ValueError
    n = p - 1 if group_order is None else group_order
    fac = factor(n) if fac is None else fac
    o = n
    for q in fac:
        while o % q == 0 and pow(a, o // q, p) == 1:
            o //= q
    return o


def phi(n):
    r = n
    for q in factor(n):
        r = r // q * (q - 1)
    return r


def lcm(a, b):
    return a // gcd(a, b) * b


def is_squarefree(n):
    return all(e == 1 for e in factor(n).values())


def element_of_order(m, p):
    """Some element of exact order m in F_p^* (m | p-1)."""
    assert (p - 1) % m == 0
    fm = factor(m)
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if all(pow(x, m // q, p) != 1 for q in fm):
            return x
    raise RuntimeError


def cyclotomic_value(n, x):
    """Phi_n(x) as an exact integer via Mobius inversion of x^k - 1."""
    num, den = 1, 1
    fn = factor(n)
    primes = list(fn)
    from itertools import combinations
    for r in range(len(primes) + 1):
        for S in combinations(primes, r):
            k = n
            for q in S:
                k //= q
            if r % 2 == 0:
                num *= x ** k - 1
            else:
                den *= x ** k - 1
    assert num % den == 0
    return num // den

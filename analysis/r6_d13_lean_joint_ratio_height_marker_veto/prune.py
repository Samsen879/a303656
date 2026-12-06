"""Exact finite D=13 factor-pair pruning with both original signed outputs."""
from collections import defaultdict
from dataclasses import dataclass
from functools import cache
from math import gcd, isqrt


@cache
def prime(p):
    return p > 2 and all(p % d for d in range(2, isqrt(p) + 1))


def label(n, p):
    """Labels 0 and 1 are exact. Label 2 means divisible by p²."""
    return 2 if n % (p*p) == 0 else int(n % p == 0)


def square_local(n, p):
    """Necessary square condition on an actual integer for an odd prime."""
    if n == 0:
        return True
    while n % (p*p) == 0:
        n //= p*p
    return pow(n % p, (p-1)//2, p) == 1


def square_mod_p2(n, p):
    if n % p == 0:
        return n % (p*p) == 0
    # A unit square root lifts uniquely for each permitted root mod p.
    return square_local(n, p)


def gap_label(M, X, Y, H, p):
    """Read using the gap. This is exact even when X or Y is a nonunit."""
    m = p*p
    g = (Y-X) % m
    return label((g*g+4*(M % m)-676*(H % m)) % m, p)


def phase_numerators(X, Y, I, T):
    g = Y-X
    return tuple((5*g+12*j, -12*g+5*j) for j in (I, I+52*T))


def local_mask(P, Q, p, tests, with_ratio=True):
    """Enumerate exact local pairs mod p² using one linear lift equation.

    This is a positive-prime small-modulus preflight, independent of heights.
    No divisors of the full material product are consumed.
    """
    if not prime(p) or gcd(p, 26) != 1:
        raise ValueError("preflight needs an odd prime coprime to 26")
    q = p*p
    M = P*Q % q
    heads = tuple((H % q, k) for H, k in tests)
    for r in range(p):
        if r:
            seconds = (M*pow(r, -1, p) % p,)
        elif M % p == 0:
            seconds = range(p)
        else:
            continue
        for s in seconds:
            u = (r+s)*pow(26, -1, p) % p
            if any(((u*u-H) % p == 0) != (k != 0) for H, k in heads):
                continue
            if with_ratio and any(v % p and not square_local(v, p) for v in (P*r,Q*s)):
                continue
            c = (M-r*s)//p
            if r:
                rinv = pow(r,-1,p)
                digits = ((a,(c-s*a)*rinv % p) for a in range(p))
            elif s:
                a = c*pow(s,-1,p) % p
                digits = ((a,b) for b in range(p))
            elif c % p == 0:
                digits = ((a,b) for a in range(p) for b in range(p))
            else:
                continue
            for a,b in digits:
                X,Y = r+p*a,s+p*b
                if with_ratio and not (square_mod_p2(P*X,p) and square_mod_p2(Q*Y,p)):
                    continue
                if all(gap_label(M,X,Y,H,p)==k for H,k in heads):
                    yield X,Y


@dataclass(frozen=True)
class Candidate:
    X: int
    Y: int
    U: int
    D: int
    E: int
    minus: tuple
    plus: tuple


def factor_pairs(x, j, K, t, tests=(), preflight=(), check_heads=True):
    """Return all candidates meeting the stated panel and finite gates.

    The second selected factor of an integral chart is j/13. Tests are
    (prime, squared offset, shell label). Preflight primes are caller-chosen.
    Additional chart-specific gates can be imposed on the returned candidates.
    """
    if min(x,j,K,t) <= 0 or j*t % 13:
        raise ValueError("expected positive allocation with integral products")
    T,I = x*j,2*(K*t-13*x*j)
    if T % 13:
        return
    A,S = x*K,j*t//13
    B,C = A+S,S-A
    P,Q = (13*x)**2+t*t,j*j+K*K
    M = P*Q
    by_prime = defaultdict(list)
    for p,H,k in tests:
        if not prime(p) or gcd(p,26)!=1 or k not in (0,1,2):
            raise ValueError("invalid shell test")
        by_prime[p].append((H,k))
    for p in preflight:
        if next(local_mask(P,Q,p,by_prime[p]),None) is None:
            return

    V = isqrt(2*B*B+25)
    delta = (26*V)**2-4*M
    if delta < 0:
        return
    lo = max(1,(26*V-isqrt(delta)+1)//2)
    bottom = (26*B)**2-4*M
    hi = isqrt(M)
    if bottom >= 0:
        hi = min(hi,(26*B-isqrt(bottom)-1)//2)
    for l in range(lo,hi+1):
        h,rem = divmod(M,l)
        if rem:
            continue
        for X,Y in (((l,h),(h,l)) if l!=h else ((l,h),)):
            U,rem = divmod(X+Y,26)
            if rem or (check_heads and (U%64,U%3)!=(27,2)):
                continue
            product = P*X
            if any(not square_local(product,p) or
                   any(gap_label(M,X,Y,H,p)!=k for H,k in rows)
                   for p,rows in by_prime.items()):
                continue
            minus,plus = phase_numerators(X,Y,I,T)
            if any(v%338 for v in (*minus,*plus)):
                continue
            g = gcd(P,X)
            ds,es = P//g,X//g
            D,E = isqrt(ds),isqrt(es)
            if (D*D,E*E)!=(ds,es):
                continue
            minus = tuple(v//338 for v in minus)
            plus = tuple(v//338 for v in plus)
            assert gcd(D,E)==1 and Q%(E*E)==0 and Y==D*D*(Q//(E*E))
            assert sum(v*v for v in minus)==U*U-B*B
            assert sum(v*v for v in plus)==U*U-C*C
            yield Candidate(X,Y,U,D,E,minus,plus)

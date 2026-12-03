#!/usr/bin/env python3
"""Portable exact denominator tools for the native D=13 canonical circle.

These are necessary-data tools, not a full-axis or SourceCoverage verifier.
The seed must be primitive. Targets may be nonprimitive. All actual rational
denominators are retained; no factorization of the full circle norm is used.
"""
from math import gcd

if not __debug__:
    raise SystemExit('Run without -O.')


def canonical(L, T, sigma):
    assert sigma % 676 == 0
    nu, nv = 5*L+12*T, 5*T-12*L
    assert nu % 338 == nv % 338 == 0
    u, v, C = nu//338, nv//338, sigma//676
    assert u*u+v*v == C and u % 2 == 1 and v % 4 == 2
    return u, v, C


def denominator_pair(u, v, u0, v0):
    """Exact h,hbar from the primitive seed and its canonical conjugate."""
    C = u0*u0+v0*v0
    assert C > 0 and C % 2 and gcd(u0, v0) == 1
    assert u*u+v*v == C and u % 2 == u0 % 2 == 1 and v % 2 == v0 % 2 == 0
    dot, cross = u*u0+v*v0, v*u0-u*v0
    dotbar, crossbar = u*u0-v*v0, v*u0+u*v0
    h = C//gcd(C, dot, cross)
    hbar = C//gcd(C, dotbar, crossbar)
    assert h*hbar == C and gcd(h, hbar) == gcd(u, v)
    return h, hbar


def angle(u, v, u0, v0):
    """Unique primitive p/q, q>0, or None at the antipode."""
    C = u0*u0+v0*v0
    assert u*u+v*v == C
    dot, cross = u*u0+v*v0, v*u0-u*v0
    if C+dot == 0:
        assert cross == 0
        return None
    common = gcd(cross, C+dot)
    p, q = cross//common, (C+dot)//common
    assert q > 0 and gcd(p, q) == 1
    h = p*p+q*q
    assert u*h == u0*(q*q-p*p)-2*v0*p*q
    assert v*h == v0*(q*q-p*p)+2*u0*p*q
    return p, q, h


def least_odd_strictly_above(n, d):
    assert n >= 0 and d > 0
    ans = 2*((n+d)//(2*d))+1
    assert ans*d > n and (ans-2)*d <= n
    return ans


def external_split_data(u, v, u0, v0, D, delta, seed_depth=3124):
    """Data for a proven-closed complete support D; caller retains original bridge.

    D must be coprime to C/D. If the O2 family on this support has been proved
    closed, a full original bridge axis requires external_factors > 1 and the
    two bounds. Merely receiving this dictionary does not prove an axis exists.
    Constants 5057/4096 and 1553/173056 are specific to the two frozen physical
    angle bounds and original 13-direction reflection; verify for a new receiver.
    """
    C = u0*u0+v0*v0
    assert D > 0 and C % D == 0 and gcd(D, C//D) == 1
    assert delta >= 0
    def depth3(n):
        assert n > 0
        depth = 0
        while n % 3 == 0:
            depth += 1
            n //= 3
        return depth
    assert depth3(24*u+10*v) == delta
    assert depth3(24*u0+10*v0) == seed_depth and (10*u0-24*v0) % 3
    h, hbar = denominator_pair(u, v, u0, v0)
    R = C//D
    r, s = gcd(h, R), gcd(hbar, R)
    assert r*s == R
    power = 3**(2*min(delta, seed_depth))
    lower_r = least_odd_strictly_above(5057*power, 4096*D)
    lower_s = least_odd_strictly_above(1553*power, 173056*D)
    return dict(h=h, hbar=hbar, remaining=R, r=r, s=s,
                lower_r=lower_r, lower_s=lower_s)


def fixture():
    # Repeated prime power and a genuinely nonprimitive target.
    h, hbar = denominator_pair(5, 10, 11, 2)
    assert (h, hbar) == (5, 25) and gcd(h, hbar) == 5
    assert angle(5, 10, 11, 2) == (1, 2, 5)
    assert angle(-11, -2, 11, 2) is None
    return {'C': 125, 'seed': [11, 2], 'target': [5, 10], 'h': h, 'hbar': hbar}


if __name__ == '__main__':
    print(fixture())

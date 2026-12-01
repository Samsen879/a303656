#!/usr/bin/env python3
"""Actual native high-conductor components need not gain a factor H/c.

Exact rational replay; all real critical-window comparisons are certified
by integer powers. This is a component countercontrol, not a counterexample
to the complete Brun remainder or to Boolean density.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd


def frac(x):
    return x - x.numerator // x.denominator


def psi0(x):
    f = frac(x)
    return f - F(1, 2) if f else F(0)


def S5_over_pi(x):
    return -psi0(x) + psi0(5 * x) / 5


def bezout(a, b):
    r0, r, x0, x, y0, y = a, b, 1, 0, 0, 1
    while r:
        j = r0 // r
        r0, r, x0, x, y0, y = r, r0-j*r, x, x0-j*x, y, y0-j*y
    if r0 < 0:
        r0, x0, y0 = -r0, -x0, -y0
    assert r0 == 1
    return x0, y0


def literal_phases(aexp, alpha):
    aa, bb = 1, 0
    for _ in range(aexp):
        aa, bb = 2 * aa - bb, aa + 2 * bb
    q = 5**aexp
    assert aa * aa + bb * bb == q and gcd(aa, bb) == 1
    vv = set()
    for a, b in ((aa, bb), (aa, -bb)):
        for _ in range(4):
            vv.add((a, b))
            a, b = -b, a
    assert len(vv) == 8
    out = Counter()
    for a, b in vv:
        x, y = bezout(a, b)
        c0, d0 = -12 * y, 12 * x
        r = a * c0 + b * d0
        for t in range(216):
            c, dd = c0 + a * t, d0 + b * t
            if (2 * a - dd) % 2 or (2 * b + c) % 2:
                continue
            U, V = (2 * a - dd) // 2, (2 * b + c) // 2
            XX, YY = (2 * a + dd) // 2, (2 * b - c) // 2
            m = U * U + V * V
            assert XX * XX + YY * YY == m + 24
            if m % 216 == alpha:
                out[frac(F(r + q * t, 216 * q))] += 1
    return out


def run(aexp, z):
    q = 5**aexp
    assert aexp % 18 == 1 and q % 216 == 5
    w = z * pow(18, -1, q) % q
    assert (324 * w * w + 1) % q == 0
    for alpha in (73, 181):
        shift = F(0) if alpha == 73 else F(1, 2)
        phases = tuple(frac(shift + s * F(7, 54) + t * F(w, q))
                       for s in (-1, 1) for t in (-1, 1))
        assert literal_phases(aexp, alpha) == Counter({p: 4 for p in phases})
        chosen = phases[0]
        location = frac(F(1, 5) - chosen)
        jump_points = [(frac(F(j, 5) - p), j, p)
                       for p in phases for j in range(5)]
        distances = []
        for point, j, phase in jump_points:
            if point == location:
                assert j == 1 and phase == chosen
                continue
            dist = frac(point - location)
            distances.append(min(dist, 1 - dist))
        gap = min(distances)
        assert gap**3 * q > F(1, 512)
        u0, eps = 1 + location, gap / 2
        X = q - 12 + F(36, q) + 11664 * q * u0 * u0
        assert X >= 100 and q**3 > X**2
        assert 1 <= u0 < 2 and X < 50000 * q
        # H=X^(2/3), Z=X-H/2. Both scaled u-endpoints are within
        # (1/16)q^(-1/3) of u0, certified by 1400^3>50000^2 and
        # 1400/23328<1/16; the gap condition places them in the
        # same two constant chambers as these exact rational probes.
        assert 1400**3 > 50000**2 and F(1400, 23328) < F(1, 16)
        lower = 8 * sum(S5_over_pi(u0 - eps + p) for p in phases)
        upper = 8 * sum(S5_over_pi(u0 + eps + p) for p in phases)
        assert upper - lower == -F(8, 5)
        print({'a': aexp, 'q=c': q, 'alpha': alpha,
               'literal_phase_count': sum(literal_phases(aexp, alpha).values()),
               'critical_C': 1, 'X': str(X), 'H': 'X^(2/3)', 'Z': 'X-H/2',
               'high_component_difference': str(upper-lower),
               'c_greater_than_H': True,
               'exact_jump_gap': str(gap)})


def main():
    q, z = 5, 2
    for aexp in range(1, 38):
        assert (z*z+1) % q == 0
        if aexp in (19, 37):
            run(aexp, z)
        if aexp < 37:
            z = next(z + j*q for j in range(5) if ((z+j*q)**2+1) % (5*q) == 0)
            q *= 5
    print('PASS: actual isolated high-conductor jumps, not an aggregate counterexample.')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Exact physical-endpoint checks of the effective-conductor Fourier split.

Standard library only. Engine A uses literal primitive Gaussian vectors,
Bezout second rows, inverse integer representations and exact floors.
Engine B uses the full CRT/root interface and finite Mobius-sawtooth sums.
All comparisons use Fraction; there is no truncated numerical Fourier sum.
This validates identities, not the unproved signed high-conductor bound.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt


def bezout(a, b):
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        quot = old_r // r
        old_r, r = r, old_r - quot * r
        old_s, s = s, old_s - quot * s
        old_t, t = t, old_t - quot * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    assert old_r == 1 and a * old_s + b * old_t == 1
    return old_s, old_t


def vectors(q):
    out = []
    for a in range(-isqrt(q), isqrt(q) + 1):
        b2 = q - a * a
        b = isqrt(b2)
        if b * b != b2:
            continue
        for bb in ((b, -b) if b else (0,)):
            if gcd(a, bb) == 1:
                out.append((a, bb))
    return tuple(out)


def literal_rows(q, g, d, alpha):
    P, k = 216 * d, 24 // g
    out = []
    for a, b in vectors(q):
        aa, bb = bezout(a, b)
        c0, d0 = -k * bb, k * aa
        assert a * d0 - b * c0 == k
        r = a * c0 + b * d0
        selected = []
        for t in range(P):
            c, dd = c0 + a * t, d0 + b * t
            if (g * a - dd) % 2 or (g * b + c) % 2:
                continue
            U, V = (g * a - dd) // 2, (g * b + c) // 2
            XX, YY = (g * a + dd) // 2, (g * b - c) // 2
            m = U * U + V * V
            assert XX * XX + YY * YY == m + 24
            if m % 216 == alpha and m * (m + 24) % d == 0:
                selected.append(t)
        out.append((a, b, c0, d0, r, tuple(selected)))
    return tuple(out)


def physical_m(row, g, t):
    a, b, c0, d0, _, _ = row
    c, dd = c0 + a * t, d0 + b * t
    assert (g * a - dd) % 2 == (g * b + c) % 2 == 0
    U, V = (g * a - dd) // 2, (g * b + c) // 2
    XX, YY = (g * a + dd) // 2, (g * b - c) // 2
    m = U * U + V * V
    assert XX * XX + YY * YY == m + 24
    return m, (U, V, XX, YY)


def literal_cumulative(rows, q, d, radius):
    P = 216 * d
    count, atoms, residues = 0, 0, 0
    for _, _, _, _, r, selected in rows:
        lo = -((radius + r) // q)
        hi = (radius - r) // q
        for t0 in selected:
            count += (hi - t0) // P - (lo - 1 - t0) // P
        residues += len(selected)
        selected_set = set(selected)
        for sign in (-1, 1):
            num = sign * radius - r
            if num % q == 0 and (num // q) % P in selected_set:
                atoms += 1
    continuum = F(2 * radius * residues, P * q)
    return count, continuum, atoms


@lru_cache(None)
def roots(n):
    return tuple(z for z in range(n) if (z * z + 1) % n == 0)


@lru_cache(None)
def divisors(n):
    return tuple(a for a in range(1, n + 1) if n % a == 0)


@lru_cache(None)
def mobius(n):
    out, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            out = -out
            if n % p == 0:
                return 0
        p += 1
    return -out if n > 1 else out


def psi0(x):
    x = F(x)
    frac = x - x.numerator // x.denominator
    return frac - F(1, 2) if frac else F(0)


def native_set(e, g, Q, alpha):
    k = 24 // g
    if k % (2**e):
        return ()
    k0, ce = k // (2**e), 2 ** (2 - e)
    out = []
    for u in range(216):
        if e == 0 and (g % 2 != k % 2 or u % 2):
            continue
        if e == 1 and (u + k0 - g) % 2:
            continue
        numerator = u * u + (g * Q - k0) ** 2
        assert numerator % ce == 0
        if numerator // ce * pow(Q, -1, 216) % 216 == alpha:
            out.append(u)
    return tuple(out)


def root_cumulative(q, g, d, alpha, radius):
    e = int(q % 2 == 0)
    Q, k0 = q // (2**e), (24 // g) // (2**e)
    P, L = 216 * d, d * Q
    invL = pow(L, -1, 216)
    native = native_set(e, g, Q, alpha)
    endpoint_u = F(radius, P * q)
    full, split, phase_count, atoms = F(0), F(0), 0, 0
    proper, deflated, powers = False, False, False
    for tau in range(d):
        if (tau * tau - 1) % d:
            continue
        A = k0 + g * Q * tau
        D = gcd(A, L)
        n = L // D
        gamma = (pow(216, -1, n) * (A // D)) % n
        rr = roots(n)
        assert rr and gcd(A // D, n) == 1
        deflated |= D > 1
        powers |= any(n % (p * p) == 0 for p in (5, 13, 17))
        phase_count += len(native) * len(rr)
        for u0 in native:
            for z in rr:
                phase = F(invL * u0, 216) + F(gamma * z, n)
                full -= 8 * psi0(endpoint_u + phase)
                atoms += 4 * int((endpoint_u + phase).denominator == 1)
                atoms += 4 * int((endpoint_u - phase).denominator == 1)
        for c in divisors(n):
            proper |= 1 < c < n
            rc = roots(c)
            subtotal = F(0)
            for u0 in native:
                for z in rc:
                    point = F(n, c) * (endpoint_u + F(invL * u0, 216))
                    point += F(gamma * z, c)
                    subtotal += sum(
                        F(mobius(a), a) * psi0(a * point)
                        for a in divisors(c)
                    )
            split -= 8 * F(c, n) * F(len(rr), len(rc)) * subtotal
    assert full == split, (q, g, d, alpha, radius, full, split)
    continuum = 8 * endpoint_u * phase_count
    return full, split, continuum, atoms, (proper, deflated, powers)


def main():
    cases = (
        (2, 1, 1), (2, 1, 13), (5, 2, 5), (25, 12, 5),
        (26, 1, 65), (65, 4, 5), (125, 4, 13),
        (5, 6, 221), (125, 2, 5),
    )
    checks = windows = positive_atom = negative_atom = 0
    coverage = [False, False, False]
    replay_examples = []
    for q, g, d in cases:
        P = 216 * d
        selected = literal_rows(q, g, d, 73)
        row = next(row for row in selected if row[-1])
        # This makes each half-period window a literal C=1 critical
        # window for X=H^(3/2), with Z in [X/3,X]. The full-period
        # window uses the same fixed C=2. No floating point is needed.
        t0 = row[-1][0] + (q * P * P // 8) * P
        endpoint_data = []
        for shift in (0, P // 2, P):
            m, reps = physical_m(row, g, t0 + shift)
            radius = row[4] + q * (t0 + shift)
            assert radius > 0
            delta = q * (4 * m + 48 - g * g * q) - (24 // g) ** 2
            assert delta == radius * radius
            assert m * (m + 24) % d == 0
            endpoint_data.append((m, radius, reps))
        assert [x[0] % 216 for x in endpoint_data] == [73, 181, 73]
        for alpha in (73, 181):
            rows = literal_rows(q, g, d, alpha)
            cumulatives = []
            for m, radius, reps in endpoint_data:
                number, integral, atom = literal_cumulative(rows, q, d, radius)
                full, split, integral2, atom2, flags = root_cumulative(
                    q, g, d, alpha, radius
                )
                assert integral == integral2
                assert atom == atom2
                assert number - integral == split + F(atom, 2)
                assert (atom > 0) == (m % 216 == alpha)
                for j, flag in enumerate(flags):
                    coverage[j] |= flag
                cumulatives.append((number, integral, split, atom))
                checks += 1
            for lower, upper in ((0, 1), (1, 2), (0, 2)):
                Z, H = endpoint_data[lower][0], endpoint_data[upper][0] - endpoint_data[lower][0]
                assert 0 < H <= Z
                critical_C = 1 if upper - lower == 1 else 2
                # X=(H/C)^(3/2), so H=C X^(2/3) exactly.
                assert critical_C**3 * Z**2 <= H**3 <= 9 * critical_C**3 * Z**2
                lo, hi = cumulatives[lower], cumulatives[upper]
                lhs = (hi[0] - lo[0]) - (hi[1] - lo[1])
                atom_delta = F(hi[3] - lo[3], 2)
                assert lhs == hi[2] - lo[2] + atom_delta
                positive_atom += atom_delta > 0
                negative_atom += atom_delta < 0
                windows += 1
                if q == 26 and g == 1 and lower == 0 and upper == 1:
                    replay_examples.append({
                        'q': q, 'g': g, 'd': d, 'alpha': alpha,
                        'Z': Z, 'H': H, 'C': critical_C,
                        'X_definition': '(H/C)^(3/2)',
                        'X_squared_over_Z_squared': str(F(H**3, critical_C**3 * Z**2)),
                        'lower_representations': endpoint_data[lower][2],
                        'upper_representations': endpoint_data[upper][2],
                        'actual_row_count': hi[0] - lo[0],
                        'continuum': str(hi[1] - lo[1]),
                        'oscillatory_error': str(hi[2] - lo[2]),
                        'endpoint_atom': str(atom_delta),
                    })
    assert all(coverage) and positive_atom and negative_atom
    print('Exact physical cumulative endpoint checks:', checks)
    print('Exact paired windows with upper inclusion/lower exclusion:', windows)
    print('Positive and negative atom differences:', positive_atom, negative_atom)
    print('Proper effective conductors, literal zero-root deflation, shared prime powers:', coverage)
    for example in replay_examples:
        print('Replay:', example)
    print('PASS: exact identities only; no claim of the unproved high-conductor bound.')


if __name__ == '__main__':
    main()

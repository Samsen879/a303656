#!/usr/bin/env python3
"""Exact spline, two-ended spectral projection, and physical-atom controls."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import ceil, comb, factorial, gcd, prod

P, Q = 5, 37
D = P*Q
PERIOD = 108*D
S, T, C, BOTTOM_B = 11, 8, 2, 2
A = S*S + T*T
X0 = F(S*C + T*BOTTOM_B, A)
A0 = A + F(36, A) - 12
PROJECTIONS = ((1, 1), (P, -1), (Q, -1), (D, 1))


def integrated_box_density(t):
    # (positive part)*density of eight uniforms on [-1/2,1/2].
    return sum((-1)**j*comb(8, j)*max(F(0), t + 4 - j)**9
               for j in range(9))/factorial(9)


def convolved_tent(t, width):
    f = integrated_box_density
    return (f(t + width) - 2*f(t) + f(t - width))/width


def profile(t):
    return 2*convolved_tent(t, 16) - convolved_tent(t, 8)


def m(j):
    c, b = C + j*S, BOTTOM_B + j*T
    return A + c*c + b*b - 12


def gate(j, r):
    norm = m(j)
    return norm*(norm + 24) % r == 0


def check_spline():
    for k in range(-48, 49):
        z = F(k, 2)
        p = profile(z)
        assert 0 <= p <= 1 and p == profile(-z)
        if abs(z) <= 4:
            assert p == 1
        if abs(z) >= 20:
            assert p == 0
    assert 0 < profile(F(5)) < 1 and 0 < profile(F(19)) < 1
    print("exact eighth-box spline: original mass, plateau, outer profile and support")


def clean(poly):
    return {k: v for k, v in poly.items() if v}


def add_endpoint(poly, marks, scale, k, F_i, lam, sign):
    if k == 0:
        return
    phi = profile(F(k, PERIOD)/lam)
    if not phi:
        return
    # Store the genuine endpoint difference in Q[zeta], after a common
    # nonzero factor 2*pi*i is removed from the Fourier denominator.
    denominator = X0.denominator
    order = PERIOD*denominator
    positive = k*(X0 + F_i)*denominator
    negative = k*(X0 - F_i)*denominator
    assert positive.denominator == negative.denominator == 1
    weight = sign*scale*phi/k
    for j in marks:
        exponent = k*j*denominator
        poly[(exponent + int(positive)) % order] += weight
        poly[(exponent + int(negative)) % order] -= weight


def check_phase(phase):
    base = [j for j in range(108) if m(j) % 216 == phase]
    marks = {r: [j for j in range(108*r) if m(j) % 216 == phase and gate(j, r)]
             for r in (1, P, Q, D)}
    roots = {p: sum(gate(j, p) for j in range(p)) for p in (P, Q)}
    assert base and roots == {P: 2, Q: 2}  # A=0 at both marked primes.
    for r, classes in marks.items():
        assert len(classes) == len(base)*prod(c for p, c in roots.items() if r % p == 0)

    j0 = marks[D][0] + 10*PERIOD
    j1 = j0 + PERIOD
    F0, F1 = X0 + j0, X0 + j1
    B = A*PERIOD*PERIOD
    R0, R1 = A*F0*F0, A*F1*F1
    Y0, Y1 = A0 + R0, A0 + R1
    lam0, lam1 = F(1, PERIOD) + F0/PERIOD**2, F(1, PERIOD) + F1/PERIOD**2
    assert R0 > Y1 - Y0 and lam1 > lam0
    assert m(j0) == Y0 and m(j1) == Y1
    assert not (Y0 < m(j0) <= Y1) and Y0 < m(j1) <= Y1

    direct, projected = defaultdict(F), defaultdict(F)
    coeff_by_ell = {ell: sign*prod(c for p, c in roots.items() if ell % p == 0)
                    for ell, sign in PROJECTIONS}
    for F_i in (F0, F1):
        means = [F(2*F_i*coeff_by_ell[ell]*len(marks[D//ell]), PERIOD)
                 for ell, _ in PROJECTIONS]
        assert all(means) and sum(means) == 0
    max_k = ceil(20*lam1*PERIOD)
    for k in range(-max_k, max_k + 1):
        mark_coeff = Counter((k*j) % PERIOD for j in marks[D])
        projected_coeff = defaultdict(int)
        for ell, _ in PROJECTIONS:
            if k % ell:
                continue
            for j in marks[D//ell]:
                projected_coeff[(k*j) % PERIOD] += coeff_by_ell[ell]
            add_endpoint(projected, marks[D//ell], coeff_by_ell[ell], k, F1, lam1, 1)
            add_endpoint(projected, marks[D//ell], coeff_by_ell[ell], k, F0, lam0, -1)
        if gcd(k, D) == 1:
            assert clean(projected_coeff) == clean(mark_coeff)
            add_endpoint(direct, marks[D], 1, k, F1, lam1, 1)
            add_endpoint(direct, marks[D], 1, k, F0, lam0, -1)
        else:
            assert not clean(projected_coeff)
    assert clean(direct) == clean(projected) and clean(direct)

    # Verify the displacement comparison with the two literal endpoint
    # scales, on both signs of the physical row and at both exact atoms.
    for j in (j0, j1, -j0, -j1, j0 - 10*PERIOD, j1 + 20*PERIOD):
        for F_i, Y_i, lam in ((F0, Y0, lam0), (F1, Y1, lam1)):
            distance = abs(abs(X0 + j) - F_i)
            assert 1 + abs(m(j) - Y_i)/B <= (1 + lam*distance)**2
    print(f"phase {phase}: both physical atoms, four signed projections, exact zero and full finite spectrum")


if __name__ == "__main__":
    assert S*BOTTOM_B - T*C == 6
    check_spline()
    check_phase(73)
    check_phase(181)
    print("PASS: complete two-sided spectral identity and summable physical displacement geometry")

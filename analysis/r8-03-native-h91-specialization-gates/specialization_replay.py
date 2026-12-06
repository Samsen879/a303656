#!/usr/bin/env python3
"""Exact arithmetic for SPECIALIZATION_THEOREM.md; no third-party dependency.

The infinite norm-group assertions are proved in the accompanying note.
Finite computations here verify only their declared arithmetic inputs.
"""
from fractions import Fraction
from math import isqrt, prod


E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
t0 = 64631324164245514393583497656027420890866667
T0 = 280022543739129545452861894442299335787885807
C = 10079 * 1439 * 90227
k = 1621
CONTENT = k * C * C
D = 10000 * CONTENT
GAMMA = (39480499, 2496966)  # basis (1, sqrt(250))


def pair_mul(x, y, delta, modulus=None):
    a, b = x
    c, d = y
    z = (a*c+delta*b*d, a*d+b*c)
    return z if modulus is None else tuple(w % modulus for w in z)


def pair_power(base, exponent, delta, modulus=None):
    assert exponent >= 0
    result = (1, 0)
    while exponent:
        if exponent & 1:
            result = pair_mul(result, base, delta, modulus)
        base = pair_mul(base, base, delta, modulus)
        exponent >>= 1
    return result


def pell(n, modulus=None):
    return pair_power(GAMMA, n, 250, modulus)


def W(z):
    return 100*z**4 + 36*z*z + 5


def H(s):
    return s**4 + 352*s*s + 48576


def laurent_mul(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i+j] = out.get(i+j, 0) + a*b
    return {i: a for i, a in out.items() if a}


def laurent_add(p, q):
    out = p.copy()
    for i, a in q.items():
        out[i] = out.get(i, 0) + a
    return {i: a for i, a in out.items() if a}


def laurent_power(p, n):
    out = {0: 1}
    for _ in range(n):
        out = laurent_mul(out, p)
    return out


def polynomial_and_field_inputs():
    s = {-1: 1, 1: 1}
    got = laurent_add(laurent_power(s, 4),
                     {i: 352*a for i, a in laurent_power(s, 2).items()})
    got = laurent_add(got, {0: 48576})
    expected = {-4: 1, -2: 356, 0: 49286, 2: 356, 4: 1}
    assert got == expected
    assert pair_power((3, 1), 10, 10) == (39480499, 12484830)
    assert GAMMA[0]**2 - 250*GAMMA[1]**2 == 1
    first, second = 176**2 + 11*40**2, 180**2 + 11*40**2
    assert first == 2**6 * 3 * 11 * 23 == 48576
    assert second == 2**4 * 5**5 == 50000
    assert all(isqrt(v)**2 != v for v in (first, second, first*second))
    assert 64**2 - 11*15**2 == k
    assert C == 1308623625587
    assert D == 27759556811734773777342963490000
    for n in (1, 2, 3, 7):
        x, z = pell(n)
        assert x*x - 250*z*z == 1
        assert H(2*x) == 10000*W(z)
    print('PASS: exact reciprocal Laurent identity and independent octic radical data')


def literal_entire_native_cell():
    n0, step = E + S*t0, S*T0
    # A fixed congruence period proves the assertions for every u >= 0.
    # Reading modulo CONTENT*m before dividing CONTENT retains cancellation.
    modulus = CONTENT * 88
    assert pell(step, modulus) == (1, 0)
    x, z = pell(n0, modulus)
    residue = W(z) % modulus
    quotient, rem = divmod(residue, CONTENT)
    assert rem == 0 and quotient == 9
    assert C % 11 == 3
    assert E > 0 and S > 0 and t0 > 0 and T0 > 0
    for u in (1, 2, 7):
        assert pell(n0+step*u, modulus) == (x, z)
    # Independently read the reciprocal identity at the literal huge exponent.
    large_modulus = 10000 * modulus
    x2, z2 = pell(n0, large_modulus)
    assert (H(2*x2)-10000*W(z2)) % large_modulus == 0
    print('PASS: actual n=E+S(t0+T0*u), every u >= 0, V_n integral and V_n mod 88 = 9')


def actual_scalar_nonnorm_control():
    # Both roots sqrt(10) at p=3 are simple, giving K -> Q_3.
    roots = [r for r in range(3) if (r*r-10) % 3 == 0]
    assert roots == [1, 2] and all((2*r) % 3 for r in roots)
    primitive_zeroes = [(x, y) for x in range(3) for y in range(3)
                        if (x or y) and (x*x-11*y*y) % 3 == 0]
    assert primitive_zeroes == []
    # This finite primitive check is the base of the valuation proof in the note.
    assert 1*1 - 11*0*0 == 1
    print('PASS: 1 is an integral norm; 3 fails the exact 3-adic norm-parity test over K')


def arithmetic_real_quadratic_gate():
    assert 11 not in (10079, 1439, 90227, 1621)
    assert k % 4 == 1 and all(k % d for d in range(2, isqrt(k)+1))
    assert pell(E, 11)[1] == 0 and pell(S, 11) == (1, 0)
    assert CONTENT % 5 and pell(S, 5) == (1, 0)
    assert W(pell(E, 5)[1])*pow(CONTENT, -1, 5) % 5 == 1
    assert CONTENT % 2 == 1 and GAMMA[0] % 2 == 1 and GAMMA[1] % 2 == 0
    # Polynomial equality, checked coefficientwise.
    assert (25*100, 25*36, 25*5) == (50**2, 2*50*9, 9**2+44)
    assert W(0) % 11 == 5
    # Auxiliary wrong-orientation input: a test of the recovery gate only.
    assert all(97 % d for d in range(2, isqrt(97)+1))
    assert 97 % 88 == 9 and 14**2-11*3**2 == 97
    assert 14 > 0 and 14**2 > 11*3**2
    assert (14*(-1)**3) % 11 == (-3) % 11
    assert 10**2-11*3**2 == 1
    assert all(isqrt(1+11*y*y)**2 != 1+11*y*y for y in (1, 2))
    roots97 = {r for r in range(97) if (r*r-11) % 97 == 0}
    assert roots97 == {14*pow(3, -1, 97) % 97, -14*pow(3, -1, 97) % 97}
    for x in range(22):
        for y in range(22):
            if (x+y) % 2:
                xp, yp = 10*x+33*y, 3*x+10*y
                assert (xp*(-1)**yp-x*(-1)**y) % 11 == 0
    print('PASS: literal integer norm sufficient gate and auxiliary 97 orientation control')


def reciprocal_kernel_formula():
    # Verify the integer-denominator formula in the actual quadratic algebra.
    # The proof covers the literal frozen exponents without materializing them.
    for n in (1, 2, 3):
        x, z = pell(n)
        a = (x, 5*z)  # basis (1, sqrt(10))
        ainv = (x, -5*z)
        assert pair_mul(a, ainv, 10) == (1, 0)
        for j in range(4):
            qs = range(4*j+2, 4*j+6)
            den = prod(2*q*x-q*q-1 for q in qs)
            assert den != 0
            for t in (a, ainv):
                numerator = (1, 0)
                for q in qs:
                    left = (q*t[0]-1, q*t[1])
                    right = (t[0]-q, t[1])
                    numerator = pair_mul(numerator, pair_mul(left, right, 10), 10)
                assert numerator == pair_mul(pair_power(t, 4, 10), (den, 0), 10)
    qs = [q for j in range(4) for q in range(4*j+2, 4*j+6)]
    assert len(qs) == len(set(qs))
    assert len({Fraction(q) for q in qs} | {Fraction(1, q) for q in qs}) == 2*len(qs)
    print('PASS: reciprocal kernel formulas, both true conjugate values, ordinary denominators')


if __name__ == '__main__':
    polynomial_and_field_inputs()
    literal_entire_native_cell()
    actual_scalar_nonnorm_control()
    arithmetic_real_quadratic_gate()
    reciprocal_kernel_formula()
    print('SCOPE: no original frozen V_n norm/nonnorm decision; no tenth positive claimed')

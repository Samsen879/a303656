#!/usr/bin/env python3
"""Checks for the single W4-R05-S2 lemma. Python 3.8+, standard library."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd
from runpy import run_path
import sys


def coeffs(s):
    a, b = 1, 0
    for _ in range(s):
        a, b = a - 2*b, a + b
    return a, b


def labels(s, eps):
    N = 3**(s+1)
    A, B = coeffs(s)
    C, D = A-2*B, A+B
    r = -eps*C*pow(D, -1, N) % N
    first = -eps*A*pow(B, -1, N) % N
    second = 2*eps*B*pow(A, -1, N) % N
    return r, first, second


def digit_controls():
    # Independent digit lifting. No prime moduli, integer factors or sieves.
    for eps in (-1, 1):
        previous = -eps % 3
        power = 3
        for s in range(1,129):
            lifts = [previous+j*power for j in range(3)]
            by_error = {((d*d+2)//power) % 3:d for d in lifts}
            r, d1, d2 = labels(s,eps)
            assert by_error == {0:r,1:d1,2:d2}
            # Check the two coefficients in the quotient by Phi_(3*power)(X).
            # The constant monomials agree after using X^(3*power)=1.
            assert (d1+d2-2*r) % (3*power) == 0
            remainder = {}
            for exponent in (r,d1,d2):
                if exponent < 2*power:
                    remainder[exponent] = remainder.get(exponent,0)+1
                else:
                    for t in (exponent-2*power, exponent-power):
                        remainder[t] = remainder.get(t,0)-1
            assert all(value == 0 for value in remainder.values())
            previous, power = r, 3*power
    print("digit lifts: 256 oriented levels 1..128, 768 lifts, both polynomial coefficients")


def scalar_cell(k, s, eps, b, c):
    """Return D and its two labelled factors for one actual cell."""
    if not (1 <= s < k and eps in (-1,1) and (b,c) in ((9,25),(-3,5),(-3,-5))):
        raise ValueError("expected one native or signed interior cell")
    H = 3**k
    scale = 3**(k-s-1)
    r, d1, _ = labels(s, eps)
    unit = b**(H//3)
    F = unit*unit + unit + 1
    x, y = pow(b, scale, F), pow(c, scale, F)
    z = pow(x, r, F)
    D = gcd(F, (y*y+y*z+z*z) % F)
    # Mod D every surviving prime power belongs to a unique linear factor.
    E1 = gcd(D, y-pow(x, d1, D))
    return D, E1, D//E1


def projected_cell(k, s, eps, b, c, modulus):
    """Intersect the integer formula with a supplied modulus. Works for test bases too."""
    H = 3**k
    scale = 3**(k-s-1)
    u = pow(b, H//3, modulus)
    F = u*u+u+1
    x, y = pow(b, scale, modulus), pow(c, scale, modulus)
    r, d1, d2 = labels(s, eps)
    z = pow(x, r, modulus)
    D = gcd(modulus, gcd(F, y*y+y*z+z*z))
    E1 = gcd(modulus, gcd(F, y-pow(x, d1, modulus)))
    E2 = gcd(modulus, gcd(F, y-pow(x, d2, modulus)))
    return D, E1, E2


def word(bases, exponents, modulus):
    a, b = bases
    x, y = exponents
    return pow(a, x, modulus) * pow(b, y, modulus) % modulus


def primitive_cube(x, p, modulus):
    return pow(x, 3, modulus) == 1 and x % p != 1


def axes(u, v, p, modulus):
    return ((u == 1 and primitive_cube(v, p, modulus)) or
            (v == 1 and primitive_cube(u, p, modulus)))


def merged_test(u, v, theta, modulus):
    z = u * pow(v, theta, modulus) % modulus
    return ((z*z+z+1) % modulus == 0 and
            (u-1)*(v-1) % modulus == 0)


def half_difference(bases, exponents):
    # The two absolute bases have disjoint prime supports, so the fraction is reduced.
    numerator, denominator = 1, 1
    for base, power in zip(bases, exponents):
        if power < 0:
            denominator *= abs(base)**(-power)
            if base < 0 and power % 2:
                numerator = -numerator
        else:
            numerator *= base**power
    return abs(numerator-denominator)//2


def homogeneous_value(bases, exponents, modulus):
    """num^2+num*den+den^2 modulo modulus, avoiding modular division."""
    numerator, denominator = 1, 1
    for b, power in zip(bases, exponents):
        if b < 0 and power % 2:
            numerator = -numerator
        factor = pow(abs(b), abs(power), modulus)
        if power < 0:
            denominator = denominator * factor % modulus
        else:
            numerator = numerator * factor % modulus
    return (numerator**2 + numerator*denominator + denominator**2) % modulus


def short_cell(k, s, eps, b, c, theta=1):
    """Exact short-lattice evaluator for D and both digits, without trial division."""
    if not (1 <= s < k and eps in (-1,1) and theta in (-1,1) and
            (b,c) in ((9,25),(-3,5),(-3,-5))):
        raise ValueError("not an oriented interior cell")
    A, B = coeffs(s)
    scale = 3**(k-s-1)
    g = (scale*A, scale*eps*B)
    tg = (-2*g[1], g[0])
    bases = (b,c)
    half_u = half_difference(bases, g)
    W = half_u * half_difference(bases, tg)
    if W == 1:
        return 1, 1, 1
    mixed = (g[0]+theta*tg[0], g[1]+theta*tg[1])
    D = gcd(W, homogeneous_value(bases, mixed, W))
    E1 = gcd(D, half_u)
    return D, E1, D//E1


def character5(n):
    return (0, 1, -1, -1, 1)[n % 5]


def local_controls():
    # Arbitrary units, independent of the native bases 3 and 5.
    for p in (7, 13):
        modulus = p*p
        units = [u for u in range(1, modulus) if u % p]
        for theta in (-1, 1):
            n_hits = 0
            for u, v in product(units, repeat=2):
                expected = axes(u, v, p, modulus)
                assert merged_test(u, v, theta, modulus) == expected
                n_hits += expected
            assert n_hits == 4
            print(f"abstract mod {modulus}: theta={theta:+d}, {len(units)**2} pairs, {n_hits} hits")


def abstract_conductor_control():
    """All formal base pairs in one cyclic group; no field-prime enumeration."""
    N, H, k = 540, 27, 3
    cubes = {N//3, 2*N//3}
    neg = N//2
    primitive = {z for z in range(N) if N//gcd(z, N) == H}
    exact = {}
    counts = []
    for kappa in (-1, 1):
        # Work with the signed bases' exponents. Their squares undo the signs.
        for u in primitive:
            for v in primitive:
                d = (v//(N//H))*pow(u//(N//H), -1, H) % H
                depth = 0
                while depth < k and (d*d+2) % (3**(depth+1)) == 0:
                    depth += 1
                if 1 <= depth < k:
                    eps = -1 if d % 3 == 1 else 1
                    exact[(u, v, kappa)] = (depth, eps)
        for depth in (1, 2):
            A, B = coeffs(depth)
            scale = 3**(k-depth-1)
            for eps in (-1, 1):
                # Express each independent formal base 3,5 through its signed base.
                r, d1, d2 = labels(depth, eps)
                multiplicities = 0
                for a in range(N):
                    u = (a+neg) % N
                    first_u = scale*A*u
                    second_u = -2*scale*eps*B*u
                    for b in range(N):
                        v = (b + (neg if kappa == -1 else 0)) % N
                        first = (first_u + scale*eps*B*v) % N
                        second = (second_u + scale*A*v) % N
                        have_axis = first == 0 or second == 0
                        expected = exact.get((u,v,kappa)) == (depth, eps)
                        assert (have_axis and (first+second) % N in cubes) == expected
                        assert (have_axis and (first-second) % N in cubes) == expected
                        # The scalar gcd translated into formal group exponents.
                        pin1 = u in primitive and (scale*(v-u*d1)) % N == 0
                        pin2 = u in primitive and (scale*(v-u*d2)) % N == 0
                        continuing = (scale*(v-u*r)) % N
                        assert (pin1 or pin2) == expected
                        assert (u in primitive and continuing in cubes) == expected
                        if expected:
                            assert (first == 0, second == 0) == (pin1, pin2)
                        multiplicities += expected
                counts.append(multiplicities)
    assert counts == [108,108,36,36]*2
    print(f"formal C_540: 291600 ordered base pairs, signed cell counts={counts}")


def prescribed_lift_control():
    # Constructed units at one fixed modulus. Neither input is asserted to be 3 or 5.
    p, H = 19, 9
    q3 = p**3
    xi = pow(4, p*p, q3)
    assert pow(xi, H, q3) == 1 and pow(xi, H//3, p) != 1
    comparisons, positives = 0, 0
    for d in (1, 7):
        for depth_of_lift in (1, 2, 3):
            for intended in (-1, 1):
                base1 = -xi
                base2 = intended * pow(xi, d, q3) * (1+p**depth_of_lift)
                for e in (1, 2, 3):
                    modulus = p**e
                    for kappa in (-1, 1):
                        signed = (-base1, kappa*base2)
                        u = word(signed, (1,-1), modulus)
                        v = word(signed, (2,1), modulus)
                        X, Y = u*u % modulus, v*v % modulus
                        old = axes(X, Y, p, modulus)
                        scalar = all(pow(base, H, modulus) == 1 for base in signed)
                        expected = intended == kappa and e <= depth_of_lift
                        assert (old and scalar) == expected
                        D, E1, E2 = projected_cell(2, 1, -1, *signed, modulus)
                        clipped = p**min(e, depth_of_lift) if intended == kappa else 1
                        assert D == clipped == E1*E2 and gcd(E1,E2) == 1
                        assert (E1 if d == 1 else E2) == clipped
                        if old:
                            digit = ((d*d+2)//3) % 3
                            assert (X == 1, Y == 1) == (digit == 1, digit == 2)
                        for theta in (-1, 1):
                            assert merged_test(u, v, theta, modulus) == expected
                            comparisons += 1
                            positives += expected
    assert (comparisons, positives) == (144, 48)
    print("constructed mod 19^e: 144 signed comparisons, 48 hits, e=1,2,3")


def rectangle_projection(u, v, b, c, modulus):
    """R04 two-basis gcd, intersected with this finite modulus."""
    A, B = coeffs(abs(u-v))
    scale = 3**min(u,v)
    g = (scale*A, scale*B if u >= v else -scale*B)
    tg = (-2*g[1], g[0])
    return gcd(modulus, gcd(word((b,c),g,modulus)-1, word((b,c),tg,modulus)-1))


def rectangle_corner(k, s, eps, b, c, modulus):
    u, v = (k, k-s) if eps == 1 else (k-s, k)
    def at(a, h):
        return rectangle_projection(a, h, b, c, modulus)
    numerator = at(u,v)*at(u-1,v-1)
    denominator = at(u-1,v)*at(u,v-1)
    assert numerator % denominator == 0
    return numerator//denominator


def complete_square_control():
    # Fixed abstract input ring, with arbitrary bases. q is not an output.
    p, modulus = 19, 19**2
    units = [a for a in range(1, modulus) if a % p]
    for eps in (-1, 1):
        r, d1, d2 = labels(1, eps)
        counts = {1:0, p:0, modulus:0}
        for b in units:
            F = (pow(b,6,modulus) + pow(b,3,modulus) + 1) % modulus
            z, w1, w2 = (pow(b,d,modulus) for d in (r,d1,d2))
            for c in units:
                D = gcd(modulus,gcd(F,c*c+c*z+z*z))
                E1 = gcd(modulus,gcd(F,c-w1))
                E2 = gcd(modulus,gcd(F,c-w2))
                assert E1*E2 == D and gcd(E1,E2) == 1
                assert rectangle_corner(2,1,eps,b,c,modulus) == D
                counts[D] += 1
        assert counts == {1:112632, 19:4320, 361:12}
        print(f"arbitrary bases mod 361: eps={eps:+d}, 116964 pairs, D counts={counts}")


def composite_control():
    # Explicit CRT data testing two different digits and repeated prime factors.
    # The synthetic bases b,c are not the native inputs (9,25) or (-3,+/-5).
    q1, q2 = 19**3, 37**2
    modulus = q1*q2
    x1, x2 = pow(4,19**2,q1), pow(2,4*37,q2)
    assert pow(x1,9,q1) == 1 and pow(x1,3,19) != 1
    assert pow(x2,9,q2) == 1 and pow(x2,3,37) != 1
    def join(a,b):
        return a + q1*((b-a)*pow(q1,-1,q2) % q2)
    b = join(x1,x2)
    y1 = pow(x1,1,q1)*(1+19**2) % q1
    labels_used = (7,4)  # second error digit, then the continuing digit
    expected = [(19**2*37**2,19**2,37**2), (19**2,19**2,1)]
    observed = []
    for d in labels_used:
        c = join(y1,pow(x2,d,q2))
        D, E1, E2 = projected_cell(2,1,-1,b,c,modulus)
        assert rectangle_corner(2,1,-1,b,c,modulus) == D
        assert D == E1*E2 and gcd(E1,E2) == 1
        observed.append((D,E1,E2))
    assert observed == expected
    print(f"prescribed CRT mod 19^3*37^2: (D,E1,E2)={observed}")


def native_control(p, k, d, exact_s, exact_sign):
    H = 3**k
    # Any prime dividing p has ord(9)=H, so each is at least H+1.
    assert pow(9, H, p) == 1 and gcd(pow(9, H//3, p)-1, p) == 1
    assert (H+1)**2 > p and p > 5 and p % 4 == 3
    assert 0 <= d < H and d % 3 and pow(9, d, p) == 25 % p
    assert (d*d+2) % (3**exact_s) == 0
    assert (d*d+2) % (3**(exact_s+1)) != 0
    assert p == 1+2*H       # These frozen controls are outside (10c).
    sign5 = character5(p)
    assert pow(3,H,p) == p-1 and pow(5,H,p) == sign5 % p
    hits = []
    for s in range(1, k):
        A, B = coeffs(s)
        assert A*A+2*B*B == 3**s
        assert A % 3 == B % 3 != 0
        scale = 3**(k-s-1)
        for eps in (-1, 1):
            g = (scale*A, scale*eps*B)
            tg = (-2*g[1], g[0])
            X = word((9,25), g, p)
            Y = word((9,25), tg, p)
            old = axes(X, Y, p, p)
            D0, I1, I2 = projected_cell(k, s, eps, 9, 25, p)
            assert D0 == rectangle_corner(k,s,eps,9,25,p)
            assert D0 == (p if old else 1) and D0 == I1*I2
            if old:
                modulus_d = 3**(s+1)
                du = (-eps*A*pow(B, -1, modulus_d)) % modulus_d
                dv = (2*eps*B*pow(A, -1, modulus_d)) % modulus_d
                assert (X == 1, Y == 1) == (d % modulus_d == du, d % modulus_d == dv)
                digit = ((d*d+2)//(3**s)) % 3
                assert (X == 1, Y == 1) == (digit == 1, digit == 2)
            for kappa in (-1, 1):
                u = word((-3, kappa*5), g, p)
                v = word((-3, kappa*5), tg, p)
                assert (u*u % p, v*v % p) == (X, Y)
                D, E1, E2 = projected_cell(k, s, eps, -3, kappa*5, p)
                assert D == (D0 if kappa == sign5 else 1)
                assert (E1, E2) == ((I1,I2) if kappa == sign5 else (1,1))
                assert E1 == (p if D == p and X == 1 else 1)
                assert E2 == (p if D == p and Y == 1 else 1)
                for theta in (-1, 1):
                    actual = merged_test(u, v, theta, p)
                    assert actual == (old and kappa == sign5)
                    if actual:
                        hits.append((s, eps, kappa, theta, u, v))
    assert [(s,e,c,t) for s,e,c,t,u,v in hits] == [
        (exact_s,exact_sign,sign5,-1), (exact_s,exact_sign,sign5,1)]
    # p itself is a certified subfactor, not the unknown entire signed component.
    a1 = proper_divisor_bound(p, H, 1, sign5)
    a5 = proper_divisor_bound(p, H, 5, sign5)
    assert a1 == -1 and a5 == (None if sign5 == -1 else -1)
    print(f"native p={p}, k={k}, m=1, cells={2*(k-1)}, hits={hits}")


def residue_set(kappa):
    return {0, 4, 5, 9} if kappa == 1 else {0, 1, 3, 4}


def proper_divisor_bound(D, H, a, kappa):
    """Upper bound on Q for a proper divisor; None excludes all such divisors.

    The caller must supply a signed component or a certified divisor of it.
    Its integer shape alone does not establish that precondition.
    """
    if not (H > 0 and gcd(H, 10) == 1 and a > 0 and a % 2 and
            D > 0 and (D-1) % (2*H) == 0 and kappa in (-1, 1)):
        raise ValueError("invalid input shape")
    if D == 1:
        return None
    M = (D-1)//(2*H)
    generic = cofactor_bound_value(M,H,a,kappa)
    if generic is None or kappa < 0 or a % 5 == 0:
        return generic
    # Q=5, with odd a coprime to 5, is possible only for a power of 3.
    stripped = a
    while stripped % 3 == 0:
        stripped //= 3
    unit = positive_unit_bound(M,H,a)
    return min(generic,max(5,unit) if stripped == 1 else unit)


def positive_unit_bound(M, H, a):
    """Additional upper bound for kappa=+1, 5 not dividing a, and Q != 5."""
    first = 1 + (M-a-1) % (2*a)
    j = ((-M-pow(H,-1,5)-first)*pow(2*a,-1,5)) % 5
    delta = first+2*a*j
    return (M-delta)//(a*(1+2*H*delta))


def cofactor_bound_value(M, H, a, kappa):
    """Pure integer formula (8), without any claim about native divisors."""
    first = 1 + (M-a-1) % (2*a)
    allowed = residue_set(kappa)
    for j in range(5):
        delta = first + 2*a*j
        if H*delta % 10 in allowed:
            return (M-delta)//(a*(1+2*H*delta))
    return None


def floor_dyadic(x, bits):
    unit = 1 << bits
    return Fraction((x.numerator*unit)//x.denominator, unit)


def ceil_dyadic(x, bits):
    return -floor_dyadic(-x, bits)


@lru_cache(maxsize=32)
def log_unit(t, terms):
    """Rational bounds for log(t), 1 <= t <= 2."""
    t = Fraction(t)
    if not (1 <= t <= 2 and isinstance(terms,int) and terms >= 1):
        raise ValueError("invalid reduced logarithm input")
    v = (t-1)/(t+1)
    step = v*v
    power = v
    total = Fraction(0)
    for j in range(terms):
        total += 2*power/(2*j+1)
        power *= step
    return total, total + 2*power/((2*terms+1)*(1-step))


def log_interval(x, bits):
    """Outward dyadic enclosure, x a rational at least 1."""
    x = Fraction(x)
    if x < 1 or bits < 2:
        raise ValueError("log enclosure needs x >= 1 and bits >= 2")
    n, d = x.numerator, x.denominator
    exponent = n.bit_length()-d.bit_length()
    if n < (d << exponent):
        exponent -= 1
    unit = Fraction(n, d << exponent)
    terms = 1 + bits//3
    lo2, hi2 = log_unit(Fraction(2), terms)
    lo = exponent*lo2 + log_unit(floor_dyadic(unit,bits), terms)[0]
    hi = exponent*hi2 + log_unit(ceil_dyadic(unit,bits), terms)[1]
    return floor_dyadic(lo,bits), ceil_dyadic(hi,bits)


def weight_denominator_interval(x, bits):
    lo, hi = log_interval(x,bits)
    s_lo, s_hi = 1+lo, 1+hi
    t_lo = 1+log_interval(s_lo,bits)[0]
    t_hi = 1+log_interval(s_hi,bits)[1]
    return s_lo*t_lo**2, s_hi*t_hi**2


def cutoff_comparison(k, a, phi_a, B, bits=48):
    """Compare (7) at a certified upper bound B. phi_a is a supplied exact totient."""
    if (any(type(v) is not int for v in (k,a,phi_a,bits)) or bits < 2 or
            (B is not None and type(B) is not int) or
            k < 2 or a < 1 or a % 2 == 0 or not 1 <= phi_a <= a):
        raise ValueError("invalid k, a or supplied totient")
    if B is None or B < 3:
        return "excluded"
    H = 3**k
    factor = 100*(2304*Fraction(a,phi_a)**2+160)*B*k*a
    k_lo, k_hi = weight_denominator_interval(k,bits)
    a_lo, a_hi = weight_denominator_interval(a,bits)
    lo, hi = log_interval(B,bits)
    if factor*k_hi*a_hi <= H*(1+lo)**2:
        return "excluded"
    if factor*k_lo*a_lo > H*(1+hi)**2:
        return "bound does not exclude"
    return "intervals overlap"


def comparison_controls():
    # Only the inequality in integer variable B. Neither B is taken from a prime.
    tests = [(16,1,1,3), (17,1,1,3)]
    status = [cutoff_comparison(*args) for args in tests]
    assert status == ["bound does not exclude", "excluded"]
    for k,a,phi_a,B in tests:
        for n in (8, 16, 32):
            b_lo, b_hi = log_interval(B,n)
            c_lo, c_hi = log_interval(B,2*n)
            assert b_lo <= c_lo <= c_hi <= b_hi
    nontrivial_a = [cutoff_comparison(k,5,4,5) for k in (20,21)]
    assert nontrivial_a == ["bound does not exclude", "excluded"]
    assert log_interval(1,32) == (0,0)
    assert cutoff_comparison(16,1,1,3,bits=2) == "intervals overlap"
    print(f"strict (10c): a=1,B=3,k=16,17 => {status}; 2-bit overlap retained")
    print(f"strict (10c): a=5,phi=4,B=5,k=20,21 => {nontrivial_a}")


def residue_controls():
    # A finite residue-ring identity. This does not evaluate any new native prime.
    for kappa in (-1, 1):
        allowed = residue_set(kappa)
        assert {r for r in range(10)
                if character5(1+2*r) == kappa**r} == allowed
        # Normalized multiplication for factors 1+2r modulo 20.
        assert all((r+t+2*r*t) % 10 in allowed
                   for r, t in product(allowed, repeat=2))
        for initial in range(10):
            for step in (0, 2, 4, 6, 8):
                screened = [j for j in range(5)
                            if (initial+j*step) % 10 in allowed]
                assert screened == [j for j in range(5)
                                    if (initial+(j+5)*step) % 10 in allowed]
    print("mod 10: both 4-class tables, multiplication and all 100 progression periods")
    count, unit_count = 0, 0
    for k, a, kappa in product(range(2,6), (1,3,5,7,9), (-1,1)):
        H = 3**k
        for base_M in range(1,10*a+1):
            for M in (base_M, base_M+1000*a*H):
                # Compare the integer maximum over two periods of c > 0.
                # Neither M nor c is certified as arising from an actual prime.
                values = [(M-c)//(a*(1+2*H*c)) for c in range(1,20*a+1)
                          if (M-c-a) % (2*a) == 0 and (H*c) % 10 in residue_set(kappa)]
                assert cofactor_bound_value(M,H,a,kappa) == max(values, default=None)
                if kappa == 1 and a % 5 and character5(1+2*H*M) == 1:
                    unit_values = [(M-c)//(a*(1+2*H*c)) for c in range(1,20*a+1)
                                   if (M-c-a) % (2*a) == 0 and (M-c) % 5 and
                                   character5(1+2*H*c) == 1]
                    assert positive_unit_bound(M,H,a) == max(unit_values)
                    unit_count += 1
                count += 1
    assert count == 4000
    assert unit_count == 640
    print("proper-divisor bound: 4000 generic and 640 positive-unit maxima, no primality tests")
    count = 0
    for h,a,M,c in product(range(1,5),range(1,5),range(5),range(5)):
        D, divisor = (1+2*h*M) % 5, (1+2*h*c) % 5
        if character5(D) != 1 or character5(divisor) != 1:
            continue
        formal_p = D*pow(divisor,-1,5) % 5
        q_class = (formal_p-1)*pow(2*h*a,-1,5) % 5
        assert (q_class != 0) == ((c+M+pow(h,-1,5)) % 5 == 0)
        count += 1
    assert count == 64
    print("positive character with 5 not dividing a: 64 residue cases for Q != 5")


if __name__ == "__main__":
    # Tiny arithmetic unit test: U=15, V=-5/9, W=49. No factor search.
    assert half_difference((-3,-5), (1,1)) == 7
    assert half_difference((-3,-5), (-2,1)) == 7
    assert gcd(49,559) == gcd(49,703) == 1
    assert short_cell(2,1,1,-3,-5,1) == short_cell(2,1,1,-3,-5,-1) == (1,1,1)
    assert scalar_cell(2,1,1,-3,-5) == (1,1,1)
    assert short_cell(2,1,1,9,25) == scalar_cell(2,1,1,9,25)
    digit_controls()
    local_controls()
    residue_controls()
    comparison_controls()
    abstract_conductor_control()
    prescribed_lift_control()
    complete_square_control()
    composite_control()
    native_control(86093443, 16, 24212572, 1, -1)
    native_control(411782264189299, 30, 84686327651192, 2, 1)
    if len(sys.argv) == 2:
        reference = run_path(sys.argv[1])
        for p,k in [(86093443,16), (411782264189299,30)]:
            assert reference["is_inert"](p)
            assert reference["periods"](p) == (3**k,3**k)
        print("fibrekit: two supplied inertness and period pairs agree")
    elif len(sys.argv) != 1:
        raise SystemExit("usage: python3 -I W4-R05-S2-verify.py [fibrekit.py]")
    print("PASS")

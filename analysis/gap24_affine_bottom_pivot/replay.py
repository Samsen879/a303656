#!/usr/bin/env python3
"""Exact affine counting and native natural-frequency bottom-pivot controls."""
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, prod

P, Q = 13, 17
D, V = P*Q, P**2
X, H, W = V**96, V**64, V**16


def log_unit_interval(x):
    """Bound log(x) for 1 <= x <= 2 using the positive atanh series."""
    assert 1 <= x <= 2
    t = (x - 1)/(x + 1)
    terms = 14
    lower = 2*sum(t**(2*j + 1)/(2*j + 1) for j in range(terms))
    upper = lower + 2*t**(2*terms + 1)/((2*terms + 1)*(1 - t*t))
    return lower, upper


def log_bounds(x):
    x = F(x)
    assert x >= 1
    exponent = 0
    while x > 2:
        x /= 2
        exponent += 1
    lo2, hi2 = log_unit_interval(F(2))
    lo, hi = log_unit_interval(x)
    # Round outward before taking another logarithm.
    denominator = 2**40
    lower = F(floor(denominator*(lo + exponent*lo2)), denominator)
    upper = F(ceil(denominator*(hi + exponent*hi2)), denominator)
    return lower, upper


def sqrt_bounds(x):
    denominator = 2**55
    root = isqrt(x.numerator*denominator**2//x.denominator)
    lo, hi = F(root, denominator), F(root + 1, denominator)
    assert lo**2 <= x < hi**2
    return lo, hi


def crt_pair(a, p, b, q):
    return a + p*((b - a)*pow(p, -1, q) % q)


def crt_three(a, b, c):
    return crt_pair(a, 216, crt_pair(b, P, c, Q), D)


def residue_seed(prime, offset, shared):
    for M in range(prime):
        for c in range(prime):
            if ((c + 3) % prime == 0) != shared:
                continue
            b = 2*c + 6
            s, t = M*c + 1, M*b + 2
            if (s*s + t*t + c*c + b*b - 12 + offset) % prime == 0:
                return M, c
    raise AssertionError("missing native seed")


def native_bottom_row(phase, shared):
    phase_c = 40 if phase == 73 else 14
    offset_p, offset_q = (0, 24) if phase == 73 else (24, 0)
    M_p, c_p = residue_seed(P, offset_p, shared % P == 0)
    M_q, c_q = residue_seed(Q, offset_q, shared % Q == 0)
    m_class = crt_three(3, M_p, M_q)
    M = W//64
    M -= (M - m_class) % (216*D)
    c_class = crt_three(phase_c, c_p, c_q)
    c = isqrt(X//10)//M
    c -= (c - c_class) % (216*D)
    b = 2*c + 6
    s, t = M*c + 1, M*b + 2
    A = s*s + t*t
    m = A + c*c + b*b - 12
    assert gcd(s, t) == 1 and gcd(c, b) == 2
    assert s*b - t*c == 6 and m % 216 == phase
    assert (m + offset_p) % P == (m + offset_q) % Q == 0
    return s, t, c, b


def check_natural_frequency(phase, shared, g_lo):
    s, t, c, b = native_bottom_row(phase, shared)
    A = s*s + t*t
    x = F(s*c + t*b, A)
    a0 = A + F(36, A) - 12
    R0 = A*x*x/4
    Z = a0 + R0
    assert F(X, 3) < Z < X and R0 > 16*H
    assert A > (Z + 12)/2  # The large-norm branch.
    w = x/2              # Lower radius F0 equals x/2.
    assert w**18*X < 1 and (w*X)**2 >= A*R0
    assert (R0 + H)/A < (3*x/4)**2
    atom = A + c*c + b*b - 12
    assert atom == a0 + A*x*x and atom - Z > 8*H
    assert int(A*x*x <= atom - a0) - int(A*x*x <= atom - H - a0) == 1
    assert int(A*x*x <= atom + H - a0) - int(A*x*x <= atom - a0) == 0

    def gate(j, r):
        bottom_c, bottom_b = (c + j*s) % r, (b + j*t) % r
        residue = (A + bottom_c**2 + bottom_b**2 - 12) % r
        return residue*(residue + 24) % r == 0

    projected_pivot, u = b//2, c//2
    assert gcd(projected_pivot, D) == shared
    assert projected_pivot*s - u*t == 3
    for r, mu in ((1, 1), (P, -1), (Q, -1), (D, 1)):
        omitted = D//r
        xi = ceil(F(5*W, 4)) + F(1, 108*r)
        assert W < xi < 2*W
        assert 16*g_lo**2*A*R0/H**2 > xi**2
        for sign in (-1, 1):
            numerator = sign*108*D*xi
            assert numerator.denominator == 1
            assert gcd(numerator.numerator, D) == omitted
            signs = [value for ell, value in ((1, 1), (P, -1), (Q, -1), (D, 1))
                     if numerator.numerator % ell == 0]
            assert sum(signs) == (omitted == 1)
        original_hits = sum(gate(108*r*j, D) for j in range(omitted))
        omitted_mass = prod(F(sum(gate(j, p) for j in range(p)), p)
                            for p in (P, Q) if omitted % p == 0)
        assert original_hits > 0 and F(mu*original_hits, 108*D) == F(mu, 108*r)*omitted_mass

        d = gcd(projected_pivot, r)
        e = r//d
        modulus = d*projected_pivot
        z_star, t0 = t % e, s % d
        inverse = pow(e, -1, modulus)*(
            (projected_pivot*t0 - 3)*pow(u, -1, modulus) - z_star
        )
        assert ((t - z_star)//e - inverse) % modulus == 0
    return s, t, c, b, Z


def check_shared_digit(s, t, c, b, Z, phase, p):
    q = D//p
    pivot, u = b//2, c//2
    assert pivot % p == 0
    m = s*s + t*t + c*c + b*b - 12
    for j in range(1, p):
        # Move along the primitive bottom, preserving both the phase
        # and the other prime gate. A negative move stays below Z.
        step = -108*q*j
        s1, t1 = s + step*u, t + step*pivot
        m1 = s1*s1 + t1*t1 + c*c + b*b - 12
        if m1*(m1 + 24) % p:
            assert s1*b - t1*c == 6 and gcd(s1, t1) == 1
            assert s1 > 0 and t1 > 0 and m1 < m
            assert s1*s1 + t1*t1 + F(36, s1*s1 + t1*t1) - 12 <= Z - H
            assert m1 % 216 == m % 216 == phase
            assert m1*(m1 + 24) % q == 0
            assert (t1 - t) % pivot == 0 and (t1 - t) % (p*pivot) != 0
            return
    raise AssertionError("lost shared digit should admit a false mark")


def z_bounds(y, eta, area, sign):
    small, large = sqrt_bounds((1 + y*y)*area - eta*eta)
    if sign < 0:
        small, large = -large, -small
    return ((-y*eta + small)/(1 + y*y), (-y*eta + large)/(1 + y*y))


def count_affine_classes(Q0, u, n, interval):
    left, right = interval
    base = -n*pow(u, -1, Q0) % Q0
    start = (n + u*base)//Q0
    count = 0
    for j in range(D):
        z, companion = base + Q0*j, start + u*j
        m = z*z + companion*companion + 4*(Q0*Q0 + u*u) - 12
        if m*(m + 24) % D:
            continue
        shared = gcd(D, Q0)
        unshared = D//shared
        mark = z % unshared
        modulus = shared*Q0
        inv = (Q0*(companion % shared) - n)*pow(u, -1, modulus)
        res = pow(unshared, -1, modulus)*(inv - mark) % modulus
        lo = (left - mark)/unshared
        hi = (right - mark)/unshared
        count += floor((hi - res)/modulus) - ceil((lo - res)/modulus) + 1
    return count


def brute_affine(Q0, u, n, interval):
    left, right = interval
    hits = 0
    for z in range(ceil(left), floor(right) + 1):
        if (n + u*z) % Q0:
            continue
        t = (n + u*z)//Q0
        m = z*z + t*t + 4*(Q0*Q0 + u*u) - 12
        hits += m*(m + 24) % D == 0
    return hits


def affine_control():
    area_lo, area_hi = 1600, 1681
    K, n = 8, 3
    step = F(2, K)
    # The second derivative in the two toy strips is below 400.
    padding = 400*step**2/8
    all_hits = 0
    for Q0 in (13, 17, 221):
        eta = F(n, Q0)
        for u in range(-Q0, Q0 + 1):
            if gcd(u, Q0) != 1:
                continue
            y = F(u, Q0)
            left_y = -1 + min(K - 1, floor((y + 1)/step))*step
            right_y = left_y + step
            f = (y - left_y)/step
            for sign in (-1, 1):
                low_a, high_a = (area_lo, area_hi) if sign > 0 else (area_hi, area_lo)
                low = (1 - f)*z_bounds(left_y, eta, low_a, sign)[0]
                low += f*z_bounds(right_y, eta, low_a, sign)[0]
                high = (1 - f)*z_bounds(left_y, eta, high_a, sign)[1]
                high += f*z_bounds(right_y, eta, high_a, sign)[1]
                interval = (low - padding, high + padding)
                assert interval[0] < interval[1]
                hits = brute_affine(Q0, u, n, interval)
                assert hits == count_affine_classes(Q0, u, n, interval)
                all_hits += hits
                for z in range(-41, 42):
                    if sign*z <= 0:
                        continue
                    scaled_norm = Q0**2*z*z + (u*z + n)**2
                    if Q0**2*area_lo <= scaled_norm <= Q0**2*area_hi:
                        assert interval[0] <= z <= interval[1]
    assert all_hits > 0
    print("affine check: closed curved strip enlarged by secants, inverse-class count matches brute force")


def main():
    v_lo, _ = log_bounds(V)
    g_lo, _ = log_bounds(96*v_lo)
    affine_control()
    for phase in (73, 181):
        for shared in (1, P, Q, D):
            s, t, c, b, Z = check_natural_frequency(phase, shared, g_lo)
            for p in (P, Q):
                if shared % p == 0:
                    check_shared_digit(s, t, c, b, Z, phase, p)
        print(f"phase {phase}: genuine X^(1/6) harmonics, all shared-bottom strata, false coarse marks and both atoms")
    assert F(2, 3) - (F(23, 36) + F(2, 87)) == F(5, 1044)
    print("PASS: natural lower band, affine closed intervals, shared digits and conductor exponent budget")


if __name__ == "__main__":
    main()

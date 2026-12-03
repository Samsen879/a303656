#!/usr/bin/env python3
"""Independent exact controls for R9-04 Gaussian positive-line descent.

No code is imported from R8 or from another R9 implementation.  The checks
below are finite controls for the accompanying uniform proof, not a proof
of an analytic estimate by sampling.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
import hashlib
import json
from pathlib import Path
from time import perf_counter


HNF = [(a, b, e) for a in range(1, 25) if 24 % a == 0
       for e in [24 // a] for b in range(e)]
PRIMES = [(5, 2, 1), (13, 3, 2), (17, 4, 1), (29, 5, 2),
          (37, 6, 1), (41, 5, 4), (53, 7, 2), (61, 6, 5)]


def gaussian_mul(z, w):
    x, y = z
    a, b = w
    return a * x - b * y, b * x + a * y


def gaussian(H, row):
    a, b, e = H
    c, d = row
    return b * c + e * d, a * c


def coordinates(H, z):
    a, b, e = H
    x, y = z
    if y % a:
        return None
    c = y // a
    if (x - b * c) % e:
        return None
    return c, (x - b * c) // e


def matrix_action(A, v):
    return A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]


def mmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def transition(H, pi):
    candidates = []
    for Hp in HNF:
        v0 = coordinates(H, gaussian_mul(gaussian(Hp, (1, 0)), pi))
        v1 = coordinates(H, gaussian_mul(gaussian(Hp, (0, 1)), pi))
        if v0 is not None and v1 is not None:
            A = ((v0[0], v1[0]), (v0[1], v1[1]))
            candidates.append((Hp, A))
    assert len(candidates) == 1, (H, pi, candidates)
    return candidates[0]


def divisible(z, pi):
    x, y = z
    a, b = pi
    p = a * a + b * b
    return (a * x + b * y) % p == 0 and (a * y - b * x) % p == 0


def primitive_rows(H, bound):
    a, b, e = H
    for c in range(-isqrt(bound) // a - 1, isqrt(bound) // a + 2):
        rem = bound - (a * c) ** 2
        if rem < 0:
            continue
        xmax = isqrt(rem)
        d0 = -((xmax + b * c) // e)
        d1 = (xmax - b * c) // e
        for d in range(d0, d1 + 1):
            if gcd(c, d) != 1:
                continue
            z = gaussian(H, (c, d))
            n = z[0] ** 2 + z[1] ** 2
            assert 1 <= n <= bound
            yield (c, d), z, n


def sl2(p):
    for a in range(p):
        if a:
            inv = pow(a, -1, p)
            for b in range(p):
                for c in range(p):
                    yield (a, b, c, (1 + b * c) * inv % p)
        else:
            for b in range(1, p):
                c = -pow(b, -1, p) % p
                for d in range(p):
                    yield (0, b, c, d)


def row_times(row, M, p):
    x, y = row
    a, b, c, d = M
    return ((a * x + c * y) % p, (b * x + d * y) % p)


def q_line(H, row, p):
    a, b, e = H
    x, y = row_times(row, (a, b, 0, e), p)
    return (p + 1) * int((x * x + y * y) % p == 0) - 2


def native_event(M, p):
    a, b, c, d = M
    four_m = (a - d) ** 2 + (b + c) ** 2
    four_m24 = (a + d) ** 2 + (b - c) ** 2
    return (four_m * four_m24) % p == 0


def right_hnf(M, H, p):
    a, b, c, d = M
    A, B, E = H
    return (a * A % p, (a * B + b * E) % p,
            c * A % p, (c * B + d * E) % p)


def main():
    start = perf_counter()
    assert len(HNF) == 60
    receipt = {"purpose": "independent exact finite controls; no sampled analytic proof",
               "hnf_count": len(HNF), "lattice_transitions": [],
               "mult_prime_covariance": [], "coefficient_controls": [],
               "local_source_controls": [], "negative_controls": []}
    cache = {}
    primitive_checks = 0
    for p, A, B in PRIMES:
        for sign in [1, -1]:
            pi = A, sign * B
            trans = {H: transition(H, pi) for H in HNF}
            cache[pi] = trans
            assert len({x[0] for x in trans.values()}) == 60
            for H, (Hp, matrix) in trans.items():
                assert matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0] == p
                assert gcd(p, 216) == 1
                for c, d in [(1, 0), (0, 1), (1, 1), (-3, 4)]:
                    assert gaussian(H, matrix_action(matrix, (c, d))) == gaussian_mul(gaussian(Hp, (c, d)), pi)
                # Inspect all primitive small rows, including those making
                # pi*beta nonprimitive.  This is an adversarial content test.
                for c in range(-6, 7):
                    for d in range(-6, 7):
                        if gcd(c, d) != 1:
                            continue
                        beta = gaussian(Hp, (c, d))
                        out = matrix_action(matrix, (c, d))
                        assert (gcd(*out) == 1) == (not divisible(beta, (A, -sign * B)))
                        primitive_checks += 1
            receipt["lattice_transitions"].append({"prime": p, "pi": pi,
                "fixed_hnf": sum(H == x[0] for H, x in trans.items()),
                "permutation": True, "determinants": p})
        for H in HNF:
            Hp, M1 = cache[(A, B)][H]
            Hpp, M2 = cache[(A, -B)][Hp]
            assert Hpp == H and mmul(M1, M2) == ((p, 0), (0, p))
    receipt["primitive_content_checks"] = primitive_checks

    for pi, eta in [((2, 1), (3, 2)), ((4, 1), (5, 2)), ((6, 1), (5, 4))]:
        q = eta[0] ** 2 + eta[1] ** 2
        for H in HNF:
            H1, M1 = cache[pi][H]
            H12, M2 = cache[eta][H1]
            H2, N1 = cache[eta][H]
            H21, N2 = cache[pi][H2]
            assert H12 == H21 and mmul(M1, M2) == mmul(N1, N2)
            # Norm-zero lines at every surviving q intertwine exactly.
            for c in range(q):
                for d in range(q):
                    if c == d == 0:
                        continue
                    lhs = gaussian(H, matrix_action(M1, (c, d)))
                    rhs = gaussian(H1, (c, d))
                    assert ((lhs[0] ** 2 + lhs[1] ** 2) % q == 0) == ((rhs[0] ** 2 + rhs[1] ** 2) % q == 0)
        receipt["mult_prime_covariance"].append({"pi": pi, "eta": eta, "all_60_hnf": True})

    # Coefficients are compared at exact integer norm, not at a floating
    # evaluation of a truncated Dirichlet series.
    bound = 2500
    rows = {H: list(primitive_rows(H, bound)) for H in HNF}
    for p, A, B in PRIMES[:3]:
        pi = A, B
        left, right, wrong = Counter(), Counter(), Counter()
        for index, H in enumerate(HNF):
            Hp, matrix = cache[pi][H]
            for row, alpha, n in rows[H]:
                if divisible(alpha, pi):
                    left[(index, n, row[0] % 216, row[1] % 216)] += 1
            for row, beta, n in rows[Hp]:
                if p * n > bound:
                    continue
                out = matrix_action(matrix, row)
                key = index, p * n, out[0] % 216, out[1] % 216
                wrong[key] += 1
                if not divisible(beta, (A, -B)):
                    right[key] += 1
        assert left == right
        difference = wrong - right
        assert difference
        receipt["coefficient_controls"].append({"prime": p, "norm_bound": bound,
            "exact_keys": len(left), "row_count": sum(left.values()),
            "full_base_modulus": 216, "primitive_recurrence": True,
            "omitting_opposite_factor_fails": True,
            "first_spurious_coefficient": min(difference)})

    for p in [5, 13]:
        G = list(sl2(p))
        assert len(G) == p * (p * p - 1)
        projective_rows = [(1, x) for x in range(p)] + [(0, 1)]
        for H in HNF:
            # The native event is used, with determinant exactly 24 modulo p.
            for row in projective_rows:
                count = sum(q_line(H, row_times(row, g, p), p)
                            for g in G if native_event(right_hnf(g, H, p), p))
                q_i = (p + 1) * int((row[0] ** 2 + row[1] ** 2) % p == 0) - 2
                assert count == 2 * (p - 1) * (p - 2) * q_i, (p, H, row, count, q_i)
        norm = sum(Fraction(int((c*c+d*d) % p == 0)) - Fraction(2,p+1)
                   for c in range(p) for d in range(p) if c or d)
        norm2 = sum((Fraction(int((c*c+d*d) % p == 0)) - Fraction(2,p+1))**2
                    for c in range(p) for d in range(p) if c or d)
        assert norm == 0 and norm2 == Fraction(2*(p-1)**2,p+1)
        receipt["local_source_controls"].append({"prime": p,
            "all_60_hnf_exact_source_target_alignment": True,
            "positive_eigenvalue": str(Fraction(2*(p-2),p*(p+1))),
            "primitive_row_extremizer_squared_norm": str(norm2)})

    # Explicit scope failures: a fixed lattice need not be pi-stable;
    # a prime dividing the fixed determinant need not preserve index.
    H = (1, 0, 24)
    Hp, _ = cache[(2, 1)][H]
    assert Hp != H
    receipt["negative_controls"].append({"invalid_shortcut": "keep each HNF lattice fixed",
        "H": H, "pi": [2,1], "actual_H_prime": Hp})
    bad_H = (12, 0, 2)
    # L=2 Z+12 i Z; (1+i)^(-1)L has conditions x-y even,
    # x+y=0 mod12, hence index12 rather than24.
    preimage_residues = [(x,y) for x in range(24) for y in range(24)
                        if coordinates(bad_H, gaussian_mul((x,y),(1,1))) is not None]
    assert len(preimage_residues) == 48
    receipt["negative_controls"].append({"invalid_shortcut": "allow p to divide fixed determinant",
        "H": bad_H, "pi": [1,1], "preimage_index": 24*24//len(preimage_residues)})
    receipt["elapsed_seconds"] = perf_counter() - start
    receipt["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Offline replay of the r=3550 rational Jacobian coset and its integer fibres."""
import argparse
import json
import subprocess
import sys
from ast import literal_eval
from functools import cache
from hashlib import sha256
from itertools import permutations, product
from math import isqrt, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PHASE_COMMIT = "afc435d09a8298159a741ddc5a7795967ec367af"
PHASE_MANIFEST = "77528cf0a0e8e6baaa88d0ae93f6f993e7996b0bf86dcc23bffeadfb1f8f7bdd"
U_DIGEST = "484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf"


def digest(value):
    return sha256(format(value, "x").encode("ascii")).hexdigest()


def exact(numerator, denominator):
    quotient, remainder = divmod(numerator, denominator)
    assert remainder == 0
    return quotient


def valuation(n, p):
    assert n
    lo, hi = 0, 1
    while n % p**hi == 0:
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if n % p**mid == 0:
            lo = mid
        else:
            hi = mid
    return lo


def root_unit(n, p, precision, residue):
    root, depth = residue % p, 1
    assert root and (root * root - n) % p == 0
    while depth < precision:
        depth = min(2 * depth, precision)
        modulus = p**depth
        root = (root + n * pow(root, -1, modulus)) * pow(2, -1, modulus) % modulus
    assert root % p == residue % p and (root * root - n) % p**precision == 0
    return root


def replay_phase(folder):
    manifest = (folder / "SHA256SUMS").read_bytes()
    assert sha256(manifest).hexdigest() == PHASE_MANIFEST
    for line in manifest.decode("ascii").splitlines():
        expected, name = line.split("  ", 1)
        assert sha256((folder / name).read_bytes()).hexdigest() == expected, name
    result = subprocess.run(
        [sys.executable, "-I", "-B", "verify.py"], cwd=folder, check=True, stdout=subprocess.PIPE
    ).stdout
    assert result == (folder / "RECEIPT.json").read_bytes()
    phase = json.loads(result)
    assert phase["U_hex_sha256"] == U_DIGEST
    assert phase["remaining_tau"] == {"f34": [0, 3515], "f36": [19097, 22610]}
    return phase


@cache
def cyclotomic_at_three(n):
    value = 3**n - 1
    for d in range(1, n):
        if n % d == 0:
            value = exact(value, cyclotomic_at_three(d))
    return value


def reconstruct_source(folder):
    stock = [int(h, 16)**e for h, e in literal_eval((folder / "compact_stock.txt").read_text())]
    axis = json.loads((folder / "axes.json").read_bytes())[0]
    cut = json.loads((folder / "bridge_case.json").read_bytes())["bridge"]
    m, B = 22610, 3**92378
    g = 3**m
    A, S = exact(B - g, 2), exact(B + g, 2)
    F, G = stock[34], stock[36]
    N = exact(S, g * F * G)
    assert prod(stock) * g == S and F * G * N % 3 != 0
    assert (F, G * 5302369) == (cyclotomic_at_three(15504), cyclotomic_at_three(139536))
    a = int(axis["a_hex"], 16)
    b = exact(A, a)
    d = axis["q"] * 3**axis["ell"] * prod(cyclotomic_at_three(j) for j in axis["J"])
    t = exact(S, d)
    L, M, T, V = b - 13 * a, b + 13 * a, t - 13 * d, t + 13 * d
    U = B + 2 * (exact(3 * L + 2 * T, 26)**2 + exact(3 * T - 2 * L, 26)**2)
    assert digest(U) == axis["expected_U_hex_sha256"] == U_DIGEST
    alpha, beta, c = 52 * A, 26 * (U - B), 52 * S
    assert L * L + T * T == beta and M * M - L * L == alpha and V * V - T * T == c
    assert (L % 3, M % 3, valuation(t, 3)) == (2, 1, 3124)
    assert L < 0 < M and 0 < T < V and (T - 5 * L) % 13 == 0
    L0, L1 = (int(x, 16) for x in cut)
    assert L < L0 < L1 < 0 and L0 * L0 < beta

    def bracket(radicand):
        floor = isqrt((radicand + 26 * S + isqrt(radicand * (radicand + c))) // 2)
        assert floor * floor > 13 * S
        left = (floor * floor - 13 * S)**2 - radicand * floor * floor
        right = ((floor + 1)**2 - 13 * S)**2 - radicand * (floor + 1)**2
        assert left <= 0 < right
        return floor, floor + (left != 0)

    t0 = bracket(beta - L0 * L0)[1]
    t1 = bracket(beta - L1 * L1)[0]
    assert t < t0 < t1
    assert 3**4732 * G <= t1 < 3**4733 * G
    assert 3**4729 * G * t0 <= S < 3**4730 * G * t0
    return {
        "m": m, "A": A, "S": S, "F": F, "G": G, "N": N, "stock": stock,
        "a": a, "L": L, "M": M, "T": T, "V": V, "alpha": alpha, "beta": beta,
        "c": c, "gamma": beta + c, "L0": L0, "L1": L1, "t0": t0, "t1": t1,
    }


def elliptic_multiple(multiplier, point, roots):
    p = 59
    a2 = -sum(roots)
    a4 = roots[0] * roots[1] + roots[0] * roots[2] + roots[1] * roots[2]
    if multiplier < 0:
        multiplier, point = -multiplier, (point[0], -point[1] % p)

    def add(left, right):
        if left is None:
            return right
        if right is None:
            return left
        x, y = left
        u, v = right
        if x == u and (y + v) % p == 0:
            return None
        if x == u:
            slope = (3 * x * x + 2 * a2 * x + a4) * pow(2 * y, -1, p) % p
        else:
            slope = (v - y) * pow(u - x, -1, p) % p
        new_x = (slope * slope - a2 - x - u) % p
        new_y = (slope * (x - new_x) - y) % p
        assert (new_y * new_y - prod(new_x - root for root in roots)) % p == 0
        return new_x, new_y

    assert (point[1]**2 - prod(point[0] - root for root in roots)) % p == 0
    result = None
    while multiplier:
        if multiplier & 1:
            result = add(result, point)
        point = add(point, point)
        multiplier //= 2
    return result


def representative(source):
    m, a, L, M, T, V, alpha, beta, gamma, c = [
        source[key] for key in ("m", "a", "L", "M", "T", "V", "alpha", "beta", "gamma", "c")
    ]
    W = M - L
    X, Y = -2 * L * W, 4 * W**3 * T * V
    assert W == 26 * a and X + alpha == W * W
    assert Y * Y == (X + alpha) * (X * X - 4 * beta * (X + alpha)) * (X * X - 4 * gamma * (X + alpha))
    assert exact(X * X, 4 * (X + alpha)) == L * L
    assert exact(X * Y, 8 * (X + alpha)**2) == -L * T * V
    assert exact((X + 2 * alpha) * Y, 8 * (X + alpha)**2) == M * T * V

    assert valuation(c, 3) == m
    for b_i in (beta, alpha + beta):
        assert b_i % 3 == 1
        c4 = 16 * (b_i * b_i + b_i * c + c * c)
        discriminant = 16 * b_i * b_i * c * c * (b_i + c)**2
        assert (valuation(c4, 3), valuation(discriminant, 3)) == (0, 2 * m)
    anchor = []
    for root in (L, M):
        eps = 1 if root % 3 == 1 else -1
        node = -2 * T * T - c + exact(2 * root * T * V, eps * root)
        assert node == -(V - eps * T)**2
        anchor.append(valuation(node, 3))
    assert anchor == [6248, 38972]
    assert (-anchor[0]) % (2 * m) == anchor[1]
    target = -6248 * 515 % (2 * m)
    assert target == 38120

    residues = (alpha % 59, beta % 59, gamma % 59)
    assert residues == (39, 56, 19)
    roots2 = (0, residues[1], residues[2])
    roots4 = (-residues[0] % 59, residues[1], residues[2])
    assert len(set(roots2)) == len(set(roots4)) == 3
    rep2 = elliptic_multiple(-515, (L * L % 59, L * T * V % 59), roots2)
    rep4 = elliptic_multiple(515, (L * L % 59, M * T * V % 59), roots4)
    assert (rep2, rep4) == ((27, 52), (56, 0))
    return target, {
        "Q_plus_hex_sha256": [digest(X), digest(Y)], "multiple": 515,
        "anchor_component_pair": [6248, -6248], "D_plus_component_pair": [-6248, -6248],
        "component_pair": [target, target], "modulus": 2 * m,
        "representative_quotient_images_at_59": [rep2, rep4],
    }


def branch_group(residues):
    """Enumerate ordered-triple maps over F_59[s]/(s^2-10)."""
    p = 59
    zero, one = (0, 0), (1, 0)
    assert pow(10, (p - 1) // 2, p) == p - 1

    def add(x, y):
        return (x[0] + y[0]) % p, (x[1] + y[1]) % p

    def neg(x):
        return -x[0] % p, -x[1] % p

    def mul(x, y):
        return (x[0] * y[0] + 10 * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p

    def inv(x):
        factor = pow((x[0] * x[0] - 10 * x[1] * x[1]) % p, -1, p)
        return x[0] * factor % p, -x[1] * factor % p

    def matrix_mul(A, B):
        return tuple(add(mul(A[i], B[j]), mul(A[i+1], B[j+2])) for i in (0, 2) for j in (0, 1))

    def matrix_inv(A):
        determinant = add(mul(A[0], A[3]), neg(mul(A[1], A[2])))
        reciprocal = inv(determinant)
        return tuple(mul(x, reciprocal) for x in (A[3], neg(A[1]), neg(A[2]), A[0]))

    def apply(A, P):
        x = add(mul(A[0], P[0]), mul(A[1], P[1]))
        y = add(mul(A[2], P[0]), mul(A[3], P[1]))
        if y == zero:
            assert x != zero
            return one, zero
        return mul(x, inv(y)), one

    def bracket(P, Q):
        return add(mul(P[0], Q[1]), neg(mul(P[1], Q[0])))

    def standard(P, Q, R):
        rp, rq = bracket(R, P), bracket(R, Q)
        A = (mul(Q[1], rp), neg(mul(Q[0], rp)), mul(P[1], rq), neg(mul(P[0], rq)))
        assert tuple(apply(A, point) for point in (P, Q, R)) == ((one, zero), (zero, one), (one, one))
        return A

    alpha, beta, gamma = residues
    points = [(one, zero), ((-alpha % p, 0), one), ((53, 2), one), ((53, 57), one),
              ((38, 4), one), ((38, 55), one)]
    assert len(set(points)) == 6
    for point, b_i in zip(points[2:], (beta, beta, gamma, gamma), strict=True):
        x = point[0]
        assert mul(x, x) == mul((4 * b_i % p, 0), add(x, (alpha, 0)))
    matrices, good, tried = [], [], 0
    base = standard(*points[:3])
    for indices in permutations(range(6), 3):
        tried += 1
        A = matrix_mul(matrix_inv(standard(*(points[i] for i in indices))), base)
        images = [apply(A, point) for point in points]
        assert images[:3] == [points[i] for i in indices]
        if all(point in points for point in images):
            good.append([points.index(point) for point in images])
            scale = inv(next(x for x in A if x != zero))
            matrices.append(tuple(mul(x, scale) for x in A))
    assert tried == 120 and good == [[0, 1, 2, 3, 4, 5], [1, 0, 3, 2, 5, 4]]
    assert matrices == [(one, zero, zero, one), (one, zero, (3, 0), (58, 0))]
    return {"prime": p, "parameter_residues": residues, "triples": tried, "preserving_permutations": good}


def replay_fibres_and_orbits(source, target, phase):
    m = source["m"]
    size = 2 * m
    fibres = []
    for branch, interval in phase["raw_tau"].items():
        for tau in range(interval[0], interval[1] + 1):
            if tau in (0, m):
                continue
            residues = [(s2 % 3, s4 % 3) for s2, s4 in product((1, -1), repeat=2)
                        if (-2 * s2 * tau) % size == (-2 * s4 * tau) % size == target]
            for L_mod3, M_mod3 in residues:
                fibres.append({"J": branch, "tau": tau, "r": min(tau, m - tau), "L_M_mod_3": [L_mod3, M_mod3]})
    assert fibres == [
        {"J": "f34", "tau": 3550, "r": 3550, "L_M_mod_3": [1, 1]},
        {"J": "f36", "tau": 19060, "r": 3550, "L_M_mod_3": [2, 2]},
    ]
    for fibre in fibres:
        lo, hi = phase["remaining_tau"][fibre["J"]]
        assert not lo <= fibre["tau"] <= hi
    comparison = {"anchor": 6248, "r3710": -7420, "r3570": -7140, "r3550": -7100}
    assert (-35 * -6248) % size == comparison["r3710"] % size
    assert (8925 * -6248) % size == comparison["r3570"] % size
    orbits = [{(a * value % size, b * value % size) for a, b in product((1, -1), repeat=2)}
              for value in comparison.values()]
    assert len(set().union(*orbits)) == 16
    return fibres, {name: sorted({value % size, -value % size}) for name, value in comparison.items()}


def replay_stock_control(source, fibre, indices, target):
    m, A, S, F, G, N, alpha, beta, c, L0, L1, t0, t1 = [
        source[key] for key in ("m", "A", "S", "F", "G", "N", "alpha", "beta", "c", "L0", "L1", "t0", "t1")
    ]
    tau, r = fibre["tau"], fibre["r"]
    small = prod(source["stock"][i] for i in indices)
    if fibre["J"] == "f34":
        e, k, J, other, eps = exact(N, small), small, F, G, 1
    else:
        e, k, J, other, eps = small, exact(N, small), G, F, -1
    d, t = 3**(m - tau) * J * e, 3**tau * other * k
    assert e * k == N and d * t == S and t0 < t < t1
    assert (valuation(d, 3), valuation(t, 3)) == (m - tau, tau)
    T, V = t - 13 * d, t + 13 * d
    R0, R1 = beta - T * T, beta - T * T + alpha
    assert 0 < T < V and valuation(T, 3) == r and L1 * L1 < R0 < L0 * L0
    radicands = (R0, R1)
    assert tuple(x % 11 for x in radicands) == (2, 7) and all(pow(x, 5, 11) == 10 for x in radicands)
    assert all(isqrt(x)**2 != x and x % 32 == 4 for x in radicands)
    assert T % 2 == 0
    for prime in (31, 47):
        assert all(pow(x, (prime - 1) // 2, prime) == 1 for x in radicands)

    precision = 2 * m + 4
    modulus = 3**precision
    L3, M3 = (root_unit(x, 3, precision, eps) for x in radicands)
    a3 = (M3 - L3) * pow(26, -1, modulus) % modulus
    b3 = (M3 + L3) * pow(2, -1, modulus) % modulus
    assert (a3 * b3 - A) % modulus == 0 and (valuation(a3, 3), valuation(b3, 3)) == (m, 0)
    components = []
    for root, b_i in zip((L3, M3), (beta, beta + alpha), strict=True):
        h = eps * root % modulus
        assert h % 3 == 1 and (h * h + T * T - b_i) % modulus == 0
        node = (-2 * T * T - c + 2 * root * T * V * pow(h, -1, modulus)) % modulus
        assert (node + (V - eps * T)**2) % modulus == 0
        components.append(valuation(node, 3))
    assert components == [target, target]

    L13, M13 = (root_unit(x, 13, 8, 8 * T % 13) for x in radicands)
    assert (T - 5 * L13) % 13 == 0 and (M13 - L13) % 13 == 0
    modulus13 = 13**7
    a13 = exact(M13 - L13, 13) * pow(2, -1, modulus13) % modulus13
    b13 = (M13 + L13) * pow(2, -1, modulus13) % modulus13
    assert (a13 * b13 - A) % modulus13 == 0 and (valuation(a13, 13), valuation(b13, 13)) == (1, 0)
    return {
        "J": fibre["J"], "tau": tau, "stock_indices": indices, "strict_physical_endpoints": True,
        "t_d_hex_sha256": [digest(t), digest(d)], "local_components": components,
        "local_3_precision": precision, "local_L_M_T_mod_13": [L13 % 13, M13 % 13, T % 13],
        "radicands_mod_11": [2, 7], "ordinary_square_roots": [False, False],
    }


def main():
    if not __debug__:
        raise SystemExit("Run the verifier without Python -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase-dir", type=Path, required=True)
    folder = parser.parse_args().phase_dir.resolve()
    phase = replay_phase(folder)
    source = reconstruct_source(folder / "fixed_inputs")
    assert phase["raw_tau"] == {"f34": [0, 4732], "f36": [17881, 22610]}
    assert [digest(source[key]) for key in ("t0", "t1")] == phase["t_endpoint_hex_sha256"]
    target, global_class = representative(source)
    branch = branch_group(tuple(source[key] % 59 for key in ("alpha", "beta", "gamma")))
    fibres, sign_orbits = replay_fibres_and_orbits(source, target, phase)
    controls = json.loads((ROOT / "controls.json").read_bytes())
    assert set(controls) == {row["J"] for row in fibres}
    stock = [replay_stock_control(source, fibre, controls[fibre["J"]], target) for fibre in fibres]
    print(json.dumps({
        "phase_commit": PHASE_COMMIT, "phase_manifest_sha256": PHASE_MANIFEST,
        "U_hex_sha256": U_DIGEST, "t_endpoint_hex_sha256": phase["t_endpoint_hex_sha256"],
        "global_rational_Jacobian_class": global_class, "branch_replay": branch,
        "distinct_coordinate_sign_sets_mod_45220": sign_orbits, "original_integer_fibres": fibres,
        "phase_bounds": phase["remaining_tau"], "original_integer_fibres_excluded": True,
        "stock_controls_with_local_lifts": stock, "full_rational_curve_intersection": "open",
    }, indent=2))


if __name__ == "__main__":
    main()

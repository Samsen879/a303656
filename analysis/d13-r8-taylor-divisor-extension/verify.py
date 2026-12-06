#!/usr/bin/env python3
"""Verify the strengthened R8-02 Taylor divisors using the original ZIP."""
import argparse
from ast import literal_eval
from functools import cache
from hashlib import sha256
from io import BytesIO
import json
from math import comb, gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

ARCHIVE = "A303656_R8_02_research_bundle.zip"
ARCHIVE_SHA256 = "818e3b9b8f7ca6e6606463c6e80d1e4f8f5087db88471a0c360c0ff8f04cb13f"
PREFIX = "A303656_R8_02/"
INPUT_SHA256 = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json": "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
}
ROW_SHA256 = {
    "final_F3573_d4_s3_one_row.json": "9425ff7c40e6674096fecadde78386a488c89a6f8a0819b85a97186ce1e2730c",
    "final_G3571_d4_s3_one_row.json": "c568c79a22a637c5bfbfa939ac8fed056d3eb65d6db46a418edfbe889ba0247b",
}
# Old base, extra pullback, new root precision, forced exponent, strict margin.
TARGETS = {"F": (3573, 2, 35712, 107187, 27), "G": (3571, 3, 35682, 107121, 11)}
M = 22610


def require(condition, label):
    if not condition:
        raise ValueError(label)


def exact(value, divisor):
    quotient, remainder = divmod(value, divisor)
    require(remainder == 0, "nonexact integer division")
    return quotient


def ceildiv(value, divisor):
    return -(-value // divisor)


def digest(data):
    return sha256(data).hexdigest()


def hex_digest(value):
    return digest(format(value, "x").encode("ascii"))


def read_member(archive, folder, name, expected):
    data = archive.read(PREFIX + folder + "/" + name)
    require(digest(data) == expected, "SHA-256 mismatch for " + name)
    return data


@cache
def phi_at_three(n):
    # Phi_n(3) from prod_{d|n} Phi_d(3) = 3^n - 1.
    proper = set()
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            proper.update((d, n // d))
    proper.remove(n)
    return exact(3**n - 1, prod(phi_at_three(d) for d in sorted(proper)))


def floor_t(radicand, S):
    # t = (sqrt(radicand) + sqrt(radicand+52S))/2.
    # For t >= sqrt(13S), compare by squaring t^2-13S <= t*sqrt(radicand).
    def at_or_below(t):
        left = t*t - 13*S
        return left <= 0 or left*left <= radicand*t*t

    lower = (isqrt(radicand) + isqrt(radicand + 52*S)) // 2
    require(at_or_below(lower) and not at_or_below(lower + 2), "endpoint bracketing")
    floor = lower + int(at_or_below(lower + 1))
    left = floor*floor - 13*S
    equal = left >= 0 and left*left == radicand*floor*floor
    return floor, equal


def reconstruct(inputs):
    g, B = 3**M, 3**92378
    A, S = (B - g) // 2, (B + g) // 2
    anchor = json.loads(inputs["axes.json"])[0]
    a = int(anchor["a_hex"], 16)
    b = exact(A, a)
    d = anchor["q"] * 3**anchor["ell"] * prod(phi_at_three(j) for j in anchor["J"])
    t = exact(S, d)
    L, large_root, T, V = b - 13*a, b + 13*a, t - 13*d, t + 13*d
    require(L < 0 < large_root and 0 < T < V, "anchor signs")
    exact(3*L + 2*T, 26)
    exact(3*T - 2*L, 26)
    require((T - 5*L) % 13 == 0, "anchor direction")
    U = B + exact(L*L + T*T, 26)
    require(U % 2**32 == 1694572635 and
            hex_digest(U) == anchor["expected_U_hex_sha256"] ==
            "484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf",
            "pinned first receiver")
    alpha, beta = 52*A, 26*(U - B)
    a0 = exact(alpha, g)
    require((a0 % 3, beta % 3, 104*U % 3) == (1, 1, 1), "source ternary units")
    require(large_root**2 - L**2 == alpha and V**2 - T**2 == 52*S, "anchor squares")

    stock = [int(value, 16)**power
             for value, power in literal_eval(inputs["compact_stock.txt"].decode())]
    F, G = stock[34], stock[36]
    require(F == phi_at_three(15504) and G*5302369 == phi_at_three(139536),
            "cyclotomic stock")
    require(prod(stock)*g == S, "complete stock product")
    N = exact(S, g*F*G)
    require(N % 2 == 1 and gcd(F*G*N, 3) == 1, "odd stock and ternary units")

    L0, L1 = (int(value, 16) for value in json.loads(inputs["bridge_case.json"])["bridge"])
    require(L < L0 < L1 < 0 and L0*L0 < beta, "physical shear cuts")
    t0_floor, t0_equal = floor_t(beta - L0*L0, S)
    t0 = t0_floor + int(not t0_equal)
    t1 = floor_t(beta - L1*L1, S)[0]
    require(0 < t0 <= t1, "positive physical t interval")
    require(3**4732*G <= t1 < 3**4733*G, "F physical maximum depth")
    require(3**4729*t0*G <= S < 3**4730*t0*G, "G physical maximum depth")
    return {
        "g": g, "U": U, "S": S, "G": G, "a0": a0, "t0": t0, "t1": t1,
        "q_bound": (isqrt(L0*L0 + alpha) - L0) // g,
    }


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x*y
    return out


def valuation3(n):
    lo, hi = 0, 1
    while n % 3**hi == 0:
        lo, hi = hi, 2*hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if n % 3**mid == 0:
            lo = mid
        else:
            hi = mid
    return lo


def verify_row(branch, old, source):
    old_base, delta, K, E, margin = TARGETS[branch]
    lower, upper = old_base - delta, 3679
    require((old["branch"], old["m"], old["r0"], old["rmax"], old["degree"], old["power"])
            == (branch, M, old_base, upper, 4, 3), "archived row metadata")
    require(K <= min(2*M, 2*(M - upper)), "discarded quartic or reverse-axis term")
    require(int(old["U"], 16) == source["U"] and int(old["a0"], 16) == source["a0"],
            "archived row receiver")

    base = 3**lower*source["G"]
    c = base if branch == "F" else 13*base
    require(int(old["c"], 16) == c*3**delta, "archived axis coefficient")
    t0, t1 = source["t0"], source["t1"]
    if branch == "F":
        w_lo, w_hi = ceildiv(t0, base), t1 // base
        tau = [lower, upper]
    else:
        w_lo = ceildiv(source["S"], t1*base)
        w_hi = source["S"] // (t0*base)
        tau = [M - upper, M - lower]
    require(0 < w_lo <= w_hi, "new positive integer box")

    P = [exact(int(value, 16), 3**(2*delta*j)) for j, value in enumerate(old["coeffs"])]
    require([x % 3 for x in P] == [2, 0, 0, 0, 0], "unique root modulo 3")
    root = multiply(multiply(P, P), [104*source["U"], -4*c*c])
    root[0] -= source["a0"]**2
    Q = 3**K
    require(all(x % Q == 0 for x in root), "coefficientwise root identity")

    monomials = [tuple(pair) for pair in old["monomials"]]
    require(len(monomials) == len(set(monomials)) == 22 and len(old["certificate"]) == 1
            and all(0 <= i <= 3 and 0 <= j and j + 3*i <= 9 for i, j in monomials),
            "archived one-row support")
    old_coefficients = old["certificate"][0]["coefficients"]
    require(len(old_coefficients) == len(monomials), "archived row length")
    row = [(i, j, exact(int(value, 16), 3**(2*delta*j)))
           for (i, j), value in zip(monomials, old_coefficients)]

    powers = [[1]]
    for _ in range(3):
        powers.append(multiply(powers[-1], P))
    layer_valuations = []
    for h in range(4):
        coefficients = [0] * (1 + max(j + 4*(i - h) for i, j, _ in row if i >= h))
        for i, j, a in row:
            if i >= h:
                for k, p in enumerate(powers[i - h]):
                    coefficients[j + k] += a*comb(i, h)*p
        nonzero = [valuation3(x) for x in coefficients if x]
        layer_valuations.append(h*K + min(nonzero))
    require(min(layer_valuations) == E, "stronger Taylor divisor")

    q_bound = source["q_bound"]
    norm = sum(abs(a)*q_bound**i*w_hi**(2*j) for i, j, a in row)
    divisor = 3**E
    require(0 < norm and norm * 2**margin < divisor <= norm * 2**(margin + 1),
            "strict signed-box height margin")
    require(all(sum(a*q**i for i, _, a in row) % 2 == 1 for q in (0, 1)),
            "odd row on both q residues with odd w")
    return {
        "branch": branch, "archive_row_base": old_base, "extra_pullback": delta,
        "excluded_r": [lower, upper], "excluded_tau": tau,
        "root_precision": K, "taylor_layer_valuations": layer_valuations,
        "forced_divisor_exponent": E, "norm_bits": norm.bit_length(),
        "divisor_bits": divisor.bit_length(), "strict_binary_margin": margin,
        "norm_hex_sha256": hex_digest(norm),
        "w_endpoint_hex_sha256": [hex_digest(w_lo), hex_digest(w_hi)],
    }


def replay(path):
    archive_bytes = path.read_bytes()
    require(digest(archive_bytes) == ARCHIVE_SHA256, "original ZIP SHA-256 mismatch")
    with ZipFile(BytesIO(archive_bytes)) as archive:
        inputs = {name: read_member(archive, "fixed_inputs", name, sha)
                  for name, sha in INPUT_SHA256.items()}
        rows = {name[6]: json.loads(read_member(archive, "certificates", name, sha))
                for name, sha in ROW_SHA256.items()}
    source = reconstruct(inputs)
    results = [verify_row(branch, rows[branch], source) for branch in ("F", "G")]
    return {
        "status": "PASS",
        "archive_sha256": ARCHIVE_SHA256,
        "input_sha256": INPUT_SHA256,
        "row_sha256": ROW_SHA256,
        "receiver_tag": source["U"] % 2**32,
        "physical_tau_ranges": {"F": [0, 4732], "G": [17881, M]},
        "t_endpoint_hex_sha256": [hex_digest(source["t0"]), hex_digest(source["t1"])],
        "signed_q_bound_bits": source["q_bound"].bit_length(),
        "results": results,
        "combined_remaining_r_caps": {row["branch"]: row["excluded_r"][0] - 1
                                      for row in results},
        "combined_remaining_tau": {
            "F": [0, results[0]["excluded_tau"][0] - 1],
            "G": [results[1]["excluded_tau"][1] + 1, M],
        },
        "combined_caps_use_archived_upper_band_chain": True,
        "r_zero_excluded": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path, default=Path(ARCHIVE))
    args = parser.parse_args()
    try:
        result = replay(args.archive)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"FAIL: {error}\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

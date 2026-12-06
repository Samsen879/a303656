#!/usr/bin/env python3
"""Cold replay of four exact R9-02 signed integer certificates."""
import base64
import hashlib
import json
import struct
import zlib
from ast import literal_eval
from functools import cache
from math import comb, gcd, isqrt, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PINS = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json": "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
}
U_SHA = "484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf"
T_SHA = (
    "5a21493be1eec9651aeba00aa72b5e931d6f92eb241d855eba391da88c9d2a69",
    "182258dcf2cf08595543836c6755483a020558518c9a4b5753350d388b9b2bf9",
)
RECORD = struct.Struct(">BBII")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def int_sha(value):
    return sha(format(value, "x").encode("ascii"))


def exact(numerator, denominator):
    quotient, remainder = divmod(numerator, denominator)
    assert remainder == 0
    return quotient


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


@cache
def cyclotomic_at_three(n):
    factors = {d for d in range(1, isqrt(n) + 1) if n % d == 0}
    divisors = factors | {n // d for d in factors}
    return exact(3**n - 1, prod(cyclotomic_at_three(d) for d in sorted(divisors - {n})))


def valuation_three(value):
    assert value
    low, high = 0, 1
    while value % 3**high == 0:
        low, high = high, 2 * high
    while high - low > 1:
        middle = (low + high) // 2
        if value % 3**middle:
            high = middle
        else:
            low = middle
    return low


def floor_log_three(value):
    low, high = 0, value.bit_length()
    assert 1 <= value < 3**high
    while high - low > 1:
        middle = (high + low) // 2
        if 3**middle <= value:
            low = middle
        else:
            high = middle
    return low


def physical_endpoint(radicand, S):
    # t^2=(R+26S+sqrt(R(R+52S)))/2. Check the adjacent integers too.
    t = isqrt((radicand + 26 * S + isqrt(radicand * (radicand + 52 * S))) // 2)
    assert t * t > 13 * S

    def residual(x):
        return (x * x - 13 * S)**2 - radicand * x * x

    at_t = residual(t)
    assert at_t <= 0 < residual(t + 1)
    return t, t + (at_t != 0)


def reconstruct_source():
    inputs = {name: (ROOT / "fixed_inputs" / name).read_bytes() for name in PINS}
    assert all(sha(data) == PINS[name] for name, data in inputs.items())
    stock = [int(h, 16)**e for h, e in literal_eval(inputs["compact_stock.txt"].decode("ascii"))]
    m = 22610
    g, B = 3**m, 3**92378
    A, S = exact(B - g, 2), exact(B + g, 2)
    F, G = stock[34], stock[36]
    N = exact(S, g * F * G)
    assert F == cyclotomic_at_three(15504) and G * 5302369 == cyclotomic_at_three(139536)
    assert prod(stock) * g == S and gcd(F * G * N, 3) == 1
    assert F % 2 == G % 2 == N % 2 == 1

    first = json.loads(inputs["axes.json"])[0]
    a = int(first["a_hex"], 16)
    b = exact(A, a)
    d = first["q"] * 3**first["ell"] * prod(cyclotomic_at_three(j) for j in first["J"])
    t = exact(S, d)
    L, M, T, V = b - 13 * a, b + 13 * a, t - 13 * d, t + 13 * d
    ux, uy = exact(3 * L + 2 * T, 26), exact(3 * T - 2 * L, 26)
    U = B + 2 * (ux * ux + uy * uy)
    assert int_sha(U) == first["expected_U_hex_sha256"] == U_SHA
    assert U % 2**32 == 1694572635
    alpha, beta = 52 * A, 26 * (U - B)
    a0 = exact(alpha, g)
    assert L * L + T * T == beta
    assert M * M - L * L == alpha and V * V - T * T == 52 * S
    assert (a0 % 3, beta % 3, 26 * U % 3) == (1, 1, 1)

    L0, L1 = (int(h, 16) for h in json.loads(inputs["bridge_case.json"])["bridge"])
    assert L < L0 < L1 < 0 and L0 * L0 < beta
    t0 = physical_endpoint(beta - L0 * L0, S)[1]
    t1 = physical_endpoint(beta - L1 * L1, S)[0]
    assert t < t0 <= t1 and (int_sha(t0), int_sha(t1)) == T_SHA
    caps = {"F": floor_log_three(t1 // G), "G": floor_log_three(S // (G * t0))}
    assert caps == {"F": 4732, "G": 4729}
    Q = (isqrt(L0 * L0 + alpha) - L0) // g
    assert Q > 0
    return m, G, S, U, a0, Q, t0, t1, caps


def canonical_vector(terms):
    return b"".join(f"{i},{j},{coefficient:x}\n".encode("ascii") for i, j, coefficient in terms)


def load_vector(row):
    data = (ROOT / "vectors" / (row["id"] + ".b85")).read_bytes()
    assert sha(data) == row["payload_sha256"]
    raw = zlib.decompress(base64.b85decode(b"".join(data.splitlines())))
    terms = []
    offset = 0
    while offset < len(raw):
        i, j, exponent, size = RECORD.unpack_from(raw, offset)
        offset += RECORD.size
        assert size > 0 and offset + size <= len(raw)
        unit = int.from_bytes(raw[offset:offset + size], "big", signed=True)
        offset += size
        assert (unit and unit % 3) or (unit == 0 and exponent == 0)
        terms.append((i, j, unit * 3**exponent))
    assert len(terms) == row["terms"] == 22
    assert len({(i, j) for i, j, _ in terms}) == len(terms)
    assert gcd(*(coefficient for _, _, coefficient in terms)) == 1
    assert sha(canonical_vector(terms)) == row["vector_sha256"]
    return terms


def multiply(left, right):
    values = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            values[i + j] += x * y
    return values


def root_one(value, K):
    """Lift the branch h≡1 mod 3 by Newton doubling."""
    h, k = 1, 1
    assert value % 3 == 1
    while k < K:
        k = min(2 * k, K)
        modulus = 3**k
        h = (h + value * pow(h, -1, modulus)) * pow(2, -1, modulus) % modulus
        assert (h * h - value) % modulus == 0
    assert h % 3 == 1
    return h


def inverse_square_polynomial(U, a0, c, K, degree):
    modulus = 3**K
    h = root_one(26 * U, K)
    leading = a0 * pow(2 * h, -1, modulus) % modulus
    ratio = c * c * pow(104 * U, -1, modulus) % modulus
    p = [leading * comb(2 * j, j) * pow(ratio, j, modulus) % modulus for j in range(degree + 1)]
    assert p[0] % 3 == 2 and all(coefficient % 3 == 0 for coefficient in p[1:])
    identity = multiply(multiply(p, p), [104 * U, -4 * c * c])
    identity[0] -= a0 * a0
    assert all(coefficient % modulus == 0 for coefficient in identity)
    return p


def taylor_values(terms, p, K):
    q_degree = max(i for i, _, _ in terms)
    powers = [[1]]
    for _ in range(q_degree):
        powers.append(multiply(powers[-1], p))
    values = []
    for h in range(q_degree + 1):
        layer = [0] * (max(j + (i - h) * (len(p) - 1) for i, j, _ in terms if i >= h) + 1)
        for i, j, coefficient in terms:
            if i >= h:
                for k, p_coefficient in enumerate(powers[i - h]):
                    layer[j + k] += coefficient * comb(i, h) * p_coefficient
        content = gcd(*layer)
        values.append(valuation_three(content) + h * K if content else None)
    return values


def heights(terms, Q, lo, hi):
    lo_squared, hi_squared = lo * lo, hi * hi
    triangle = sum(abs(v) * Q**i * hi_squared**j for i, j, v in terms)
    lower = upper = rest = 0
    for i, j, v in terms:
        if i == 0:
            endpoints = (v * lo_squared**j, v * hi_squared**j)
            lower += min(endpoints)
            upper += max(endpoints)
        else:
            rest += abs(v) * Q**i * hi_squared**j
    return {"triangle": triangle, "constant_interval": max(abs(lower), abs(upper)) + rest}


def verify_row(row, source):
    m, G, S, U, a0, Q, t0, t1, caps = source
    branch, r0, rmax, K = (row[key] for key in ("branch", "r0", "rmax", "K"))
    assert 0 < r0 <= rmax <= caps[branch] < m // 2
    assert 0 < K <= min(2 * m, 2 * (m - rmax))
    base = 3**r0 * G
    if branch == "F":
        lo, hi, c = ceil_div(t0, base), t1 // base, base
        tau = [r0, rmax]
    else:
        lo, hi, c = ceil_div(S, base * t1), S // (base * t0), 13 * base
        tau = [m - rmax, m - r0]
    assert 0 < lo <= hi

    terms = load_vector(row)
    p = inverse_square_polynomial(U, a0, c, K, row["P_degree"])
    weighted = taylor_values(terms, p, K)
    V = min(weight for weight in weighted if weight is not None)
    assert V == row["V"]
    bounds = heights(terms, Q, lo, hi)
    bound = bounds[row["height"]]
    threshold = 3**V
    assert 0 < bound < threshold
    margin = threshold.bit_length() - bound.bit_length()
    if bound << margin >= threshold:
        margin -= 1
    assert margin == row["margin"]
    assert (bound << margin) < threshold <= (bound << (margin + 1))
    parity = [sum(v * q**i for i, _, v in terms) % 2 for q in (0, 1)]
    assert parity == [1, 1]
    return {
        "id": row["id"], "r": [r0, rmax], "tau": tau, "K": K, "V": V,
        "weighted_taylor_valuations": weighted, "parity": parity,
        "height": row["height"], "strict_binary_margin": margin,
        "triangle_passes": bounds["triangle"] < threshold,
        "selected_bound_hex_sha256": int_sha(bound), "vector_sha256": row["vector_sha256"],
    }


def main():
    if not __debug__:
        raise SystemExit("Run the verifier without Python -O.")
    source = reconstruct_source()
    m, *_, caps = source
    rows = json.loads((ROOT / "rows.json").read_bytes())["rows"]
    assert len(rows) == 4 and len({row["id"] for row in rows}) == 4
    verified = [verify_row(row, source) for row in rows]
    excluded = {branch: set() for branch in caps}
    for row in rows:
        excluded[row["branch"]].update(range(row["r0"], row["rmax"] + 1))
    assert excluded["F"] == set(range(3516, caps["F"] + 1))
    assert excluded["G"] == set(range(3514, caps["G"] + 1))
    print(json.dumps({
        "U_hex_sha256": U_SHA, "t_endpoint_hex_sha256": T_SHA,
        "raw_tau": {"f34": [0, caps["F"]], "f36": [m - caps["G"], m]},
        "remaining_tau": {"f34": [0, 3515], "f36": [19097, m]},
        "rows": verified,
    }, indent=2))


if __name__ == "__main__":
    main()

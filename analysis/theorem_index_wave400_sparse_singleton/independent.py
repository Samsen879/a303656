#!/usr/bin/env python3
"""Independent, bounded replay of the #3024 block-31 singleton."""
from argparse import ArgumentParser
from functools import cache
from hashlib import sha256
from heapq import heappop, heappush
from itertools import product
from json import dumps, loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path

PINS = {
    "singleton.json": "cb157fc0f301dddc4082d63737f9385b4f173da6b1fd3498f6c6fdba7b62e679",
    "signed-route.json": "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "handoff.json": "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    "projection.xz": "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
}
LEFT = (11, 23, 37, 47, 79)
RIGHT = (31, 41, 61, 89)


def digest(value):
    return sha256(value).hexdigest()


def compact(value):
    return (dumps(value, separators=(",", ":")) + "\n").encode()


def divide(n, d):
    q, r = divmod(n, d)
    assert r == 0
    return q


@cache
def cyclotomic_at_3(n):
    """Evaluate via the factorization of x^n - 1 over all divisors."""
    factors = {1, n}
    for j in range(2, isqrt(n) + 1):
        if n % j == 0:
            factors.update((j, n // j))
    divisor_product = prod(cyclotomic_at_3(d) for d in sorted(factors - {n}))
    return divide(3**n - 1, divisor_product)


def crt_weights(moduli):
    modulus = prod(moduli)
    return modulus, [(modulus // p) * pow(modulus // p, -1, p) for p in moduli]


def build_wheel(primes, allowed):
    modulus, weights = crt_weights(primes)
    roots = [
        sum(a * w for a, w in zip(residues, weights)) % modulus
        for residues in product(*(allowed[p] for p in primes))
    ]
    assert len(set(roots)) == len(roots)
    assert all(all(r % p in allowed[p] for p in primes) for r in roots)
    return modulus, roots


def sweep(m, left_rows, q, right_rows, limit):
    """Join via ordered start, end and right-point events on a line."""
    assert 0 < limit <= m * q and gcd(m, q) == 1
    inv = pow(m, -1, q)
    intervals = []
    for a in left_rows:
        if a < limit:
            length = (limit - 1 - a) // m
            assert 0 <= length < q
            start = inv * a % q
            intervals.append((start, start + length, a))
    intervals.sort()
    points = sorted(inv * b % q for b in right_rows)
    next_interval = 0
    active = {}
    expiry = []
    values = []
    for x in points + [q + x for x in points]:
        while next_interval < len(intervals) and intervals[next_interval][0] <= x:
            start, end, a = intervals[next_interval]
            next_interval += 1
            active[a] = start
            heappush(expiry, (end, a))
        while expiry and expiry[0][0] < x:
            _, a = heappop(expiry)
            del active[a]
        values.extend(a + m * (x - start) for a, start in active.items())
    assert len(set(values)) == len(values)
    return sorted(values)


def run(root, receipt_path):
    raw = {name: (root / name).read_bytes() for name in PINS}
    assert all(digest(raw[name]) == expected for name, expected in PINS.items())
    projection = decompress(raw.pop("projection.xz"))
    assert digest(projection) == "82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
    root17 = loads(projection)["root"]["17"]
    source, route, stocks, handoff = (
        loads(raw[x]) for x in ("singleton.json", "signed-route.json", "stocks.json", "handoff.json")
    )
    receipt_raw = receipt_path.read_bytes()
    assert digest(receipt_raw) == "b2cda148b598872b0a70d791695bfa59500071b30f7380a1f7122cd966c0fd21"
    receipt = loads(receipt_raw)
    s, sign = source["key"]
    assert (s, sign, root17) == (633313, 17, 689008353381608)
    assert source["branch"] == "block31_singleton"
    assert (handoff["receiver_U_tag"], handoff["phase"]) == (1694572635, 9)
    F = handoff["denominator"]
    E = s * F
    lower, upper = handoff["e_inclusive"]
    assert E == receipt["denominator"] and [lower, upper] == receipt["original_height"]
    assert E < lower and F * handoff["prime_floor"]**3 > upper
    three = 3**19
    target = root17 * (1 + 3**18) % three
    stock_hex = dict(stocks)[31]
    stock = int(stock_hex, 16)
    assert digest(stock_hex.encode()) == route["stock31_sha256"]
    assert stock.bit_length() == 3635 and pow(3, 5168, stock) == 1
    assert all(gcd(pow(3, 5168 // p, stock) - 1, stock) == 1 for p in (2, 17, 19))
    assert 5168 == 16 * 17 * 19
    moduli = (32, three, 323)
    stride, weights = crt_weights(moduli)
    local = (sign * pow(E, -1, 32), target * pow(E, -1, three), 1)
    residue = sum(r * w for r, w in zip(local, weights)) % stride
    first = residue + stride * ((lower - E * residue + E * stride - 1) // (E * stride))
    count = 1 + (upper - E * first) // (E * stride)
    assert E * (first - stride) < lower <= E * first
    assert E * (first + stride * (count - 1)) <= upper < E * (first + stride * count)
    assert (first, stride, count) == (216177965505216053930993, 12013134522912, 387009786)
    assert source["base_progression"] == {"first": first, "stride": stride, "addresses": count}

    H = cyclotomic_at_3(15504) * divide(cyclotomic_at_3(139536), 5302369)
    N = divide(3**69768 + 1, 2 * H)
    assert digest(format(N, "x").encode()) == handoff["original_N_sha256"] == receipt["original_N_sha256"]
    assert gcd(E, stock) == 1 and divide(N, E) % stock == 0

    gates = {p: set(rows) for p, rows in route["gate_data"]}
    assert set(gates) == set(LEFT + RIGHT + (7, 13, 17, 19))
    assert all(gcd(E, p) == 1 and all(0 < v < p for v in rows) for p, rows in gates.items())
    allowed = {
        p: {i for i in range(p) if s * (first + stride * i) % p in rows}
        for p, rows in gates.items()
    }
    for p, v in ((17, 12), (19, 5)):
        assert stride % p == 0 and s * first % p == v
        assert allowed.pop(p) == set(range(p))
    assert {str(p): sorted(a) for p, a in allowed.items()} == receipt["index_residues"]
    old = [i for i in range(451) if i % 11 in allowed[11] and i % 41 in allowed[41]]
    assert old == source["joint_index_classes"] and len(old) == 80
    assert sum(1 + (count - 1 - i) // 451 for i in old) == 68649185

    m, left_rows = build_wheel(LEFT, allowed)
    q, right_rows = build_wheel(RIGHT, allowed)
    assert (m, q, len(left_rows), len(right_rows)) == (34757393, 6900259, 73728, 52800)
    assert sweep(2, [1], 3, [0], 3) == []
    assert sweep(2, [1], 3, [0], 4) == [3]
    nine = sweep(m, left_rows, q, right_rows, count)
    assert nine == sweep(q, right_rows, m, left_rows, count)
    assert len(nine) == 6343 and all(0 <= i < count for i in nine)
    assert all(all(i % p in allowed[p] for p in LEFT + RIGHT) for i in nine)
    final = [i for i in nine if i % 7 in allowed[7] and i % 13 in allowed[13]]
    assert len(final) == 5042 and digest(compact(final)) == receipt["candidate_index_sha256"]

    for sample in receipt["controls"]["direct_samples"]:
        lo, hi = sample["indices"]
        direct = [
            i for i in range(lo, hi)
            if all(s * (first + stride * i) % p in rows for p, rows in gates.items())
        ]
        assert direct == sample["passing"] == [i for i in final if lo <= i < hi]
    old_fail = [p for p, rows in gates.items() if s * (first + stride) % p not in rows]
    assert 1 in old and old_fail == [31, 37, 61, 79, 89]
    final_set = set(final)
    first_extra_fail = next(i for i in nine if i not in final_set)
    extra_fail = [p for p in (7, 13) if first_extra_fail % p not in allowed[p]]
    assert (first_extra_fail, extra_fail) == (426235, [7])
    fail_13_only = next(i for i in nine if i % 7 in allowed[7] and i % 13 not in allowed[13])
    v_13 = s * (first + stride * fail_13_only) % 13
    assert v_13 not in gates[13]

    stream = sha256()
    exact_hits, nonunits, integral = [], [], []
    for i in final:
        u = first + stride * i
        e = E * u
        assert lower <= e <= upper and e % 32 == sign and e % three == target and u % 323 == 1
        common, remainder = gcd(u, stock), stock % u
        stream.update(compact([i, common, remainder]))
        if not remainder:
            exact_hits.append(i)
        if common != 1:
            nonunits.append(i)
        if N % e == 0:
            integral.append(i)
    assert stream.hexdigest() == receipt["stock_test_sha256"]
    assert not exact_hits and not nonunits
    u_min = first + stride * final[0]
    assert u_min % 17 == 1 and 1 not in gates[17] and s * u_min % 17 == 12
    assert gcd(stock * u_min, u_min) == u_min and (stock * u_min) % u_min == 0
    assert (gcd(707, 35), 707 % 35) == (7, 7)

    print("addresses", count, "incoming", 68649185, "nine", len(nine), "all", len(final))
    print("CRT modulus", m * q, "wheel dimensions", (m, len(left_rows)), (q, len(right_rows)))
    print("nine min/max", nine[0], nine[-1], "all min/max", final[0], final[-1])
    print("old first candidate", 1, "failed at", old_fail)
    print("first nine-only candidate", first_extra_fail, "failed at", extra_fail)
    print("first thirteen-only rejection", fail_13_only, "v mod 13", v_13)
    print("fixed residues for v", (17, 12), (19, 5), "wrong u mod 17", u_min % 17)
    print("first fully gated u", u_min, "stock gcd", gcd(stock, u_min), "stock remainder", stock % u_min)
    print("exact stock hits", exact_hits, "nonunits", nonunits, "integral original quotients", integral)
    print("candidate digest", digest(compact(final)))
    print("scalar stream digest", stream.hexdigest())
    print("PASS inclusive wrap, four literal slices, exact divisor and partial-gcd controls")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    run(args.inputs, args.receipt)

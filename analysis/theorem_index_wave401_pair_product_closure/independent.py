#!/usr/bin/env python3
"""Wave 401 independent pair geometry and alternate product partition."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations_with_replacement
from json import loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


def check(path, expected):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == expected, path
    return raw


def ceil(n, d):
    return -(n // -d)


def first(lo, r, mod):
    return r + mod * ceil(lo - r, mod)


def prime_divisors(n):
    return [p for p in range(2, n + 1) if n % p == 0 and all(p % k for k in range(2, isqrt(p) + 1))]


def run(root, receipt_path, old_checker, old_audit):
    check(old_audit, "7266e1f3faa24d158ff185811067134fb7358055e5af4185822cf93e8fab2ffc")
    check(old_checker, "9f888f9bd59c076054dd7f385adbe9f33e0bfbd5ec0aee473252c25e399efe96")
    w = run_path(str(old_checker))
    receipt = loads(check(receipt_path, "83216a7732a4b89cec4f450cb6ae1ea772e8d914e6df3b0fb1ddaffa5590a929"))
    source = loads(check(root / "scope.json", "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"))
    old = loads(check(root / "singleton-receipt.json", "b2cda148b598872b0a70d791695bfa59500071b30f7380a1f7122cd966c0fd21"))
    old_fold = loads(check(root / "block31-fold.json", "70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7"))
    bounds = loads(check(root / "signed-bounds.json", "3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec"))
    data = {name: loads(check(root / name, pin)) for name, pin in w["PINS"].items() if name.endswith(".json")}
    projection = loads(decompress(check(root / "projection.xz", w["PINS"]["projection.xz"])))
    s, sign = data["singleton.json"]["key"]
    assert [s, sign] == receipt["key"] == old["key"] == [633313, 17]
    assert old["branch"] == "block31_singleton"
    assert old["status"] == "excluded_by_exact_stock_nondivisibility"
    assert old["stock_nonunits"] == old["stock_exact_hits"] == []
    assert receipt["branch"] == "block31_block31_pair" and receipt["pair_excluded"]
    assert receipt["entire_key_excluded_with_prior_singleton"]
    row = next(row for row in source["keys"] if row["key"] == [s, sign])
    assert row["remaining_orientations"] == [[31], [31, 31]]
    assert bounds["closed31_sha256"] == "70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7"
    assert old_fold["whole_branch_gcd"] == 1 and old_fold["gaps"] == []
    end = 0
    for clip in sorted(old_fold["interval_receipts"], key=lambda c: c["indices"]):
        left, right = clip["indices"]
        assert left == end < right and clip["gcd"] == 1
        end = right
    assert old_fold["coverage"] == [[0, end]] and end == old_fold["covered_count"] == 4016943376

    handoff = data["handoff.json"]
    B, F = handoff["prime_floor"], handoff["denominator"]
    el, eu = handoff["e_inclusive"]
    assert (handoff["receiver_U_tag"], handoff["phase"]) == (1694572635, 9)
    assert handoff["blocks"]["31"]["fold_sha256"] == bounds["closed31_sha256"]
    assert handoff["blocks"]["31"]["covered"] == end
    E = F * s
    assert E < el and F * B**3 > eu
    L, U = ceil(el, E), eu // E
    assert E * (L - 1) < el <= E * L <= E * U <= eu < E * (U + 1)
    assert receipt["physical_u"] == [L, U]
    three = 3**19
    e3 = projection["root"][str(sign)] * (1 + 3**18) % three
    product_classes = (sign * pow(E, -1, 32) % 32, e3 * pow(E, -1, three) % three, 1)
    assert (product_classes[0], product_classes[1] % 9) == (17, 5)

    stocks_hex = dict(data["stocks.json"])
    stocks = {i: int(h, 16) for i, h in stocks_hex.items()}
    stock = stocks[31]
    digest = w["digest"]
    assert digest(stocks_hex[31].encode()) == old_fold["block31_sha256"] == data["signed-route.json"]["stock31_sha256"]
    assert stock.bit_length() == 3635
    orders = {29: 2448, 30: 2736, 31: 5168, 32: 7344, 33: 8208, 35: 46512}
    assert set(stocks) == set(orders)
    stock_product = prod(stocks.values())
    for block, order in orders.items():
        modulus = stocks[block]
        assert gcd(modulus, stock_product // modulus) == 1
        assert order % 32 == 16 and (block == 31 or order % 9 == 0)
        assert pow(3, order, modulus) == 1
        assert all(gcd(pow(3, order // p, modulus) - 1, modulus) == 1 for p in prime_divisors(order))
    H = w["cyclotomic_at_3"](15504) * w["divide"](w["cyclotomic_at_3"](139536), 5302369)
    N = w["divide"](3**69768 + 1, 2 * H)
    assert digest(format(N, "x").encode()) == handoff["original_N_sha256"] == receipt["original_N_sha256"]
    assert gcd(E, stock) == 1 and w["divide"](N, E) % stock == 0

    step = 93024
    assert step == 323 * 32 * 9
    residue = {
        v % 9: v for v in range(1, step, 323)
        if v % 3 and v % 32 == (1 if v % 3 == 1 else 17)
    }
    assert len(residue) == 6 and set(residue) == {1, 2, 4, 5, 7, 8}
    pairs = [(p, q) for p, q in combinations_with_replacement(sorted(residue), 2) if p * q % 9 == 5]
    assert pairs == [(1, 5), (2, 7), (4, 8)]
    assert {v*v % 32 for v in (1, 17)} == {1} and 7*7 % 32 == 17
    covered_first = first(B, residue[5], step)
    covered_last = covered_first + (end - 1) * step
    assert (residue[5], covered_first, covered_last) == (56849, 296728570193, 373968869086193)
    assert covered_last == bounds["block31_floor"] - step
    held_cap = U // B
    held_last = residue[5] + ((held_cap - residue[5]) // step) * step
    assert covered_first <= held_last <= held_cap < covered_last
    print("old fold, covered lane and actual held-out last", end, covered_first, covered_last, held_last)

    roles = []
    y_first = {r: first(B, a, step) for r, a in residue.items()}
    for a, b in sorted([r for pair in pairs[1:] for r in (pair, pair[::-1])]):
        lower_x = y_first[a]
        upper_x = min(isqrt(U), U // y_first[b])
        indices = 1 + (upper_x - lower_x) // step
        assert lower_x - step < B <= lower_x <= lower_x + (indices - 1) * step <= upper_x
        assert upper_x < lower_x + indices * step
        roles.append(dict(addresses=indices, first=lower_x, larger_mod9=b, smaller_mod9=a,
                          smaller_mod93024=residue[a], upper=upper_x))
    assert roles == receipt["roles"] and sum(r["addresses"] for r in roles) == 7447280

    D, weights = w["crt_weights"]((32, three, 323))
    a = sum(v * w0 for v, w0 in zip(product_classes, weights)) % D
    a = first(L, a, D)
    n = 1 + (U - a) // D
    assert (a, D, n) == (216177965505216053930993, 12013134522912, 387009786)
    assert a - D < L <= a <= a + D * (n - 1) <= U < a + D * n
    assert (U - L) // B == receipt["maximum_cofactor_width"] == 15668194388 < D
    lift_mod = D // step
    assert lift_mod == 3**17

    gates = {p: set(v) for p, v in data["signed-route.json"]["gate_data"]}
    assert B > max(gates) and all(gcd(E, p) == 1 for p in gates)
    assert set(gates) == {7, 11, 13, 17, 19, 23, 31, 37, 41, 47, 61, 79, 89}
    print("all legal pairs have unit denominators at", len(gates), "gate primes")

    samples = []
    for role in roles:
        count = role["addresses"]
        for start in (0, count - 256):
            assert count > 512
            hits = []
            for i in range(start, start + 256):
                x = role["first"] + step * i
                y0 = y_first[role["larger_mod9"]]
                lo, hi = max(x + 1, y0, ceil(L, x)), U // x
                assert (a - x * y0) % step == 0
                z0 = ((a - x * y0) // step) * pow(x, -1, lift_mod) % lift_mod
                z_lo, z_hi = ceil(lo - y0, step), (hi - y0) // step
                j_lo, j_hi = ceil(z_lo - z0, lift_mod), (z_hi - z0) // lift_mod
                assert j_hi - j_lo <= 0
                if j_lo <= j_hi:
                    y = y0 + step * (z0 + j_lo * lift_mod)
                    u = x * y
                    e = E * u
                    assert lo <= y <= hi and (u - a) % D == 0
                    assert el <= e <= eu and e % 32 == sign and e % three == e3 and u % 323 == 1
                    hits.append(dict(i=i, x=x, y=y, cofactor_interval=[lo, hi], stock_product_gcd=gcd(u, stock),
                                     original_division_remainder=N % e,
                                     square_gate_failures=[p for p in gates if s * u % p not in gates[p]]))
            samples.append(dict(class_mod93024=role["smaller_mod93024"], index_interval=[start, start + 256],
                                geometric_hits=hits))
    assert samples == receipt["samples"] and 256 * len(samples) == 2048
    hit, = [hit for block in samples for hit in block["geometric_hits"]]
    assert hit["x"] == 53 * 5599078189 and hit["y"] == 463 * 1580186767
    print("2048 independent first lifts, one geometric composite pair", hit)

    # Repartition the nine nonconstant tests across two different wheels.
    allowed = {p: {i for i in range(p) if s * (a + D * i) % p in good} for p, good in gates.items()}
    for p, exact in ((17, 12), (19, 5)):
        assert D % p == 0 and s * a % p == exact and allowed[p] == set(range(p))
    left, right = (11, 31, 37, 61, 79), (23, 41, 47, 89)
    m, left_rows = w["build_wheel"](left, allowed)
    q, right_rows = w["build_wheel"](right, allowed)
    nine = w["sweep"](m, left_rows, q, right_rows, n)
    assert len(nine) == 6343 and nine == w["sweep"](q, right_rows, m, left_rows, n)
    completed = [i for i in nine if all(i % p in allowed[p] for p in (7, 13))]
    assert len(completed) == 5042
    compact = w["compact"]
    assert digest(compact(completed)) == old["candidate_index_sha256"] == receipt["candidate_index_sha256"]
    stream = sha256()
    for i in completed:
        u = a + D * i
        e = E * u
        assert el <= e <= eu and e % 32 == sign and e % three == e3 and u % 323 == 1
        assert all(s * u % p in good for p, good in gates.items())
        g, rem = gcd(stock, u), stock % u
        assert g == 1 and rem != 0 and N % e != 0
        stream.update(compact([i, g, rem]))
    assert stream.hexdigest() == old["stock_test_sha256"] == receipt["stock_test_sha256"]
    print("alternate wheels", (m, len(left_rows)), (q, len(right_rows)))
    print("6343 -> 5042 -> zero stock divisors and zero integral quotients")
    print("candidate digest", digest(compact(completed)))
    print("stock test digest", stream.hexdigest())
    print("PASS block31 pair and previous singleton exhaust only the pinned key")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, required=True)
    p.add_argument("--receipt", type=Path, required=True)
    p.add_argument("--prior-checker", type=Path, required=True)
    p.add_argument("--prior-audit", type=Path, required=True)
    args = p.parse_args()
    run(args.inputs, args.receipt, args.prior_checker, args.prior_audit)

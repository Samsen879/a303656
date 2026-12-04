#!/usr/bin/env python3
"""Verify X3b from its data alone with the Python standard library."""
import argparse
import csv
import json
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_FIELDS = ["M", "p", "Nmax", "(M+1)/2", "ok"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def trial_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def parse_factors(raw):
    require(isinstance(raw, list), "expected a factorization")
    factors = []
    previous = 1
    for spelling, exponent in raw:
        p = int(spelling)
        require(str(p) == spelling and p > previous, f"unordered or invalid factor {p}")
        require(type(exponent) is int and exponent > 0, f"invalid exponent for {p}")
        factors.append((p, exponent))
        previous = p
    return factors


def verify_prime_proofs(raw):
    entries = sorted((int(p), proof) for p, proof in raw.items())
    require(entries and entries[0] == (2, None), "proof for 2 missing")
    proved = {2}
    for p, (spelling, raw_factors) in entries[1:]:
        factors = parse_factors(raw_factors)
        require(p > 2 and p not in proved and str(p) in raw, f"invalid proof key for {p}")
        require(all(q in proved for q, _ in factors), f"unproved divisor of {p}-1")
        require(prod(q ** e for q, e in factors) == p - 1, f"wrong factorization of {p}-1")
        a = int(spelling)
        require(1 < a < p and pow(a, p - 1, p) == 1, f"invalid Lucas witness for {p}")
        for q, _ in factors:
            require(gcd(pow(a, (p - 1) // q, p) - 1, p) == 1, f"short witness order for {p}")
        proved.add(p)
    return proved


def verify_orbits(m, triples):
    require(triples and triples[0] == (0, 1, 1), f"M={m}: double-diagonal orbit missing")
    require(triples == sorted(set(triples)), f"M={m}: rows not strictly sorted")
    covered = set()
    target = set(combinations_with_replacement(range(m), 2)) - {(0, 1)}
    for b, c, d in triples[1:]:
        require(b == 1 and (c, d) in target, f"M={m}: invalid triple {(b,c,d)}")
        first, second = (0, 1), (c, d)
        orbit = set()
        for (a, z), other in ((first, second), (second, first)):
            if a == z:
                continue
            for anchor, end in ((a, z), (z, a)):
                inverse = pow((end - anchor) % m, -1, m)
                transformed = tuple(sorted((v - anchor) * inverse % m for v in other))
                orbit.add(transformed)
        require((c, d) == min(orbit), f"M={m}: noncanonical row {(b,c,d)}")
        require(covered.isdisjoint(orbit), f"M={m}: overlapping orbits")
        covered.update(orbit)
    require(covered == target, f"M={m}: incomplete orbit coverage")


def cyclic_exact_norm(m, b, c, d):
    # Use Z[X]/(X^M-1) so factors stay sparse before reducing by Phi_M.
    product = [1] + [0] * (m - 1)
    for j in range(1, m):
        u, v, w = j * b % m, j * c % m, j * d % m
        product = [product[i] + product[i - u] - product[i - v] - product[i - w]
                   for i in range(m)]
    require(len(set(product[1:])) == 1, "conjugate product is not constant modulo Phi_M")
    return product[0] - product[1]


def split_moduli(m, bound):
    product = 1
    # The search uses primes just below 2^31. Use distinct ones above 2^30.
    q = ((1 << 30) // (2 * m) + 1) * (2 * m) + 1
    while product <= bound:
        if trial_prime(q):
            root = 1
            base = 1
            while root == 1:
                base += 1
                root = pow(base, (q - 1) // m, q)
            require(pow(root, m, q) == 1, "bad order for split modulus")
            powers = [pow(root, j, q) for j in range(m)]
            evaluations = [tuple(powers[k * j % m] for j in range(1, m))
                           for k in range(m)]
            product *= q
            yield q, product, evaluations
        q += 2 * m


def verify_norms(m, rows, samples_only):
    degree = m - 1
    ranges = {}
    groups = {}
    for b, c, d, n, _ in rows:
        coeff = Counter((0, b))
        coeff.subtract((c, d))
        square_sum = sum(value * value for value in coeff.values())
        # Parseval and AM-GM give norm <= (M * sum(coeff^2)/(M-1))^((M-1)/2).
        if square_sum not in ranges:
            h = degree // 2
            ranges[square_sum] = (m * square_sum) ** h // degree ** h
        require(0 < n <= ranges[square_sum], f"M={m} triple {(b,c,d)}: norm outside bound")
        groups.setdefault(ranges[square_sum], []).append((b, c, d, n))

    chosen = {0, len(rows) // 4, len(rows) // 2, len(rows) * 3 // 4, len(rows) - 1}
    chosen.add(max(range(len(rows)), key=lambda i: rows[i][3]))
    for i in sorted(chosen):
        b, c, d, n, _ = rows[i]
        require(cyclic_exact_norm(m, b, c, d) == n,
                f"M={m} triple {(b,c,d)}: independent exact norm mismatch")
    if not samples_only:
        for q, product, values in split_moduli(m, max(groups)):
            for bound, records in list(groups.items()):
                for b, c, d, n in records:
                    result = 1
                    for x, y, z in zip(values[b], values[c], values[d]):
                        result = result * (1 + x - y - z) % q
                    require(result == n % q, f"M={m} triple {(b,c,d)}: mismatch mod {q}")
                if product > bound:
                    del groups[bound]
    return len(chosen)


def find_root(m, p):
    exponent = (p - 1) // m
    for a in range(2, p):
        root = pow(a, exponent, p)
        if root != 1:
            require(pow(root, m, p) == 1, f"M={m} p={p}: bad subgroup generator")
            return root
    raise ValueError(f"M={m} p={p}: no subgroup generator")


def check_maximum(m, p, root):
    # Each nonzero ratio t gives one ordered pair for a fixed z in (1+t)mu_M.
    # The ratios t and t^-1 have the same tag because t^M=1.
    tags = Counter({pow(2, m, p): 1})
    power = 1
    for _ in range((m - 1) // 2):
        power = power * root % p
        tag = pow((1 + power) % p, m, p)
        require(tag != 0, f"M={m} p={p}: unexpected -1 in the subgroup")
        tags[tag] += 2
    require(sum(tags.values()) == m, "ratio multiplicity mismatch")
    return max(tags.values())


def ordered_pairs(m, p, root):
    subgroup = sorted(pow(root, j, p) for j in range(m))
    return subgroup, Counter((x + y) % p for x in subgroup for y in subgroup if (x + y) % p)


def verify(directory, max_m, samples_only):
    results = json.loads((directory / "results.json").read_text(encoding="utf-8"))
    expected_m = [m for m in range(5, max_m + 1) if trial_prime(m)]
    require([entry["M"] for entry in results] == expected_m, "missing or extra M in results")
    norm_dir = directory / "norms"
    require({p.name for p in norm_dir.glob("M*.json")} == {f"M{m}.json" for m in expected_m},
            "missing or extra norm files")
    proofs = verify_prime_proofs(json.loads((directory / "prime_proofs.json").read_text()))
    with (directory / "exceptional_primes.csv").open(newline="") as stream:
        csv_file = csv.reader(stream)
        require(next(csv_file) == CSV_FIELDS, "unexpected CSV header")
        csv_rows = list(csv_file)
    expected_csv = []
    expected_violations = []
    certified, unknown, refuted = [], [], []
    norm_samples = 0
    brute_points = 0
    for result in results:
        m = result["M"]
        data = json.loads((norm_dir / f"M{m}.json").read_text())
        require(data["M"] == m and data["columns"] == ["b", "c", "d", "norm", "factorization"],
                f"M={m}: bad norm file schema")
        rows = []
        unique_norms = {}
        for b, c, d, spelling, raw in data["rows"]:
            n = int(spelling)
            require(str(n) == spelling, f"M={m}: invalid norm encoding")
            require(n not in unique_norms or unique_norms[n] == raw, f"M={m}: conflicting factors")
            unique_norms[n] = raw
            rows.append((b, c, d, n, raw))
        verify_orbits(m, [(b, c, d) for b, c, d, _, _ in rows])
        norm_samples += verify_norms(m, rows, samples_only)

        missing = []
        all_factors = set()
        for n, raw in sorted(unique_norms.items()):
            if raw is None:
                missing.append(str(n))
                continue
            factors = parse_factors(raw)
            require(prod(p ** e for p, e in factors) == n, f"M={m}: incorrect factor product of {n}")
            all_factors.update(p for p, _ in factors)
        uncertified_factors = sorted(all_factors - proofs)
        exceptional = sorted(p for p in all_factors & proofs if p % m == 1 and p % 4 == 3)
        select_brute = set()
        if exceptional:
            select_brute.update((exceptional[0], exceptional[len(exceptional) // 2], exceptional[-1]))
            select_brute.add(int(result["worst_exceptional"][1]))

        limit = (m + 1) // 2
        violations = 0
        worst = None
        for p in exceptional:
            root = find_root(m, p)
            maximum = check_maximum(m, p, root)
            require(maximum >= 3, f"M={m} p={p}: exceptional prime has no collision")
            worst = max(worst or (0, 0), (maximum, p))
            ok = maximum <= limit
            expected_csv.append([str(m), str(p), str(maximum), str(limit), str(ok).lower()])
            if p in select_brute or not ok:
                group, counts = ordered_pairs(m, p, root)
                require(max(counts.values()) == maximum, f"M={m} p={p}: full ordered-pair mismatch")
                brute_points += 1
                if not ok:
                    z = min(z for z, count in counts.items() if count == maximum)
                    pairs = [[x, y] for x in group for y in group if (x + y) % p == z]
                    expected_violations.append({"M": m, "p": str(p), "z": str(z), "pairs": pairs})
                    violations += 1

        status = "REFUTED" if violations else "UNKNOWN" if missing or uncertified_factors else "CERTIFIED"
        expected_result = {
            "M": m, "status": status, "orbits": len(rows), "distinct_norms": len(unique_norms),
            "max_norm": str(max(unique_norms)), "unfactored_norms": missing,
            "unproved_factors": list(map(str, uncertified_factors)),
            "exceptional_primes_checked": len(exceptional),
            "largest_p_checked": str(max(exceptional, default=0)),
            "worst_exceptional": [worst[0], str(worst[1])] if worst else None,
            "violations": violations,
        }
        require(result == expected_result, f"M={m}: summary disagrees with arithmetic")
        {"CERTIFIED": certified, "UNKNOWN": unknown, "REFUTED": refuted}[status].append(m)
        print(f"M={m} {status} norms={len(rows)} E_checked={len(exceptional)}", flush=True)
    require(csv_rows == expected_csv, "exceptional prime CSV is incomplete or incorrect")
    violations_file = json.loads((directory / "violations.json").read_text())
    require(violations_file == expected_violations, "counterexample file is incomplete or incorrect")
    print(json.dumps({
        "certified": certified, "unknown": unknown, "refuted": refuted,
        "all_norms_verified": not samples_only, "exact_cyclic_norm_samples": norm_samples,
        "prime_proofs": len(proofs), "exceptional_fields_checked": len(expected_csv),
        "full_ordered_pair_controls": brute_points,
    }, separators=(",", ":")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=HERE)
    parser.add_argument("--max-m", type=int, default=211)
    parser.add_argument("--samples-only", action="store_true", help="Skip the full modular norm audit")
    arguments = parser.parse_args()
    require(5 <= arguments.max_m <= 211, "scope must be between 5 and 211")
    verify(arguments.directory, arguments.max_m, arguments.samples_only)

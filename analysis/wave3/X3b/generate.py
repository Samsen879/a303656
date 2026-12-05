#!/usr/bin/env python3
"""Generate exact X3b norm tables, prime proofs, and exceptional-field checks."""
import argparse
import csv
import json
import shutil
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
FLINT_FACTOR = (
    'import sys; from flint import fmpz; n = int(sys.argv[1]); '
    'print(str(n) + ":", *(p for p, e in fmpz(n).factor() for _ in range(e)))'
)
PARI_FACTOR = (
    'setrand(1); m=factorint({n}); print1({n}, ":"); '
    'for(i=1,matsize(m)[1],for(j=1,m[i,2],print1(" ",m[i,1]))); print(); quit();\n'
)
CSV_FIELDS = ["M", "p", "Nmax", "(M+1)/2", "ok"]


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factor(n, seconds, flint_seconds, pari_seconds):
    if n == 1:
        return []
    programs = [(["factor", str(n)], None, seconds)]
    if flint_seconds:
        programs.append(([sys.executable, "-c", FLINT_FACTOR, str(n)], None, flint_seconds))
    if pari_seconds:
        programs.append((["gp", "-q", "-f", "-s", "64000000"], PARI_FACTOR.format(n=n), pari_seconds))
    for program, source, timeout in programs:
        try:
            raw = subprocess.check_output(program, input=source, text=True, timeout=timeout)
        except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
            continue
        number, terms = raw.strip().split(":")
        if int(number) != n:
            raise ValueError(f"factor reported the wrong input for {n}")
        factors = sorted(Counter(int(term) for term in terms.split()).items())
        if prod(p ** exponent for p, exponent in factors) != n:
            raise ValueError(f"incomplete product for {n}")
        return [[str(p), exponent] for p, exponent in factors]
    return None


def certify_primes(primes, proofs, factor_integer, pool):
    # Complete factorization of p-1 and one Lucas witness prove each p.
    # The verifier checks the recursive proof down to the literal prime 2.
    failing = set()
    pending = set(primes) - proofs.keys()
    recorded = {}
    while pending:
        stage = sorted(pending)
        pending.clear()
        results = pool.map(lambda p: factor_integer(p - 1), stage)
        for p, factors in zip(stage, results):
            if factors is None:
                failing.add(p)
                continue
            recorded[p] = factors
            pending.update(int(q) for q, _ in factors)
        pending.difference_update(proofs.keys() | recorded.keys() | failing)
    for p, factors in sorted(recorded.items()):
        if any(int(q) not in proofs for q, _ in factors):
            failing.add(p)
            continue
        divisors = [int(q) for q, _ in factors]
        for a in range(2, min(p, 10_000)):
            if pow(a, p - 1, p) == 1 and all(
                gcd(pow(a, (p - 1) // q, p) - 1, p) == 1 for q in divisors
            ):
                proofs[p] = [str(a), factors]
                break
        else:
            failing.add(p)
    return failing


def subgroup(m, p):
    for a in range(2, p):
        root = pow(a, (p - 1) // m, p)
        if root != 1:
            group = sorted(pow(root, j, p) for j in range(m))
            if len(set(group)) != m:
                raise ValueError(f"wrong subgroup order at M={m} p={p}")
            return group
    raise ValueError("no generator")


def point(m, p):
    # A ratio t contributes for exactly the coset of 1+t, tagged by its M-th power.
    counts = Counter(pow(1 + t, m, p) for t in subgroup(m, p))
    if 0 in counts:
        raise ValueError("unexpected -1 in subgroup")
    return max(counts.values())


def atomic_write(path, body):
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(body, encoding="utf-8")
    temporary.replace(path)


def write_norms(path, m, rows):
    fields = '["b","c","d","norm","factorization"]'
    encoded = ",\n".join(json.dumps(row, separators=(",", ":")) for row in rows)
    atomic_write(path, f'{{"M":{m},"columns":{fields},"rows":[\n{encoded}\n]}}\n')


def write_snapshots(output, summaries, points, proofs, counterexamples):
    atomic_write(output / "results.json", json.dumps(summaries, indent=2) + "\n")
    atomic_write(output / "prime_proofs.json", json.dumps(
        {str(p): proof for p, proof in sorted(proofs.items())}, separators=(",", ":")
    ) + "\n")
    atomic_write(output / "violations.json", json.dumps(counterexamples, indent=2) + "\n")
    dest = output / "exceptional_primes.csv"
    temp = dest.with_name(dest.name + ".tmp")
    with temp.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(CSV_FIELDS)
        writer.writerows(points)
    temp.replace(dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-m", type=int, default=211)
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--factor-seconds", type=float, default=2)
    parser.add_argument("--flint-seconds", type=float, default=0, help="Per-input python-flint retry cap")
    parser.add_argument("--pari-seconds", type=float, default=0, help="Per-input PARI/GP retry cap")
    parser.add_argument("--output", type=Path, default=HERE)
    parser.add_argument("--binary", type=Path, default=HERE / "normgen")
    parser.add_argument("--resume", action="store_true", help="Reuse existing complete factors and proofs")
    args = parser.parse_args()
    if not 5 <= args.max_m <= 211 or args.jobs < 1 or args.factor_seconds <= 0 or min(args.flint_seconds, args.pari_seconds) < 0:
        parser.error("invalid range, worker count, or factor timeout")
    if args.pari_seconds and not shutil.which("gp"):
        parser.error("--pari-seconds requires gp on PATH")
    if args.flint_seconds:
        import flint  # Check the optional dependency before starting work.

    def factor_integer(n):
        return factor(n, args.factor_seconds, args.flint_seconds, args.pari_seconds)

    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    norms = output / "norms"
    norms.mkdir(exist_ok=True)
    cache = {}
    proofs = {2: None}
    if args.resume:
        for path in sorted(norms.glob("M*.json")):
            for _, _, _, n, factors in json.loads(path.read_text())["rows"]:
                if factors is not None:
                    cache[int(n)] = factors
        proof_path = output / "prime_proofs.json"
        if proof_path.exists():
            proofs.update({int(p): proof for p, proof in json.loads(proof_path.read_text()).items()})

    summaries = []
    points = []
    counterexamples = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for m in filter(small_prime, range(5, args.max_m + 1)):
            lines = subprocess.check_output([str(args.binary.resolve()), str(m)], text=True).splitlines()
            triples = [tuple(map(int, line.split())) for line in lines]
            unique = {n for _, _, _, n in triples}
            needed = sorted(unique - cache.keys())
            discovered = dict(zip(needed, pool.map(factor_integer, needed)))
            cache.update((n, factors) for n, factors in discovered.items() if factors is not None)
            missing = sorted(n for n in unique if n not in cache)
            rows = [[b, c, d, str(n), cache.get(n)] for b, c, d, n in triples]
            write_norms(norms / f"M{m}.json", m, rows)

            primes = {int(p) for n in unique if n in cache for p, _ in cache[n]}
            uncertified_factors = sorted(certify_primes(primes, proofs, factor_integer, pool) & primes)
            exceptional = sorted(p for p in primes if p in proofs and p % m == 1 and p % 4 == 3)
            limit = (m + 1) // 2
            worst = (2, 0)
            violations = 0
            for p in exceptional:
                maximum = point(m, p)
                worst = max(worst, (maximum, p))
                ok = maximum <= limit
                points.append([m, p, maximum, limit, str(ok).lower()])
                if not ok:
                    group = subgroup(m, p)
                    counts = Counter((x + y) % p for x in group for y in group if (x + y) % p)
                    z = min(z for z, count in counts.items() if count == maximum)
                    pairs = [[x, y] for x in group for y in group if (x + y) % p == z]
                    counterexamples.append({"M": m, "p": str(p), "z": str(z), "pairs": pairs})
                    violations += 1
            status = ("REFUTED" if violations else
                      "UNKNOWN" if missing or uncertified_factors else "CERTIFIED")
            info = {
                "M": m, "status": status, "orbits": len(rows), "distinct_norms": len(unique),
                "max_norm": str(max(unique)), "unfactored_norms": list(map(str, missing)),
                "unproved_factors": list(map(str, uncertified_factors)),
                "exceptional_primes_checked": len(exceptional),
                "largest_p_checked": str(max(exceptional, default=0)),
                "worst_exceptional": ([worst[0], str(worst[1])] if exceptional else None),
                "violations": violations,
            }
            summaries.append(info)
            write_snapshots(output, summaries, points, proofs, counterexamples)
            print(f"{m}: {status} orbits={len(rows)} missing={len(missing)} "
                  f"unproved={len(uncertified_factors)} E={len(exceptional)} worst={worst}", flush=True)


if __name__ == "__main__":
    main()

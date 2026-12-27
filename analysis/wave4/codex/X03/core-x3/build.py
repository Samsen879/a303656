"""Fixed three-target exact witness builder. Requires GNU factor."""
from collections import Counter
from functools import lru_cache
import json
from math import isqrt
from pathlib import Path
import subprocess
from time import monotonic

PIN = 191900462675400155110
MODULUS = 1802509632
TARGETS = (PIN, PIN - MODULUS, PIN + MODULUS)


@lru_cache(maxsize=None)
def factor(n):
    if n == 1:
        return Counter()
    try:
        result = subprocess.run(
            ["factor", str(n)], capture_output=True, text=True,
            timeout=20, check=True,
        )
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
        return None
    return Counter(map(int, result.stdout.split(":")[1].split()))


def times(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def split_norm(p):
    nonresidue = next(a for a in range(2, p) if pow(a, (p-1)//2, p) == p-1)
    x = pow(nonresidue, (p-1)//4, p)
    a, b = p, x
    while b*b > p:
        a, b = b, a % b
    c = isqrt(p-b*b)
    if c*c+b*b != p:
        raise ValueError("Cornacchia failed")
    return b, c


proofs = {2: [0, []]}


def prove_prime(p):
    if p in proofs:
        return True
    factors = factor(p-1)
    if factors is None or not all(prove_prime(q) for q in factors):
        return False
    for a in range(2, min(p, 1000)):
        if pow(a, p-1, p) == 1 and all(pow(a, (p-1)//q, p) != 1 for q in factors):
            proofs[p] = [a, sorted(factors.items())]
            return True
    return False


def certify(residual, small_primes):
    if residual == 0:
        return ["zero"]
    for p in small_primes:
        if residual % p == 0:
            q, e = residual, 0
            while q % p == 0:
                q, e = q//p, e+1
            if e % 2 and prove_prime(p):
                return ["bad", p, e]
    factors = factor(residual)
    if factors is None:
        return ["unknown"]
    for p, e in sorted(factors.items()):
        if p % 4 == 3 and e % 2:
            if prove_prime(p):
                return ["bad", p, e]
            return ["unknown"]
    z = (1, 0)
    for p, e in factors.items():
        if p % 4 == 3:
            z = times(z, (p**(e//2), 0))
        else:
            w = (1, 1) if p == 2 else split_norm(p)
            for _ in range(e):
                z = times(z, w)
    assert sum(a*a for a in z) == residual
    return ["norm", *sorted(map(abs, z))]


def main():
    start = monotonic()
    small_primes = [p for p in range(3, 512, 4)
                    if all(p % d for d in range(2, isqrt(p)+1))]
    tables = []
    for n in TARGETS:
        assert n % MODULUS == 1646879206
        shifts = {}
        for c in range(n.bit_length()):
            for d in range(n.bit_length()):
                s = pow(3, c) + pow(5, d)
                if s <= n:
                    shifts.setdefault(s, []).append((c, d))
        rows = [[s, shifts[s], certify(n-s, small_primes)] for s in sorted(shifts)]
        tables.append({"n": n, "verdicts": [row[2] for row in rows]})
        L = len(rows)
        for name, indices in [
            ("early", range(32)),
            ("even", (i*(L-1)//31 for i in range(32))),
            ("boundary", range(L-32, L)),
            ("full", range(L)),
        ]:
            indices = list(indices)
            print(n, name, len(indices), dict(Counter(rows[i][2][0] for i in indices)),
                  "first", next(((i+1, rows[i]) for i in indices if rows[i][2][0] in
                                 ("norm", "zero")), None), flush=True)
    directory = Path(__file__).resolve().parent
    for name, rows in [("verdicts.jsonl", tables), ("primes.jsonl", sorted(proofs.items()))]:
        with (directory / name).open("w") as stream:
            for row in rows:
                print(json.dumps(row, separators=(",", ":")), file=stream)
    print(f"factor cache: {factor.cache_info()}; seconds: {monotonic()-start:.3f}")


if __name__ == "__main__":
    main()

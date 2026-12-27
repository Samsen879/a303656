"""Verify the certificate without importing the builder or factoring a residual."""
import hashlib
import json
from math import isqrt
from pathlib import Path


def powers_at_most(base, n):
    value = 1
    while value <= n:
        yield value
        value *= base


def main():
    certificate = json.loads(Path(__file__).with_name("certificate.json").read_text())
    n, a, b = (certificate[key] for key in ("n", "a", "b"))
    assert n > 1 and n % 1802509632 == 1646879206 and min(a, b) >= 0
    c, d = certificate["c"], certificate["d"]
    assert min(c, d) >= 0
    t = 3**c+5**d
    assert t+a*a+b*b == n
    records = certificate["top_failures"]
    assert len(records) == 32 and len({r["p"] for r in records}) == 32
    claimed = []
    for r in records:
        c, d, p = r["c"], r["d"], r["p"]
        assert min(c, d) >= 0 and p >= 3 and p % 4 == 3
        assert all(p % q for q in range(2, isqrt(p)+1))
        s = 3**c+5**d
        assert s < n and (n-s) % (p*p) == p
        claimed.append(s)
    assert len(set(claimed)) == 32 and claimed == sorted(claimed, reverse=True)
    bottom = claimed[-1]
    assert t < bottom
    largest = set()
    pairs = 0
    for x in powers_at_most(3, n-1):
        for y in powers_at_most(5, n-x):
            pairs += 1
            if x+y >= bottom:
                largest.add(x+y)
    assert largest == set(claimed)
    assert certificate["left"] == claimed[0] and certificate["left"] < n < certificate["right"]
    assert 2**1200 <= certificate["left"] < certificate["right"] <= 2**1201
    print(f"1 target, {len(str(n))} digits, {pairs} legal pairs enumerated")
    print(f"target decimal SHA-256: {hashlib.sha256(str(n).encode()).hexdigest()}")
    print(f"representation shift={t}; top distinct shifts=32, all exact valuation one")
    print("witness primes in descending shift order:", ", ".join(str(r["p"]) for r in records))


if __name__ == "__main__":
    main()

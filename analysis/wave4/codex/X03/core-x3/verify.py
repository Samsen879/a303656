"""Independent complete-triangle checker. No factor command or third-party imports."""
from collections import Counter
from functools import lru_cache
import json
from math import prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_lines(name):
    with (ROOT / name).open() as stream:
        return [json.loads(line) for line in stream]


@lru_cache(maxsize=None)
def prime(p):
    a, factors = proofs[p]
    if p == 2:
        assert (a, factors) == (0, [])
        return
    assert p > 2 and p % 2 and 1 < a < p
    assert factors and len({q for q, _ in factors}) == len(factors)
    assert all(2 <= q < p and e > 0 for q, e in factors)
    assert prod(q**e for q, e in factors) == p-1
    assert pow(a, p-1, p) == 1
    for q, _ in factors:
        prime(q)
        assert pow(a, (p-1)//q, p) != 1


def menu(n):
    shifts = {}
    c, x = 0, 1
    while x + 1 <= n:
        d, y = 0, 1
        while x + y <= n:
            shifts.setdefault(x+y, []).append((c, d))
            d, y = d+1, y*5
        c, x = c+1, x*3
    return sorted(shifts.items())


def main():
    tables = read_lines("verdicts.jsonl")
    pin, step = 191900462675400155110, 1802509632
    assert [entry["n"] for entry in tables] == [pin, pin-step, pin+step]
    for entry, expected in zip(tables, [(0, 0, 2, 45), (2, 0, 1, 79), (2, 1, 2, 65)]):
        n, verdicts = entry["n"], entry["verdicts"]
        rows = menu(n)
        assert n % step == 1646879206 and len(rows) == len(verdicts) == 1286
        assert sum(len(pairs) for _, pairs in rows) == 1287
        assert [s for s, pairs in rows if len(pairs) == 2] == [28]
        codes = []
        for (s, _), proof in zip(rows, verdicts):
            code, *data = proof
            codes.append(code)
            r = n-s
            if code == "norm":
                a, b = data
                assert a >= 0 and b >= 0 and r > 0 and a*a+b*b == r
            elif code == "bad":
                p, e = data
                assert r > 0 and p % 4 == 3 and e > 0 and e % 2 == 1
                prime(p)
                power = p**e
                assert r % power == 0 and r % (p*power) != 0
            elif code == "zero":
                assert not data and r == 0
            else:
                assert code == "unknown" and not data and r > 0
        summary = Counter(codes)
        assert summary["zero"] == summary["unknown"] == 0
        early = codes[:32]
        even = [codes[i*(len(codes)-1)//31] for i in range(32)]
        boundary = codes[-32:]
        assert tuple(part.count("norm") for part in (early, even, boundary, codes)) == expected
        ranks = [i+1 for i, code in enumerate(codes) if code == "norm"]
        assert ranks[-1] == (1265 if n == pin+step else 1279)
        if n == pin:
            assert ranks[0] == 378
            assert rows[377] == (94152944452, [(23, 10)])
            assert verdicts[377] == ["norm", 2999277057, 13524230097]
        print(f"n={n} pairs=1287 shifts=1286 norms={expected[-1]} "
              f"bad={summary['bad']} sample_hits={expected[:3]} first={ranks[0]} last={ranks[-1]}")


if __name__ == "__main__":
    entries = read_lines("primes.jsonl")
    proofs = dict(entries)
    assert len(entries) == len(proofs)
    main()

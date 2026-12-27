"""Replay exactly two targets, using literal factors and no target scan."""

from itertools import product
from math import isqrt, prod
from pathlib import Path

TARGETS = (30050950, 30050952)


def factor(n):
    assert n > 0
    factors = {}
    for p in range(2, isqrt(n) + 1):
        if p*p > n:
            break
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
    if n > 1:
        factors[n] = 1
    return factors


def kernel(factors):
    return prod(p for p, exponent in factors.items()
                if p > 3 and p % 4 == 3 and exponent % 2)


def receipt():
    lines = []
    for n in TARGETS:
        assert 3**15 + 5**10 < n < min(3**16 + 1, 5**11 + 1)
        cells = {(c, d): factor(n - 3**c - 5**d)
                 for c, d in product(range(16), range(11))}
        lines.append(f"n={n}: v3 matrix, rows c=0..15, columns d=0..10")
        for c in range(16):
            lines.append(" ".join(str(cells[c, d].get(3, 0)) for d in range(11)))
        blocks = {}
        for c, d in product(range(15), range(10)):
            factors = {}
            for i, j in product(range(2), repeat=2):
                for p, exponent in cells[c+i, d+j].items():
                    factors[p] = factors.get(p, 0) + exponent
            blocks[c, d] = kernel(factors)
        equal = []
        all_strips = list(product(range(14), range(10)))
        for c, d in all_strips:
            left, right = blocks[c, d], blocks[c+1, d]
            if left == right:
                equal.append((c, d, left))
        expected = [(8, 5, 11*103*47363)] if n == TARGETS[0] else []
        assert equal == expected
        lines.append(f"legal strips={len(all_strips)} equal={equal}")
        for c, d, _ in equal:
            for i in range(3):
                lines.append(str([(n-3**(c+i)-5**(d+j), cells[c+i, d+j])
                                  for j in range(2)]))
    assert 808**2 + 5422**2 + 3 + 1 == TARGETS[1]
    lines.append("checked 808^2 + 5422^2 + 3 + 1 = 30050952")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    text = receipt()
    path = Path(__file__).with_name("receipt.txt")
    assert path.read_text() == text
    print(text, end="")

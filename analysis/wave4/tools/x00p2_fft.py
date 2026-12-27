#!/usr/bin/env python3
"""Exact cyclic fibre counts using a radix-two number-theoretic FFT."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fibrekit

MODULUS = 998_244_353
ROOT = 3
MAX_P = 1_000_000


def transform(values, inverse=False):
    """In-place FFT in the field modulo MODULUS."""
    n = len(values)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            values[i], values[j] = values[j], values[i]

    root = pow(ROOT, -1, MODULUS) if inverse else ROOT
    width = 2
    while width <= n:
        step = pow(root, (MODULUS - 1) // width, MODULUS)
        half = width // 2
        for start in range(0, n, width):
            twiddle = 1
            for i in range(start, start + half):
                u, v = values[i], values[i + half] * twiddle % MODULUS
                values[i] = (u + v) % MODULUS
                values[i + half] = (u - v) % MODULUS
                twiddle = twiddle * step % MODULUS
        width *= 2
    if inverse:
        scale = pow(n, -1, MODULUS)
        for i, v in enumerate(values):
            values[i] = v * scale % MODULUS


def fibre_counts(p, c):
    if not 7 <= p <= MAX_P or not fibrekit.is_inert(p) or c not in fibrekit.CLASSES:
        raise ValueError("expected an inert prime <= 10^6 and a parity class")
    h3, h5 = fibrekit.periods(p)
    n = 1 << (2 * p - 2).bit_length()
    left, right = [0] * n, [0] * n
    for values, start, base, period in ((left, 3**c[0], 9, h3), (right, 5**c[1], 25, h5)):
        x = start
        for _ in range(period):
            values[x] = 1
            x = x * base % p

    transform(left)
    transform(right)
    for i in range(n):
        left[i] = left[i] * right[i] % MODULUS
    transform(left, inverse=True)
    for i in range(p - 1):
        left[i] += left[i + p]
    return left[:p]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p", type=int)
    parser.add_argument("c", choices=("00", "01", "10", "11"))
    args = parser.parse_args()
    try:
        for count in fibre_counts(args.p, tuple(map(int, args.c))):
            print(count)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

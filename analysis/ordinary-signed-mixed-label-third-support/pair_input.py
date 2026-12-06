"""Existing mod-60 pair kernels and collision counts."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import lcm
from struct import iter_unpack

from fine_input import cycle

STATES = tuple(sorted({(3**c+5**d) % 120 for c in range(1, 5) for d in (1, 2)}))
assert len(STATES) == 8


def strip(n, p):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return n, e


def valuations(m):
    m, d = strip(m, 2)
    m, i = strip(m, 3)
    _, k = strip(m, 5)
    return d, i, k


def dyadic_num(d, j, x, y):
    # Four times the kernel accompanying the dyadic coefficient in divisor_weight.
    if d:
        return 4*int(x % 4 == y % 4 == j % 4)
    if (x-y) % 4:
        return 2*int(j % 2 == x % 2)
    offset = (j-x) % 4
    if offset == 1:
        return 8
    if (x-y) % 8:
        return 2*int(offset == 0)
    return int(offset == 0) + 4*int(offset == 2)


def odd_num(p, j, x, y, deep):
    a, b = (x-j) % p == 0, (y-j) % p == 0
    if deep:
        return (6 if p == 3 else 30)*int(a and b)
    if p == 3:
        return 0 if a and b else 1 if a or b else 4
    return 20 if a and b else 9 if a or b else 4


def kernel_numerator(d, i, k, j, x, y):
    return dyadic_num(d, j, x, y)*odd_num(3, j, x, y, i >= 2)*odd_num(5, j, x, y, k >= 2)


def compatible(d, i, k, x, y):
    return (not d or (x-y) % 8 == 0) and (not i or (x-y) % 3 == 0) and (
        not k or (x-y) % 5 == 0)


TYPES = tuple(product((0, 4), (0, 2), (0, 2)))
KERNELS = {typ: {(x, y): tuple(kernel_numerator(*typ, j, x, y) for j in range(60))
                 for x in STATES for y in STATES if x <= y and compatible(*typ, x, y)}
           for typ in TYPES}


def divisor_weight(m, d):
    return F(1, 16*m) if d == 0 else F(3, 8*m) if d >= 4 else F(0)


def packed_indicators(values, m):
    assert len(values) <= m < 2**16
    digits = bytearray(2*m)
    for v in values:
        digits[2*v] = 1
    return int.from_bytes(digits, "little")


def joint_counts(m):
    modulus = lcm(m, 15)
    left, right = defaultdict(set), defaultdict(set)
    threes, fives = cycle(3, modulus), cycle(5, modulus)
    for x in threes:
        assert x % 3 == 0 and x % m not in left[x % 5]
        left[x % 5].add(x % m)
    for x in fives:
        assert x % 5 == 0 and x % m not in right[x % 3]
        right[x % 3].add(x % m)
    encoded_left = {i: packed_indicators(v, m) for i, v in left.items()}
    encoded_right = {j: packed_indicators(v, m) for j, v in right.items()}
    counts = {}
    for x in STATES:
        packed = encoded_left[x % 5]*encoded_right[x % 3]
        words = [v for v, in iter_unpack("<H", packed.to_bytes(4*m, "little"))]
        counts[x] = [words[r]+words[r+m] for r in range(m)]
    den = len(threes)*len(fives)
    assert all(8*sum(counts[x]) == den for x in STATES)
    if m <= 31:
        lifted = lcm(m, 120)
        direct = Counter(((a+b) % m, (a+b) % 120)
                         for a, b in product(cycle(3, lifted), cycle(5, lifted)))
        assert all(counts[x][r] == direct[r, x] for r in range(m) for x in STATES)
    return counts, den



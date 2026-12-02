"""Directed fine inputs and feasibility checks from the targeted mod-120 replay."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm

from allocation_input import (
    PARITY_HIGH, PARITY_LOW, SIX_HIGH, SIX_LOW, THREE_HIGH, THREE_LOW, TOTAL_HIGH,
)
from moment_inputs import GROUP15, GROUP60, ODD4

LIGHT, HEAVY = 2, 62
CLASSES = (LIGHT, HEAVY)
CUTOFF = 128


def cycle(base, modulus):
    seen = {}
    value = 1
    while value not in seen:
        seen[value] = len(seen)
        value = base * value % modulus
    return tuple(seen)[seen[value]:]


def strip(n, p):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return n, e


def valuation_indices(m):
    odd, b = strip(m, 2)
    rest, i = strip(odd, 3)
    _, k = strip(rest, 5)
    return b, i, k


def dyadic_base(j, s, t):
    """The coefficient of the base term, in units of 1/128."""
    assert j % 2 == s % 2 == t % 2 == 0
    a, b = ((j - s) // 2) % 4, ((j - t) // 2) % 4
    gap = s - t
    if gap % 4:
        return 4 * ((a == 1 and b % 2 == 0) or (b == 1 and a % 2 == 0))
    if gap % 8:
        return 2 * (a % 2 == 0)
    if gap % 16:
        return (2, 8, 0, 0)[a]
    return (1, 8, 4, 0)[a]


def odd_kernel(p, j, s, t, deep):
    """The kernel at p, in units of 1/6 or 1/30."""
    at_s, at_t = (s - j) % p == 0, (t - j) % p == 0
    if deep:
        return (6 if p == 3 else 30) * (at_s and at_t)
    if p == 3:
        return 0 if at_s and at_t else 1 if at_s or at_t else 4
    return 20 if at_s and at_t else 9 if at_s or at_t else 4


def kernel(m, indices, j, s, t):
    b, i, k = indices
    if b:
        two = F(3, 8 * m) * (j % 8 == s % 8 == t % 8)
    else:
        two = F(dyadic_base(j, s, t), 128 * m)
    return two * F(odd_kernel(3, j, s, t, i >= 2), 6) * F(odd_kernel(5, j, s, t, k >= 2), 30)


def allowed(indices):
    b, i, k = indices
    return (b == 0 or b >= 5) and i != 1 and k != 1


def joint_counts(m):
    modulus = lcm(m, 240)
    left, right = cycle(3, modulus), cycle(5, modulus)
    cells = defaultdict(Counter)
    for a, b in product(left, right):
        shift = a + b
        cells[shift % m][shift % 240] += 1
    denominator = len(left) * len(right)
    phase_counts = Counter()
    for counts in cells.values():
        phase_counts.update(counts)
    native = {((3**c + 5**d) % 240) for c, d in product(range(1, 5), repeat=2)}
    assert set(phase_counts) == native and len(native) == 16
    assert all(16 * count == denominator for count in phase_counts.values())
    return cells, denominator


def prefix(limit):
    lower = {j: F(0) for j in CLASSES}
    used = 0
    for m in range(1, limit + 1):
        indices = valuation_indices(m)
        if not allowed(indices):
            continue
        used += 1
        cells, denominator = joint_counts(m)
        pairs = Counter()
        for counts in cells.values():
            for (s, a), (t, b) in product(counts.items(), repeat=2):
                pairs[s, t] += a * b
        for j in CLASSES:
            lower[j] += sum(mass * kernel(m, indices, j, s, t)
                            for (s, t), mass in pairs.items()) / denominator**2
    return lower, used


def first_split():
    norm_count = Counter((a*a + b*b) % 120 for a, b in product(range(120), repeat=2))
    shifts = [3**c + 5**d for c, d in product(range(1, 5), repeat=2)]
    return {j: F(sum(norm_count[(j-s) % 120] for s in shifts), 16 * 120**2)
            for j in CLASSES}


def r(k):
    if k < 0:
        return 0
    return sum((b := isqrt(k-a*a))**2 == k-a*a and b >= a
               for a in range(isqrt(k//2)+1))


def check_coarse(z, profile, mhi):
    assert all(lo <= value <= hi for (lo, hi), value in zip(GROUP60, z))
    assert all(60*(mhi*f)**2 <= value for f, value in zip(profile, z))
    for modulus, bounds in ((2, zip(PARITY_LOW, PARITY_HIGH)), (3, zip(THREE_LOW, THREE_HIGH)),
                            (6, zip(SIX_LOW, SIX_HIGH)), (15, GROUP15)):
        assert all(lo <= sum(z[r::modulus]) <= hi for r,(lo,hi) in enumerate(bounds))
    assert all(lo <= sum(z[r::4]) <= hi for r,(lo,hi) in ODD4.items())
    assert sum(z) <= TOTAL_HIGH



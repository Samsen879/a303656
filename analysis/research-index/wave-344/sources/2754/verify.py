#!/usr/bin/env python3
"""Exact finite parity obstruction and weighted tail replay."""

from fractions import Fraction as F
from itertools import product
from math import lcm
from struct import iter_unpack

from certify_order_tail import (
    MODULUS_CUTOFF,
    ORDER_CUTOFF,
    by_order,
    cycle,
    print_interval as unsigned_interval,
    weight,
)


def print_interval(name, value):
    if value < 0:
        unsigned_interval(name + " (negative, magnitude)", -value)
    else:
        unsigned_interval(name, value)


def orbit_with_parities(base, modulus):
    seen = {}
    residue = 1 % modulus
    while residue not in seen:
        seen[residue] = len(seen)
        residue = base * residue % modulus
    start = seen[residue]
    orbit = list(seen)[start:]
    if len(orbit) % 2:
        return orbit, orbit
    return orbit[start % 2::2], orbit[1-start % 2::2]


def packed_counts(left, right, modulus):
    def pack(residues):
        digits = bytearray(2*modulus)
        for residue in residues:
            digits[2*residue] = 1
        return int.from_bytes(digits, "little")

    assert min(len(left), len(right)) < 2**16
    packed = pack(left) * pack(right)
    raw = [c for c, in iter_unpack("<H", packed.to_bytes(4*modulus, "little"))]
    counts = [raw[k] + raw[k+modulus] for k in range(modulus)]
    assert sum(counts) == len(left)*len(right)
    return counts


def parity_counts(modulus):
    left = orbit_with_parities(3, modulus)
    right = orbit_with_parities(5, modulus)
    return [packed_counts(a, b, modulus) for a, b in product(left, right)]


def positive_local_forms(modulus):
    # The rows are indexed by (even, even), (even, odd), (odd, even), (odd, odd).
    atoms = parity_counts(modulus)
    rows = [[], [], [], []]
    for ee, eo, oe, oo in zip(*atoms):
        rows[0].append(ee + eo + oe + oo)
        rows[1].append(ee + eo - oe - oo)
        rows[2].append(ee - eo + oe - oo)
        rows[3].append(ee - eo - oe + oo)
    size = sum(n > 0 for n in rows[0])
    normalizer = sum(rows[0])
    assert normalizer > 0 and all(sum(row) == 0 for row in rows[1:])
    return rows, size, normalizer


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def finite_matrix():
    c0 = support_floor = weighted_envelope = F(0)
    linear = [F(0)]*3
    quadratic = [[F(0) for _ in range(3)] for _ in range(3)]
    small_quadratic = None
    for modulus in range(1, MODULUS_CUTOFF + 1):
        coefficient = weight(modulus) / modulus
        if not coefficient:
            continue
        rows, size, normalizer = positive_local_forms(modulus)
        factor = coefficient / normalizer**2
        c0 += factor * dot(rows[0], rows[0])
        support_floor += coefficient / size
        q = modulus
        while q % 3 == 0:
            q //= 3
        weighted_envelope += coefficient / len(cycle(3, q))
        for i in range(3):
            linear[i] += factor * dot(rows[0], rows[i+1])
            for j in range(i, 3):
                entry = factor * dot(rows[i+1], rows[j+1])
                quadratic[i][j] += entry
                if i != j:
                    quadratic[j][i] += entry
        if modulus == 128:
            small_quadratic = [row.copy() for row in quadratic]
    assert small_quadratic is not None
    return c0, linear, quadratic, small_quadratic, support_floor, weighted_envelope


def controls():
    # Direct exponent loops do not use the packed convolution or parity orbit splitting.
    for modulus in range(1, 34):
        left = lcm(2, len(cycle(3, modulus)))
        right = lcm(2, len(cycle(5, modulus)))
        actual = [[0]*modulus for _ in range(4)]
        start = 2*modulus  # even and past the preperiod of either finite state orbit
        for c in range(start, start + left):
            for d in range(start, start + right):
                r = (pow(3,c,modulus) + pow(5,d,modulus)) % modulus
                actual[2*(c % 2) + d % 2][r] += 1
        assert actual == parity_counts(modulus)

    # A mode-blind local collision and a nonzero first variation.
    rows,size,n = positive_local_forms(8)
    assert size == 4 and dot(rows[0], rows[2]) == 0
    rows,_,n = positive_local_forms(13)
    assert weight(13)*F(dot(rows[0], rows[2]), 13*n*n) == F(1,14976)

    # Both original shift-28 labels carry the same nonunit weight under this table.
    table = (F(5,4), F(1), F(1,2), F(5,4))
    hits = [(c,d,table[2*(c%2)+d%2]) for c in range(4) for d in range(3)
            if 3**c+5**d == 28]
    assert hits == [(1,2,F(1,2)), (3,0,F(1,2))]  # same parity, distinct original labels
    assert len(hits) == 2 and sum(row[2] for row in hits) == 1


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute")
    controls()
    center, linear, quadratic, small, support_floor, envelope = finite_matrix()
    eta = min(small[i][i] - sum(abs(small[i][j]) for j in range(3) if i != j)
              for i in range(3))
    assert eta > F(1,32)
    parity_energy = center - 32*sum(a*a for a in linear)

    # Use only the modulus and its allowed parity to add a positive infinite tail.
    cutoff = MODULUS_CUTOFF
    assert cutoff % 4 == 0
    support_floor += F(3,64*(cutoff//4 + 1)) + F(1,32*(cutoff + 1))
    pi_upper = 4*sum(F((-1)**k, (2*k+1)*d**(2*k+1))
                     for d in (2,3) for k in range(13))
    parity_cap = pi_upper**2/(64*parity_energy)
    general_cap = pi_upper**2/(64*support_floor)
    assert parity_cap < F(88927,100000)
    assert general_cap < F(891864,10**6)

    smooth, residual = by_order()
    order_exp = ORDER_CUTOFF.bit_length()-1
    assert ORDER_CUTOFF == 2**order_exp
    high = F(77,24*ORDER_CUTOFF)*(14 + F(21,5)*(2*order_exp + 6))
    weighted_tail = F(3,2)*(smooth[1] + residual[1] + high/8) - envelope
    assert 0 < weighted_tail < F(10944,10**6)

    thresholds = F(1,4), F(2,5), F(1,2)
    for i, threshold in enumerate(thresholds):
        margin = threshold*(small[i][i] + weighted_tail) - 2*(abs(linear[i]) + weighted_tail)
        assert margin > 0
        print_interval(f"pure-mode {i+1} bracket at |t|={threshold}",margin)
    finite_t = -F(1,400)
    finite_decrease = -(2*finite_t*linear[1] + finite_t**2*quadratic[1][1])
    assert F(8,10**7) < finite_decrease < F(9,10**7)
    tail_allowance = (2*abs(finite_t) + finite_t**2)*weighted_tail
    assert finite_decrease < tail_allowance

    print_interval("uniform energy prefix",center)
    for i in range(3):
        print_interval(f"linear derivative half, mode {i+1}",linear[i])
        print_interval(f"quadratic diagonal at q<=128, mode {i+1}",small[i][i])
    print_interval("Gershgorin lower bound at q<=128",eta)
    print_interval("parity-factor upper certificate",parity_cap)
    print_interval("arbitrary-period factor upper certificate",general_cap)
    print_interval("positive weighted tail upper",weighted_tail)
    print_interval("finite d-parity energy decrease for t=-1/400",finite_decrease)
    print_interval("tail increase allowance for t=-1/400",tail_allowance)
    print("PASS exact local parity counts, shift multiplicity, and obstruction certificates")


if __name__ == "__main__":
    main()

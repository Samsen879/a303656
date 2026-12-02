#!/usr/bin/env python3
"""Certify the weighted ordinary A303656 correlation tail with rational arithmetic."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from struct import iter_unpack

MODULUS_CUTOFF = 4096
ORDER_CUTOFF = 16384
PRIME_CUTOFF = 177147
SCALE = 10**24


def cycle(base, modulus):
    seen = {}
    residue = 1 % modulus
    while residue not in seen:
        seen[residue] = len(seen)
        residue = base * residue % modulus
    return list(seen)[seen[residue]:]


def probability(modulus):
    left, right = cycle(3, modulus), cycle(5, modulus)
    def pack(residues):
        digits = bytearray(2*modulus)
        for residue in residues:
            digits[2*residue] = 1
        return int.from_bytes(digits, "little")
    assert min(len(left), len(right)) < 2**16
    packed = pack(left) * pack(right)
    counts = [c for c, in iter_unpack("<H", packed.to_bytes(4*modulus, "little"))]
    return F(sum((counts[i] + counts[i+modulus])**2 for i in range(modulus)),
             (len(left)*len(right))**2)


def weight(modulus):
    if modulus % 2:
        return F(1, 16)
    if modulus % 4 == 0:
        return F(3, 8)
    return F(0)


def weighted_two_part(power):
    """The weighted reciprocal divisor sum of 2**e, given power=2**e."""
    if power == 1:
        return F(1, 16)
    return F(1, 4) - F(3, 8*power)


def prefix():
    unweighted = weighted = moment = F(0)
    for modulus in range(1, MODULUS_CUTOFF + 1):
        q = modulus
        while q % 3 == 0:
            q //= 3
        term = F(1, modulus * len(cycle(3, q)))
        w = weight(modulus)
        unweighted += term
        if w:
            weighted += w * term
            kappa = probability(modulus)
            assert kappa / modulus <= term
            moment += w * kappa / modulus
    return unweighted, weighted, moment


def least_primes():
    least = list(range(PRIME_CUTOFF + 1))
    for p in range(2, isqrt(PRIME_CUTOFF) + 1):
        if least[p] == p:
            for k in range(p*p, PRIME_CUTOFF + 1, p):
                if least[k] == k:
                    least[k] = p
    return least


def order_mod_prime(p, least):
    order = remaining = p - 1
    while remaining > 1:
        factor = least[remaining]
        while remaining % factor == 0:
            remaining //= factor
        while order % factor == 0 and pow(3, order//factor, p) == 1:
            order //= factor
    return order


def masses():
    least = least_primes()
    smooth = [1] * (ORDER_CUTOFF + 1)
    sigma = [F(1)] * (ORDER_CUTOFF + 1)
    weighted = [F(1, 16)] * (ORDER_CUTOFF + 1)
    for p in range(2, PRIME_CUTOFF + 1):
        if least[p] != p or p == 3:
            continue
        order = order_mod_prime(p, least)
        if order > ORDER_CUTOFF:
            continue
        power = p
        while pow(3, order, power*p) == 1:
            power *= p
        for n in range(order, ORDER_CUTOFF + 1, order):
            if p == 2:
                pp = 2 if n % 2 else 4 * (n & -n)
            else:
                pp = power
                k = n // order
                while k % p == 0:
                    pp *= p
                    k //= p
            smooth[n] *= pp
            factor = F(p*pp - 1, (p-1)*pp)
            sigma[n] *= factor
            if p == 2:
                weighted[n] = weighted_two_part(pp)
            else:
                weighted[n] *= factor
    return smooth, sigma, weighted


def ceil_scaled(rational):
    return -((-rational.numerator * SCALE) // rational.denominator)


def by_order():
    smooth, original, weighted = masses()
    exact = [original.copy(), weighted.copy()]
    smooth_totals = [0, 0]
    residual_totals = [0, 0]
    powers = [1]
    while powers[-1] < 3**ORDER_CUTOFF:
        powers.append(powers[-1] * (PRIME_CUTOFF + 1))
    cube = 1
    for n in range(1, ORDER_CUTOFF + 1):
        cube *= 3
        residual, remainder = divmod(cube-1, smooth[n])
        assert not remainder
        k = bisect_right(powers, residual) - 1
        assert 0 <= k < PRIME_CUTOFF
        factor = F(k, n * (PRIME_CUTOFF-k))
        for j, mass in enumerate((original, weighted)):
            order_mass = exact[j][n]
            assert order_mass >= 0
            smooth_totals[j] += ceil_scaled(order_mass / n)
            residual_totals[j] += ceil_scaled(mass[n] * factor)
            for m in range(2*n, ORDER_CUTOFF + 1, n):
                exact[j][m] -= order_mass

    for n in range(1, 9):
        q0 = 3**n - 1
        direct = [F(0), F(0)]
        for q in range(1, q0+1):
            if q0 % q == 0 and len(cycle(3, q)) == n:
                direct[0] += F(1, q)
                direct[1] += weight(q) / q
        assert [row[n] for row in exact] == direct
    return [F(v, SCALE) for v in smooth_totals], [F(v, SCALE) for v in residual_totals]


def print_interval(name, value):
    unit = 10**12
    low, rest = divmod(value.numerator*unit, value.denominator)
    def fixed(k):
        return f"{k//unit}.{k%unit:012d}"
    print(f"{name} [{fixed(low)}, {fixed(low + bool(rest))}]")


def controls():
    for m in range(1, 41):
        counts = Counter((a+b)%m for a,b in product(cycle(3,m), cycle(5,m)))
        direct = F(sum(v*v for v in counts.values()), sum(counts.values())**2)
        assert probability(m) == direct
        if m % 2:
            assert probability(2*m) == direct
    assert probability(21) == F(2, 27)
    assert probability(3)*probability(7) == F(31, 432)
    for e in range(1, 40):
        assert weighted_two_part(2**e) == sum(weight(2**j)/2**j for j in range(e+1))
        assert weighted_two_part(2**e) < F(1,8)*(2-F(1,2**e))


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact controls execute")
    controls()
    plain_prefix, weighted_prefix, partial = prefix()
    smooth, residual = by_order()
    exponent = ORDER_CUTOFF.bit_length()-1
    assert ORDER_CUTOFF == 2**exponent
    high = F(77, 24*ORDER_CUTOFF) * (14 + F(21,5)*(2*exponent+6))
    plain_tail = F(3,2)*(smooth[0]+residual[0]+high)-plain_prefix
    weighted_tail = F(3,2)*(smooth[1]+residual[1]+high/8)-weighted_prefix
    upper = partial + weighted_tail

    assert plain_tail < F(88146, 10**6)
    assert 0 < weighted_tail < F(3,8)*plain_tail
    pi_lower = 4*sum(F((-1)**k, (2*k+1)*d**(2*k+1))
                     for d in (2,3) for k in range(12))
    pi_upper = pi_lower + 4*sum(F(1, 25*d**25) for d in (2,3))
    density = pi_lower**2 / (64*upper)
    density_upper = pi_upper**2 / (64*partial)

    assert F(173417618558, 10**12) < partial
    assert upper < F(184361195934, 10**12)
    assert density > F(83646977, 10**8)
    assert density_upper < F(88925549, 10**8)
    # Public directed safe exception ceilings in PRs 2634, 2631, 2623.
    whole_window_bounds = [
        1-F(152272181617279058, 10**18),
        1-F(108749336011003550, 10**18),
        1-F(87961927757742130, 10**18),
    ]
    assert density < whole_window_bounds[0] < density_upper < min(whole_window_bounds[1:])

    print_interval("unweighted smooth order upper", smooth[0])
    print_interval("unweighted residual upper", residual[0])
    print_interval("unweighted certified tail", plain_tail)
    print_interval("weighted smooth order upper", smooth[1])
    print_interval("weighted residual upper", residual[1])
    print_interval("weighted high-order upper", high/8)
    print_interval("weighted order envelope prefix", weighted_prefix)
    print_interval("exact positive moment prefix", partial)
    print_interval("weighted moment tail upper", weighted_tail)
    print_interval("moment upper", upper)
    print_interval("Cauchy–Schwarz lower certificate", density)
    print_interval("Cauchy–Schwarz upper certificate", density_upper)
    for pr, bound in zip((2634, 2631, 2623), whole_window_bounds):
        print_interval(f"whole-window safe support #{pr}", bound)
    print("PASS joint residues, two-adic pairing, exact order recurrence, and tail arithmetic")


if __name__ == "__main__":
    main()

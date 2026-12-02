"""Retained-mass correction for a one-signed quadratic prefix."""

from fractions import Fraction as F
from itertools import product

from finite_arithmetic import integer_availability, powers
from pair_input import STATES, compatible, divisor_weight, kernel_numerator, valuations
from phase_bounds import prefix_charge
from transfer_input import CLASS, phase_tag

HEAD_CYCLE_26 = F("0.000000000105521738") + F("0.000000001100342512")
DELETED_TV_26 = F("0.000000206542271078")


def retained_mass_charge(q, weighted_score, limiting_energy, clocks, *, log_floor=None):
    """Return axis cost, retained-mass cost and their sum."""
    assert limiting_energy >= 0 and all(s <= 0 for row in weighted_score for s in row)
    B = 2**q if log_floor is None else log_floor
    axis = prefix_charge(q, weighted_score, clocks, HEAD_CYCLE_26, log_floor=B)
    surplus = (1 + F(5, B))**2 - 1
    deletion = surplus * (limiting_energy + axis)
    return axis, deletion, axis + deletion


def prefix_energy(labels, weights, r, L=None, U=None):
    """Exact nonnegative native prefix contribution at one divisor."""
    b, i, k = valuations(r)
    weight = divisor_weight(r, b)
    assert weight > 0 and i != 1 and k != 1
    typ = min(b, 4), min(i, 2), min(k, 2)
    total = F(0)
    for (s, x), (t, y) in product(labels, repeat=2):
        if (s - t) % r or not compatible(*typ, s % 120, t % 120):
            continue
        f = weights[x] * weights[y] * F(kernel_numerator(*typ, CLASS, s % 120, t % 120), 720)
        if L is not None:
            f *= F(integer_availability(L, U, max(s, t)), U - L) if s != t else 0
        total += f
    return weight * total / len(labels)**2


def native_controls(weights):
    by_tag = dict(zip(STATES, weights))
    X = F(723, 4)
    assert X // 1 == 180 and (2 * X) // 1 == 361
    for L, U in ((0, X // 1), (X // 1, (2 * X) // 1)):
        full = [(a + b, phase_tag(c, d)) for (c, a), (d, b) in product(
            enumerate(powers(3, U)), enumerate(powers(5, U)))]
        eligible = [(s, x) for s, x in full if s <= U]
        assert len(eligible) < len(full)
        assert sorted(x for s, x in eligible if s == 28) == [28, 52]
        assert (6, 86) in eligible
        assert integer_availability(L, U, U) == 1
        mass = F(len(eligible), len(full))
        for r in (1, 7, 16, 25, 81):
            raw = prefix_energy(full, by_tag, r)
            retained = prefix_energy(eligible, by_tag, r)
            physical = prefix_energy(eligible, by_tag, r, L, U)
            assert 0 <= physical <= retained <= raw / mass**2
            if r == 1:
                assert physical < retained and retained < raw / mass**2

    # The power two is sharp for a nonnegative kernel on a retained square.
    entries = {(0, 0): F(1)}
    raw = sum(entries.get((x, y), 0) for x, y in product(range(2), repeat=2)) / 4
    assert raw == F(1, 4) and 1 > raw / F(1, 2) and 1 == raw / F(1, 2)**2
    # Positive retained energy and a negative dropped square can cancel in the raw law.
    entries[1, 1] = F(-1)
    signed_raw = sum(entries.get((x, y), 0) for x, y in product(range(2), repeat=2)) / 4
    assert signed_raw == 0 and entries[0, 0] > signed_raw / F(1, 2)**2

"""Directed class-8 moment budgets at an exact lower integer bit length."""

from dataclasses import dataclass
from fractions import Fraction as F

from mass_prefix import retained_mass_charge
from phase_bounds import first_cost, prefix_charge, tail_cost
from repeat_uniform import TINY, repeat_cost

TARGET = F(217, 250)


@dataclass(frozen=True)
class EndpointBudget:
    support: F
    slack: F
    margin: F
    weighted_first: F
    unweighted_first_upper: F
    raw_prefix: F
    deletion: F
    weighted_charges: dict


def endpoint_budget(B, inputs, limiting_prefix, split, *, drop_prefix=None, first_difference=None, support_first=None, weighted_near=None, weighted_order=None, comparison_order=None):
    """Uniform for either cut with this B in blocks 15 through 21."""
    q = B.bit_length() - 1
    assert 15 <= q <= 21
    weights, scores, bases, rows, clocks = inputs
    cutoff, far_cap = split
    f, m, _, _, _ = first_cost(q, weights, log_floor=B)
    f0, m0_lower, m0, _, _ = first_cost(q, (F(1),) * 8, log_floor=B)
    assert f == f0 == F(7, 480) and 0 < m <= m0
    raw, deletion, prefix = retained_mass_charge(q, scores[2], limiting_prefix, clocks, log_floor=B)

    errors = []
    for k, (score, row) in enumerate(zip(scores, rows)):
        _, order, near = tail_cost(q, row, cutoff, log_floor=B)
        size = max(abs(s) for entries in score for s in entries)
        prefix_cost = prefix if k == 2 else prefix_charge(q, score, clocks, log_floor=B)
        if k == 0 and drop_prefix is not None:
            prefix_cost = drop_prefix
        order_cost=sum(order.values())
        if k<2 and comparison_order is not None and comparison_order[k] is not None:
            order_cost=comparison_order[k]
        if k==2 and weighted_order is not None:
            order_cost=weighted_order
        errors.append({
            "prefix": prefix_cost,
            "physical repeat": sum(repeat_cost(q, score, log_floor=B).values()),
            "phasewise order": order_cost,
            "typed harmonic": weighted_near if k == 2 and weighted_near is not None else sum(near.values()),
            "far reciprocal": F(3, 4) * size * far_cap,
            "unequal-shift analytic": TINY,
        })

    D, Z, V = bases
    drop = D - sum(errors[0].values())
    unweighted = Z + sum(errors[1].values())
    weighted = V + sum(errors[2].values())
    assert unweighted > 0 and weighted > 0
    ratio = m / m0
    if first_difference is not None:
        assert first_difference >= 0 and m0_lower > 0
        ratio = max(ratio, 1-first_difference/m0_lower)
    comparison = drop - unweighted * max(F(0), 1-ratio**2)
    support_first = m if support_first is None else support_first
    assert support_first >= m
    norm = 60 * support_first**2 / (1 + F(1, 2**40))
    return EndpointBudget(norm / weighted, norm / TARGET - weighted, comparison, support_first, m0,
                          raw, deletion, errors[2])


def first_passing_bit_length(evaluate, lo, hi):
    """Find the adjacent failing and passing envelopes of a monotone ledger."""
    assert evaluate(lo).slack <= 0 < evaluate(hi).slack
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if evaluate(mid).slack > 0:
            hi = mid
        else:
            lo = mid
    assert hi == lo + 1
    return lo, hi

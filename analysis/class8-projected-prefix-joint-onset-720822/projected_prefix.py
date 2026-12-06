"""Collision-conditioned bounds for the higher signed prefix expansion."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm, prod

from finite_arithmetic import axis_clock, integer_availability, powers
from pair_input import STATES, compatible, divisor_weight, kernel_numerator, valuations
from phase_model import PREFIX_CUTOFF
from transfer_input import CLASS, phase_tag

BASES = (3, 5, 3, 5)
HIGHER_SUBSETS = {k: tuple(combinations(range(4), k)) for k in (2, 3, 4)}


def surviving_period(indices, periods):
    return max((period for i, period in enumerate(periods) if i not in indices), default=1)


def projected_coefficients(clocks):
    """Accumulate the three higher coefficients with the collision retained."""
    total, linear, old = clocks
    new = [F(0), F(0), F(0)]
    for r in range(1, PREFIX_CUTOFF + 1):
        b, i, k = valuations(r)
        scalar = divisor_weight(r, b)
        if not scalar or i == 1 or k == 1:
            continue
        M = lcm(120, r)
        h3, p3 = axis_clock(3, M)
        h5, p5 = axis_clock(5, M)
        g3, g5 = F(10, 3)*(h3+F(p3, 4)), 5*(h5+F(p5, 4))
        G = g3, g5, g3, g5
        ell3, ell5 = axis_clock(3, r)[1], axis_clock(5, r)[1]
        assert p3 % ell3 == p5 % ell5 == 0
        periods = ell3, ell5, ell3, ell5
        for degree, subsets in HIGHER_SUBSETS.items():
            new[degree-2] += scalar * sum(
                prod(G[i] for i in indices) / surviving_period(indices, periods)
                for indices in subsets)
    assert 0 < new[0] < old[0] and 0 < new[1] < old[1] and new[2] == old[2]
    return total, linear, tuple(new)


def axis_laws(base, M, n):
    head, period = axis_clock(base, M)
    uniform = {i: F(1, period) for i in range(head, head+period)}
    counts = Counter(i if i < head else head + (i-head) % period for i in range(n))
    deviations = {i: F(counts[i], n)-uniform.get(i, 0) for i in counts.keys() | uniform.keys()}
    return tuple(uniform.items()), tuple((i, f) for i, f in sorted(deviations.items()) if f)


def native_projection_control(weights):
    # Modulo 7 the joint base-3 clock is twice as long as the collision projection.
    h, p = axis_clock(3, 840)
    assert (h, p, axis_clock(3, 7)[1]) == (1, 12, 6)
    indices = [c for c in range(h, h+p) if (pow(3, c, 7)+25-28) % 7 == 0]
    assert indices == [1, 7]
    assert [phase_tag(c, 2) for c in indices] == [28, 52]
    assert all(kernel_numerator(0, 0, 0, CLASS, (3**c+25) % 120, 28) > 0
               for c in indices)
    assert F(len(indices), p) == F(1, 6) > F(1, 12)

    X = F(723, 4)
    by_tag = dict(zip(STATES, weights))
    maximum = 2 * max(weights)**2
    for L, U in ((0, X//1), (X//1, (2*X)//1)):
        assert integer_availability(L, U, U) == 1
        n3, n5 = len(powers(3, U)), len(powers(5, U))
        for r in (7, 9):
            M = lcm(120, r)
            laws = tuple(axis_laws(base, M, n3 if base == 3 else n5) for base in BASES)
            norms = tuple(sum(abs(f) for _, f in dev) for _, dev in laws)
            periods = tuple(axis_clock(base, r)[1] for base in BASES)
            v2, v3, v5 = valuations(r)
            typ = min(v2, 4), min(v3, 2), min(v5, 2)
            allowed_terms = 0
            for subsets in HIGHER_SUBSETS.values():
                for selected in subsets:
                    total = F(0)
                    choices = [laws[i][i in selected] for i in range(4)]
                    for (a, x), (b, y), (c, z), (d, t) in product(*choices):
                        s, other = pow(3, a, M)+pow(5, b, M), pow(3, c, M)+pow(5, d, M)
                        if (s-other) % r or not compatible(*typ, s % 120, other % 120):
                            continue
                        value = F(kernel_numerator(*typ, CLASS, s % 120, other % 120), 720)
                        total -= x*y*z*t*value*by_tag[phase_tag(a, b)]*by_tag[phase_tag(c, d)]
                    cap = maximum * prod(norms[i] for i in selected) / surviving_period(selected, periods)
                    assert abs(total) <= cap
                    allowed_terms += int(total != 0)
            assert allowed_terms > 0
            if r == 9:
                assert periods[0] == 1 and laws[0][1][0][0] == 0 and laws[0][1][1][0] == 1

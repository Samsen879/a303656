#!/usr/bin/env python3
"""Replay the exact finite/limit bounds and the native 223/727 checks."""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import lcm, prod
from pathlib import Path

from clock_width import (Gate, condition, exact_exclusion, make_certificate,
                         pair_weight, strip_private_digits, verify_certificate)
from rectangular import (Cutoff, ceil_log2, error_budget, occurrences,
                         periodic_discrepancy, schedule_constant,
                         scheduled_cutoffs, tiling_discrepancy)
from seven_prime import (BETA, derive_clock, lift_report, mod_a, multiply,
                         native_q, power, q_value, require)


BASE = 1584
ANCHORS = ((47, 48, 4), (199, 99, 4), (223, 224, 4),
           (331, 332, 4), (367, 368, 4), (727, 728, 4))
DEPENDENCIES = {
    "clock_width.py": "dca16b90ada7a317fcd235de0d53020d29e07776274931994bfab5901cb00591",
    "seven_prime.py": "ecf31b97c36b1a1a916d25c20b3ba6a0ee57d3eebfc25f1342c5f2fa68cc844a",
}


def verify_dependencies():
    directory = Path(__file__).resolve().parent
    for filename, expected in DEPENDENCIES.items():
        require(sha256((directory/filename).read_bytes()).hexdigest() == expected,
                f"pinned dependency {filename}")


def next_states(h, period, p, modulus, step):
    state = power(BETA, h, modulus)
    for digit in range(p):
        yield h+digit*period, state
        state = multiply(state, step, modulus)


def native_masks(clock, pairs, label_budget=100000):
    """Return exact affine masks for retained odd bands and the deeper tail."""
    p, period, alpha = clock.p, clock.order, clock.a
    require(pairs >= 1 and label_budget >= 1, "positive native compilation budget")
    lift_report(clock, period)
    survivors = clock.roots
    retained = []
    for valuation in range(1, 2*pairs+1):
        modulus = p**(valuation+1)
        step = power(BETA, period, modulus)
        target = mod_a(modulus)
        alphas = [h for h, state in next_states(alpha, period, p, modulus, step)
                  if state == target]
        require(len(alphas) == 1, "unique lifted label of A")
        alpha = alphas[0]
        old_survivors, survivors = survivors, []
        for root in old_survivors:
            surviving = []
            for h, state in next_states(root, period, p, modulus, step):
                if q_value(state, modulus) == 0:
                    surviving.append(h)
                elif valuation % 2:
                    retained.append((h, period*p))
                    require(len(retained) <= label_budget, "explicit label budget")
            require(len(surviving) == 1, "unique next root digit")
            survivors.extend(surviving)
        period *= p
        if valuation == 2*pairs-1:
            truncated_period, truncated_alpha = period, alpha
    size = sum(truncated_period//modulus for _, modulus in retained)
    require(size <= label_budget, "explicit label expansion budget")
    mask = tuple((h, 1) for residue, modulus in retained
                 for h in range(residue, truncated_period, modulus))
    return (Gate(truncated_period, truncated_alpha, mask),
            Gate(period, alpha, tuple((root, 1) for root in survivors)))


def has_label(gate, u, v):
    return any((gate.slope*u+v) % gate.modulus == label for label, _ in gate.labels)


def direct_depth_two(u, v):
    j, n = BASE*u, 31+BASE*v
    for p in (223, 727):
        q = native_q(j, n, p*p)
        if q and q % p == 0:
            return 1
    return 0


def rectangle_discrepancy_checks():
    cases = 0
    for period, j0, n0 in ((1, 2, 1), (2, 1, 7), (5, 7, 17), (12, 29, 13)):
        for J, N in product((1, period, period+1, 2*period+3), repeat=2):
            masses = Counter((j % period, n % period)
                             for j, n in product(range(j0, j0+J), range(n0, n0+N)))
            uniform = Fraction(1, period**2)
            exact = sum(abs(Fraction(masses[i, k], J*N)-uniform)
                        for i, k in product(range(period), repeat=2))/2
            require(exact == periodic_discrepancy(period, J, N)
                    and exact <= tiling_discrepancy(period, J, N), "four-cell TV formula")
            # The indicator of the positive discrepancy cells attains this bound.
            observed = sum(Fraction(count, J*N)-uniform for count in masses.values()
                           if Fraction(count, J*N) > uniform)
            require(observed == exact, "TV sharpness")
            cases += 1
    print(f"PASS exact translated-rectangle TV and sharpness on {cases} finite grids")


def bounded_rectangle():
    gates = (Gate(4, 1, ((0, 1),)), Gate(6, 1, ((0, 1),)),
             Gate(9, 1, ((0, 1),)))
    cert = make_certificate(gates, table_budget=0, leaf_budget=1, pair_budget=3)
    bracket = verify_certificate(gates, cert)
    exact = exact_exclusion(gates)
    J, N, D = 149, 163, 36
    observed = Fraction(sum(any(has_label(gate, j, n) for gate in gates)
                            for j, n in product(range(17, 17+J), range(29, 29+N))), J*N)
    budget = error_budget(D, (), J, N)
    limiting, finite = budget.transport(bracket)
    low, high = budget.finite_minus_limit
    require(bracket[0] <= exact <= bracket[1] and bracket[0] < bracket[1],
            "genuine bounded graph certificate")
    require(limiting == bracket and finite[0] <= observed <= finite[1]
            and low <= observed-exact <= high, "bounded certificate transport")
    # The first clock prime occurs in the second clock's order.
    overlap = error_budget(1, (Cutoff(3, 4, 2, 1), Cutoff(5, 6, 2, 1)), 719, 503)
    require(overlap.period == 60 and overlap.period < lcm(4, 6)*3*5,
            "the true lcm must account for clock/lift overlap")
    print("PASS nondegenerate synthetic certificate transport and cross-period lcm")


def native_case():
    clocks = tuple(derive_clock(p) for p in (223, 727))
    roots_full = tuple(Gate(c.order, c.a, tuple((h, c.odd_probability) for h in c.roots))
                       for c in clocks)
    root_gates = condition(roots_full, BASE, 0, 31)
    masks = tuple(native_masks(c, 1) for c in clocks)
    truncated = condition(tuple(pair[0] for pair in masks), BASE, 0, 31)
    tails = condition(tuple(pair[1] for pair in masks), BASE, 0, 31)
    cutoffs = tuple(Cutoff(c.p, g.modulus, len(g.labels), 1)
                    for c, g in zip(clocks, root_gates))
    require(tuple((c.order, c.roots) for c in cutoffs) == ((14, 2), (91, 1)),
            "native shared factor and projected multiplicities")
    require(tuple(g.modulus for g in truncated) == (14*223, 91*727),
            "native finite alphabet periods")
    require(tuple(g.modulus for g in strip_private_digits(truncated)) == (7, 7),
            "the native truncated factors retain the shared 7 coordinate")
    require(tuple(g.modulus for g in tails) == tuple(c.tail_period for c in cutoffs),
            "native tail affine periods")
    D = lcm(*(c.period for c in cutoffs))
    require(D == 29506022, "common finite quotient period")

    p_odds, q_odds = (Fraction(c.p-1, c.p) for c in clocks)
    full_p, full_q = (c.odd_probability for c in clocks)
    summaries = {}
    for row, overlap in ((7, Fraction(1, 91)), (1, Fraction(0)), (None, Fraction(1, 637))):
        expected = p_odds/7+q_odds/91-p_odds*q_odds*overlap
        full = full_p/7+full_q/91-full_p*full_q*overlap
        certificate = make_certificate(truncated, table_budget=0, leaf_budget=1,
                                       pair_budget=1, fixed_u=row)
        bracket = verify_certificate(truncated, certificate, row)
        require(bracket == (expected, expected) and full == exact_exclusion(root_gates, row),
                "exact truncated and full weighted control")
        require(pair_weight(*strip_private_digits(truncated), fixed_u=row)*D
                == p_odds*q_odds*overlap*D, "finite joint occurrence")
        budget = error_budget(1, cutoffs, D, D)
        limit, _ = budget.transport(bracket)
        require(limit[0] <= full <= limit[1], "transport to full native limit")
        if row is not None:
            independence = p_odds/7+q_odds/91-p_odds*q_odds/637
            require(independence != expected, "native independence negative control")
            for v in (*range(30), 49, 140):
                for c, gate, tail in zip(clocks, truncated, tails):
                    j, n = BASE*row, 31+BASE*v
                    q = native_q(j, n, c.p*c.p)
                    require(has_label(gate, row, v) == (q != 0 and q % c.p == 0),
                            "direct native finite valuation")
                    require(has_label(tail, row, v) == (native_q(j, n, c.p**3) == 0),
                            "direct native deeper tail")
        summaries[row] = bracket, full

    require(pair_weight(*strip_private_digits(truncated), fixed_u=7)*D == 322344,
            "finite native joint count")
    require([native_q(11088, 77647, p*p) for p in (223, 727)] == [42370, 291527],
            "pinned actual valuation-one address")
    print(f"PASS native 223/727: {322344}/{D} joint first-depth events on u=7, zero on u=1")
    print("PASS native rectangular quotient control, certificates and direct tail residues")

    # Full period plus an actual translated remainder on a fixed native row.
    j, row, start, remainder = 11088, 7, 19, 173
    length = D+remainder
    bracket, full = summaries[row]
    extra = sum(direct_depth_two(row, v) for v in range(start+D, start+length))
    cutoff_count = bracket[0]*D+extra
    require(cutoff_count.denominator == 1 and j == BASE*row, "integral finite count")
    tail_count = sum(occurrences((h-gate.slope*row) % gate.modulus,
                                 gate.modulus, start, length)
                     for gate in tails for h, _ in gate.labels)
    empirical = Fraction(cutoff_count, length), Fraction(cutoff_count+tail_count, length)
    budget = error_budget(1, cutoffs, D, length)  # D complete rows gives the one-axis TV.
    _, safe = budget.transport(bracket)
    lo, hi = budget.finite_minus_limit
    require(safe[0] <= empirical[0] <= empirical[1] <= safe[1]
            and full+lo <= empirical[0] <= empirical[1] <= full+hi,
            "direct finite row bracket inside both prescribed intervals")
    print(f"PASS translated native row: {cutoff_count} retained, at most {tail_count} omitted in {length}")


def schedule_checks():
    rigid = 12
    constant = schedule_constant(rigid, ANCHORS)
    require(lcm(rigid, *(order for _, order, _ in ANCHORS)) == 550341792,
            "pinned anchor stride")
    heights = []
    for b in (65536, 131072, 262144):
        X = 1 << b
        height, cutoffs = scheduled_cutoffs(rigid, ANCHORS, (), X, X+137)
        heights.append(height)
        envelope = lambda y: ceil_log2(constant)+(6*y+24)*ceil_log2(y+1)
        require(envelope(height) <= b//2 < envelope(height+1), "maximal schedule height")
        for c in cutoffs:
            require(c.prime**(2*(c.pairs-1)) < height**4 <= c.prime**(2*c.pairs),
                    "minimal positive cutoff depth")
        budget = error_budget(rigid, cutoffs, X, X+137)
        require(budget.period**2 <= X, "period square-root schedule")
        explicit = Fraction(2, 1 << (b//2))+Fraction(height+6, height**4)+Fraction(8*(height+6), X)
        require(max(map(abs, budget.finite_minus_limit)) <= explicit < Fraction(1, 1000),
                "explicit uniform growing-panel rate")
    require(heights == sorted(set(heights)), "strict height growth on test scales")
    print(f"PASS integer schedule at log2(short side) 65536, 131072, 262144: heights {heights}")


def main():
    verify_dependencies()
    rectangle_discrepancy_checks()
    bounded_rectangle()
    native_case()
    schedule_checks()


if __name__ == "__main__":
    main()

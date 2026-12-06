#!/usr/bin/env python3
"""Increment an exponent-grid sieve with overlapping quotient periods."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, prod
from typing import NamedTuple

from seven_prime import (BETA, PRIMES, control, derive_clock, from_intersections,
                         join_congruence, lift_report, mod_a, native_q, power,
                         q_value, require)


class QuotientRow(NamedTuple):
    modulus: int
    slope: int
    labels: tuple

    @property
    def residues(self):
        return tuple(r for r, _ in self.labels)


def project_labels(period, slope, labels, base_period):
    """Compile weighted v = r - slope*u lanes at each phase of a base cell."""
    shared = gcd(period, base_period)
    q = period // shared
    inverse = pow(base_period//shared, -1, q)
    groups = defaultdict(list)
    for root, odds in labels:
        groups[root % shared].append((root, odds))

    @lru_cache(maxsize=None)
    def at(phase):
        projected = [(((root-phase)//shared)*inverse % q, odds)
                     for root, odds in groups.get(phase % shared, ())]
        return QuotientRow(q, slope % q, tuple(sorted(projected)))

    return q, at


def project_clock(clock, base_period):
    labels = tuple((root, clock.odd_probability) for root in clock.labels)
    return project_labels(clock.period, clock.a, labels, base_period)


def refined_lift_labels(clock, full_stride):
    """Compile a simple lifting gate when the full stride includes powers of p."""
    p, order = clock.p, clock.order
    require(full_stride % order == 0 and gcd(p, order) == 1, "intrinsic lift period")
    lift_report(clock, order)
    depth = 1
    quotient = full_stride//order
    while quotient % p == 0:
        depth += 1
        quotient //= p
    modulus, period = p**depth, order*p**(depth-1)
    target = mod_a(modulus)
    matches = [h for h in range(clock.a, period, order) if power(BETA, h, modulus) == target]
    require(len(matches) == 1, "lifted A-label")
    labels = []
    for root in clock.roots:
        for r in range(root, period, order):
            value = q_value(power(BETA, r, modulus), modulus)
            if value == 0:
                odds = Fraction(p if depth % 2 else 1, p+1)
            else:
                valuation = 0
                while value % p == 0:
                    valuation += 1
                    value //= p
                odds = Fraction(valuation % 2)
            if odds:
                labels.append((r, odds))
    return period, matches[0], tuple(sorted(labels))


def intersection(rows, fixed_u=None, weighted=False):
    """Uniform joint root frequency over quotient digits, with optional fixed u."""
    period = lcm(*(row.modulus for row in rows))
    result = Fraction(0)
    for labels in product(*(row.labels for row in rows)):
        u_class = (0, 1)
        for (left, (x, _)), (right, (y, _)) in combinations(zip(rows, labels), 2):
            shared = gcd(left.modulus, right.modulus)
            slope = left.slope - right.slope
            difference = x-y
            if fixed_u is not None:
                if (slope*fixed_u - difference) % shared:
                    u_class = None
                    break
                continue
            divisor = gcd(slope, shared)
            if difference % divisor:
                u_class = None
                break
            modulus = shared // divisor
            residue = ((difference//divisor)*pow(slope//divisor, -1, modulus)) % modulus
            u_class = join_congruence(*u_class, residue, modulus)
            if u_class is None:
                break
        if u_class is not None:
            weight = prod(odds for _, odds in labels) if weighted else 1
            result += weight*Fraction(1, u_class[1]*period)
    return result


@lru_cache(maxsize=None)
def survival(rows, fixed_u=None):
    """Use weighted inclusion-exclusion within one connected component."""
    rows = tuple(row for row in rows if row.labels)
    result = Fraction(1)
    for size in range(1, len(rows) + 1):
        for subset in combinations(rows, size):
            result += (-1)**size * intersection(subset, fixed_u, weighted=True)
    return result


@dataclass(frozen=True)
class Insertion:
    untouched: tuple
    touched: tuple
    joined: tuple

    @property
    def components(self):
        return self.untouched + (self.joined,)


def insert(components, quotient_orders, index):
    """Find the old components connected to the incoming quotient clock."""
    touched, untouched = [], []
    for component in components:
        destination = touched if any(
            gcd(quotient_orders[index], quotient_orders[i]) > 1 for i in component
        ) else untouched
        destination.append(component)
    joined = tuple(i for component in touched for i in component) + (index,)
    return Insertion(tuple(untouched), tuple(touched), joined)


def insertion_weights(profile, change, fixed_u=None):
    """Return the previous survival and the gain in excluded mass."""
    def component_weight(component):
        return survival(tuple(profile[i] for i in component), fixed_u)

    untouched = prod(component_weight(component) for component in change.untouched)
    old_piece = prod(component_weight(component) for component in change.touched)
    new_piece = component_weight(change.joined)
    return untouched*old_piece, untouched*(old_piece-new_piece)


def native_profiles(old, added, base_period, tables):
    """Count old rigid survivors, with existing lift-survival weights."""
    profiles = Counter()
    old_roots = tuple(set(gate.labels) for gate in old)
    for j in range(base_period):
        offsets = tuple(gate.a*j % gate.period for gate in old)
        new_offsets = tuple(gate.a*j % gate.period for gate in added)
        for n in range(base_period):
            if any((offsets[i]+n) % old[i].period in old_roots[i] for i in (0, 1)):
                continue
            weight = prod(1 if (offsets[i]+n) % old[i].period in old_roots[i]
                          else old[i].p + 1 for i in (2, 3))
            profile = tuple(tables[i]((offset+n) % added[i].period)
                            for i, offset in enumerate(new_offsets))
            profiles[profile] += weight
    return profiles


def brute_component(rows):
    period = lcm(*(row.modulus for row in rows))
    weights = tuple((row.modulus, row.slope, dict(row.labels)) for row in rows)
    return sum(prod(1-odds.get((slope*u+v) % modulus, 0)
                    for modulus, slope, odds in weights)
               for u, v in product(range(period), repeat=2)) / Fraction(period**2)


def bridge_check():
    """Check an insertion that joins two previously separate components."""
    orders = (4, 9, 6, 5)
    profile = (QuotientRow(4, 1, ((0, Fraction(2, 3)),)),
               QuotientRow(9, 2, ((0, Fraction(3, 4)), (4, Fraction(1, 3)))),
               QuotientRow(6, 1, ((0, Fraction(5, 6)), (1, Fraction(1, 6)))),
               QuotientRow(5, 4, ((2, Fraction(7, 8)),)))
    change = insert(((0,), (1,), (3,)), orders, 2)
    previous, increment = insertion_weights(profile, change)
    require(change.touched == ((0,), (1,)) and change.untouched == ((3,),),
            "bridge must merge both neighbors and preserve the unrelated component")
    require(previous == brute_component(tuple(profile[i] for i in (0, 1, 3))),
            "bridge previous frequency")
    require(previous-increment == brute_component(profile), "bridge updated frequency")


def collision_controls(added, M, tables):
    # At j0=0, n0=31 both quotient clocks have admissible residues.
    rows = tuple(tables[i](31 % added[i].period) for i in (0, 3))
    require([row.residues for row in rows] == [(0, 7), (0,)], "native projected labels")
    joint_period = lcm(*(row.modulus for row in rows))
    trials = range(joint_period)
    count = sum(all((row.slope*u+v) % row.modulus in row.residues for row in rows)
                for u, v in product(trials, repeat=2))
    require((joint_period, count) == (182, 52), "complete finite quotient rectangle")
    require(intersection(rows) == Fraction(count, joint_period**2) == Fraction(1, 637),
            "joint quotient rectangle frequency")
    require(intersection(rows, 7) == Fraction(1, 91)
            and intersection(rows, 1) == 0, "inconsistent fixed-row behavior")
    for u in (7, 1):
        j = M*u
        found = tuple(v for v in trials
                      if all(native_q(j, 31+M*v, p) == 0 for p in (223, 727)))
        require(found == ((49, 140) if u == 7 else ()), "direct fixed native row")
    finite_count = 0
    j = 7*M
    for v0 in (49, 140):
        counts = [sum(native_q(j, 31+M*(v0+joint_period*digit), p*p) != 0
                      for digit in range(p)) for p in (223, 727)]
        require(counts == [222, 726], "finite valuation-one digits")
        finite_count += prod(counts)
    finite_period = joint_period*223*727
    require((finite_count, finite_period) == (322344, 29506022), "finite digit count")
    n = 31+49*M
    residues = [native_q(j, n, p*p) for p in (223, 727)]
    require(all(r != 0 and r % p == 0 for r, p in zip(residues, (223, 727))),
            "simultaneous native valuation-one address")
    print(f"PASS native quotient block: {count}/{joint_period**2} joint root points")
    print("PASS fixed rows: 2/182 versus 0/182 joint roots; product of marginals 1/637")
    print(f"PASS fixed-row finite valuation-one count: {finite_count}/{finite_period}")
    print(f"PASS native (j,n)=({j},{n}) has valuations (1,1) at (223,727), residues {residues}")


def main():
    all_primes = (*PRIMES, 727)
    clocks = tuple(derive_clock(p) for p in all_primes)
    old, added = clocks[:4], clocks[4:]
    M = lcm(*(clock.period for clock in old))
    L_old = lcm(*(clock.order for clock in clocks[:-1]))
    L = lcm(*(clock.order for clock in clocks))
    require((M, L_old, L) == (1584, 42333984, 550341792), "base strides")
    require(gcd(L, prod(all_primes[2:])) == 1, "unit-lift assumption for this count")
    require(gcd(L//L_old, prod(all_primes[2:-1])) == 1, "all old slopes persist")
    reports = [lift_report(clock, L) for clock in clocks[2:]]
    last = clocks[-1]
    report = reports[-1]
    print(f"PASS 727: order {last.order}, A exponent {last.a}, roots {last.roots}")
    print(f"PASS common stride {L}; unit slope residues at 727 {report['stride_slopes']}")
    require((last.order, last.a, last.roots, report) ==
            (728, 318, (31, 333, 395, 697),
             {"order_imaginary_div_p": 270, "stride_slopes": [92, 635, 92, 635]}),
            "727 clock regression")

    orders, tables = zip(*(project_clock(clock, M) for clock in added))
    require(orders == (14, 83, 23, 91), "quotient periods")
    components = ()
    for index in range(len(added)):
        change = insert(components, orders, index)
        components = change.components
    require(change.joined == (0, 3) and change.untouched == ((1,), (2,)),
            "native component insertion")
    print(f"PASS quotient orders {orders}; the 223 and 727 components join")

    profiles = native_profiles(old, added, M, tables)
    base_size = M*M*prod(clock.p + 1 for clock in old[2:])
    prev_survival = increment = Fraction(0)
    for profile, weight in profiles.items():
        previous, excluded = insertion_weights(profile, change)
        prev_survival += Fraction(weight, base_size)*previous
        increment += Fraction(weight, base_size)*excluded
    prior = 1-prev_survival
    updated = prior + increment

    # Independently solve original affine labels jointly across the full native grid.
    direct = from_intersections(clocks)
    new_flag = 1 << (len(clocks)-1)
    require(prior == sum(f for mask, f in direct.items() if mask & (new_flag-1))
            and updated == 1-direct[0] and increment == direct[new_flag],
            "component and original-label counts disagree")
    require((prior, increment, updated) ==
            (Fraction(9867084317489899, 26067872019087360),
             Fraction(26099477320058448367, 8634721927602497126400),
             Fraction(3294472486645412593127, 8634721927602497126400)),
            "rectangular sieve regression")
    print(f"PASS both exact rectangular counts; old exclusion {prior}")
    print(f"PASS added exclusion {increment}; new exclusion {updated}")

    collision_controls(added, M, tables)
    new_control = control(clocks, 7, L, (99, 581))
    require((new_control["odd_Q_mod_p2"], new_control["even_n"],
             new_control["even_Q_mod_p3"], new_control["earlier_Q_residues"]) ==
            (181023, 11557178213, 235723934, [1, 3, 16, 166, 118, 86, 98]),
            "727 dedicated depth controls")
    print(f"PASS 727 odd/even controls {new_control}")
    bridge_check()
    print("PASS two-component bridge against a complete finite quotient rectangle")
    refined_period, refined_a, labels = refined_lift_labels(last, L*last.p)
    odds = sum(odds for _, odds in labels)
    require((refined_period, refined_a % last.order, len(labels)) ==
            (last.order*last.p, last.a, len(last.roots)*last.p),
            "one extra fixed lifting digit")
    require(odds/refined_period == Fraction(len(last.roots), last.order)*last.odd_probability,
            "refining by an old lifting digit must preserve its aggregate")
    print("PASS finite 727 lift refinement preserves the exact marginal")


if __name__ == "__main__":
    main()

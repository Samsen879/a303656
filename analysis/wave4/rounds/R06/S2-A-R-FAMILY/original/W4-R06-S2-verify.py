#!/usr/bin/env python3
"""One fixed native R-FAMILY control and the small integer inequalities."""
import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod
from runpy import run_path


def order(base, p):
    x = base % p
    for h in range(1, p):
        if x == 1:
            return h
        x = (x * base) % p
    raise ValueError((base, p))


def units(m):
    return [x for x in range(m) if gcd(x, m) == 1]


def squarefree_factors(n):
    """Return the prime coordinates of a squarefree positive integer."""
    factors = []
    candidate = 2
    while candidate * candidate <= n:
        if n % candidate == 0:
            factors.append(candidate)
            n //= candidate
            if n % candidate == 0:
                raise ValueError("a native period is not squarefree")
        candidate = 3 if candidate == 2 else candidate + 2
    if n > 1:
        factors.append(n)
    return tuple(factors)


def crt(digits):
    residue, modulus = 0, 1
    for prime, digit in sorted(digits.items()):
        step = ((digit - residue) * pow(modulus, -1, prime)) % prime
        residue += modulus * step
        modulus *= prime
    return residue


def unit_digits(primes, rank):
    """Digit 1 has mixed-radix index 0 at each prime."""
    digits = {}
    for q in primes:
        rank, digit = divmod(rank, q - 1)
        digits[q] = digit + 1
    if rank:
        raise ValueError("unit rank out of range")
    return digits


def unit_rank(primes, residue):
    rank, weight = 0, 1
    for q in primes:
        digit = residue % q
        if not digit:
            raise ValueError("expected a unit")
        rank += (digit - 1) * weight
        weight *= q - 1
    return rank


def visible_log(rhs, h, factors, p, *, unit_only=True):
    """Find the unique log in <9>, optionally requiring a unit exponent."""
    if rhs == 0 or pow(rhs, h, p) != 1:
        return None
    if unit_only and any(pow(rhs, h // q, p) == 1 for q in factors):
        return None
    width = isqrt(h - 1) + 1
    baby, value = {}, 1
    for j in range(width):
        baby[value] = j
        value = 9 * value % p
    inverse_step = pow(value, -1, p)
    value = rhs
    for i in range((h + width - 1) // width):
        if value in baby:
            return (i * width + baby[value]) % h
        value = value * inverse_step % p
    raise ArithmeticError("element of certified order has no logarithm")


def native_data(parity, targets):
    if len(parity) != 2 or any(bit not in (0, 1) for bit in parity):
        raise ValueError("class must be a pair of bits")
    periods, factors = {}, {}
    for p, z in targets.items():
        if p <= 3 or p % 4 != 3 or any(p % j == 0 for j in range(2, isqrt(p) + 1)):
            raise ValueError(f"{p} is not an inert prime")
        if not 0 <= z < p:
            raise ValueError(f"label at {p} is outside [0,p)")
        h, k = order(9, p), order(25, p)
        factors[p] = squarefree_factors(h)
        squarefree_factors(k)
        periods[p] = (h, k)
    return periods, factors


def shared_extension(groups, all_factors, delta):
    # factors[d] lists the coordinates actually read by this group.
    factors = {d: squarefree_factors(d) for d in groups}
    frequency = Counter(q for qs in factors.values() for q in qs)
    common = tuple(sorted(q for q, count in frequency.items() if count > 1))
    parts = []
    for d, forbidden in groups.items():
        shared_mod = prod(q for q in factors[d] if frequency[q] > 1)
        private = tuple(q for q in factors[d] if frequency[q] == 1)
        buckets = defaultdict(set)
        for residue in forbidden:
            buckets[residue % shared_mod].add(unit_rank(private, residue))
        parts.append((shared_mod, private, prod(q - 1 for q in private), buckets))
    for index in range(prod(q - 1 for q in common)):
        common_digits = unit_digits(common, index)
        y = crt(common_digits)
        if any(len(buckets.get(y % s, ())) == phi for s, _, phi, buckets in parts):
            continue
        digits = dict.fromkeys(all_factors, 1)
        if 3 in digits:
            digits[3] = delta
        digits.update(common_digits)
        for s, private, _, buckets in parts:
            occupied = buckets.get(y % s, ())
            missing = 0
            while missing in occupied:
                missing += 1
            digits.update(unit_digits(private, missing))
        return crt(digits)
    return None


def forest_one_anchor(periods):
    """Worst labels on one surviving 3-pin, using (5c)."""
    counts = Counter(h // gcd(h, 3) for h, _ in periods.values())
    counts.pop(1, None)
    neighbors = defaultdict(list)
    for d in counts:
        for q in squarefree_factors(d):
            neighbors["q", q].append(("d", d))
            neighbors["d", d].append(("q", q))
    seen, components = set(), []
    for root in sorted(node for node in neighbors if node[0] == "q"):
        if root in seen:
            continue
        order_nodes = [root]
        parent = {root: None}
        for vertex in order_nodes:
            for other in neighbors[vertex]:
                if parent[vertex] == other:
                    continue
                if other in parent:
                    return {"incidence": "cyclic"}
                parent[other] = vertex
                order_nodes.append(other)
        seen.update(order_nodes)
        components.append((order_nodes, parent))
    messages, exhausted = {}, False
    for vertices, parent in components:
        for vertex in reversed(vertices):
            child = [messages[v] for v in neighbors[vertex] if v != parent[vertex]]
            kind, value = vertex
            if kind == "q":
                messages[vertex] = max(0, value - 1 - sum(child))
                if messages[vertex] == 0:
                    exhausted = True
                    break
            else:
                messages[vertex] = counts[value] // prod(child)
        if exhausted:
            break
    full = exhausted if (7 in periods or not exhausted) else None
    return {"incidence": "forest", "some_labels_cover_one_pin": exhausted,
            "some_labels_cover_unit_row": full}


def solve_instance(parity, targets):
    periods, factors = native_data(parity, targets)
    n3 = lcm(*(h for h, _ in periods.values()))
    n5 = lcm(*(k for _, k in periods.values()))
    a0, b0 = (-parity[0] * pow(2, -1, n3)) % n3, (-parity[1] * pow(2, -1, n5)) % n5
    visible = []
    for p, z in targets.items():
        h, _ = periods[p]
        sign3 = pow(3, parity[0], p) * pow(9, a0, p) % p
        sign5 = pow(5, parity[1], p) * pow(25, b0, p) % p
        residue = visible_log((z - sign5) * sign3 % p, h, factors[p], p)
        if residue is not None:
            visible.append((h, residue))
    result = {"periods": periods, "center": [a0, b0], "forest": forest_one_anchor(periods)}
    all_factors = {q for qs in factors.values() for q in qs}
    for delta in (1, 2):
        if (3, delta) in visible:
            continue
        groups = defaultdict(set)
        for h, residue in visible:
            d = h // gcd(h, 3)
            if d > 1 and (h == d or residue % 3 == delta):
                groups[d].add(residue % d)
        x = shared_extension(groups, all_factors, delta)
        if x is not None:
            a = (a0 + x) % n3
            for p, z in targets.items():
                value = 3**parity[0] * pow(9, a, p) + 5**parity[1] * pow(25, b0, p)
                if (value - z) % p == 0:
                    raise ArithmeticError("CRT reconstruction failed")
            return dict(result, status="avoider", a=a, b=b0)
    return dict(result, status="centered_unit_row_covered", full_torus="undetermined")


def assign_coordinates(options, capacities):
    """Match each mixed prime to a coordinate with unused capacity."""
    assigned = {}
    holders = {q: set() for q in capacities}
    for p in options:
        pending = [p]
        reached = {p}
        previous = {}
        free = None
        for left in pending:
            for q in options[left]:
                if q in previous:
                    continue
                previous[q] = left
                if len(holders[q]) < capacities[q]:
                    free = q
                    break
                for owner in holders[q]:
                    if owner not in reached:
                        reached.add(owner)
                        pending.append(owner)
            if free is not None:
                break
        if free is None:
            return None
        # Reverse the whole augmenting path. Each old owner is reassigned
        # before its previously occupied position is passed to its predecessor.
        while free is not None:
            left = previous[free]
            old = assigned.get(left)
            if old is not None:
                holders[old].remove(left)
            holders[free].add(left)
            assigned[left] = free
            free = old
    return assigned


def ordinary_row(parity, targets, row):
    """Return a checked avoider on a prescribed row, or matching inconclusive."""
    periods, factors = native_data(parity, targets)
    n5 = lcm(*(k for _, k in periods.values()))
    b = row % n5
    logs = {}
    for p, z in targets.items():
        h, _ = periods[p]
        seed3 = pow(3, parity[0], p)
        y = pow(5, parity[1], p) * pow(25, b, p)
        rhs = (z - y) * pow(seed3, -1, p) % p
        residue = visible_log(rhs, h, factors[p], p, unit_only=False)
        if residue is not None:
            logs[p] = residue
    all_factors = {q for qs in factors.values() for q in qs}
    external = sorted(all_factors - {3})
    base = {"method": "ordinary_row_matching", "requested_b": row,
            "b": b, "b_modulus": n5}
    for pin in (range(3) if 3 in all_factors else (0,)):
        if any(factors[p] == (3,) and residue % 3 == pin
               for p, residue in logs.items()):
            continue
        forbidden = {q: set() for q in external}
        mixed = {}
        for p, residue in logs.items():
            if 3 in factors[p] and residue % 3 != pin:
                continue
            qs = tuple(q for q in factors[p] if q != 3)
            if len(qs) == 1:
                forbidden[qs[0]].add(residue % qs[0])
            elif len(qs) > 1:
                mixed[p] = qs
        capacities = {q: q - 1 - len(forbidden[q]) for q in external}
        if any(capacity < 0 for capacity in capacities.values()):
            continue
        # A mixed tuple disallowed already by a unary constraint needs no slot.
        options = {p: qs for p, qs in mixed.items()
                   if all(logs[p] % q not in forbidden[q] for q in qs)}
        assigned = assign_coordinates(options, capacities)
        if assigned is None:
            continue
        for p, q in assigned.items():
            forbidden[q].add(logs[p] % q)
        digits = {3: pin} if 3 in all_factors else {}
        for q in external:
            digit = 0
            while digit in forbidden[q]:
                digit += 1
            if digit >= q:
                raise ArithmeticError("matched coordinate has no remaining value")
            digits[q] = digit
        a = crt(digits)
        for p, z in targets.items():
            value = pow(3, parity[0], p) * pow(9, a, p) + pow(5, parity[1], p) * pow(25, b, p)
            if (value - z) % p == 0:
                raise ArithmeticError("ordinary-row certificate failed direct modular verification")
        return dict(base, status="avoider", a=a, digits=digits, mixed_assignment=assigned)
    return dict(base, status="matching_inconclusive", full_torus="undetermined")


def maximum_deficiency(groups, capacities):
    """Return a maximizing set of coordinates and its checked integer objective."""
    source, sink = "source", "sink"
    total = sum(groups.values()) + sum(max(0, -c) for c in capacities.values())
    edges = []
    for support, count in groups.items():
        edges.append((source, support, count))
        edges.extend((support, q, total + 1) for q in support)
    for q, capacity in capacities.items():
        if capacity < 0:
            edges.append((source, q, -capacity))
        elif capacity > 0:
            edges.append((q, sink, capacity))
    residual = defaultdict(dict)
    for tail, head, capacity in edges:
        residual[tail][head] = capacity
        residual[head][tail] = 0
    flow = 0
    while True:
        parent = {source: None}
        queue = [source]
        for node in queue:
            for neighbor, available in residual[node].items():
                if available and neighbor not in parent:
                    parent[neighbor] = node
                    queue.append(neighbor)
            if sink in parent:
                break
        if sink not in parent:
            break
        head = sink
        path = []
        while head != source:
            tail = parent[head]
            path.append((tail, head))
            head = tail
        amount = min(residual[tail][head] for tail, head in path)
        for tail, head in path:
            residual[tail][head] -= amount
            residual[head][tail] += amount
        flow += amount
    # On the last failed search, parent contains exactly the source-side nodes.
    cut = sum(weight for tail, head, weight in edges if tail in parent and head not in parent)
    retained = set(capacities).intersection(parent)
    weight = sum(count for support, count in groups.items() if retained.issuperset(support))
    deficiency = weight - sum(capacities[q] for q in retained)
    if cut != flow or cut != total - deficiency:
        raise ArithmeticError("maximum flow, source cut and deficiency do not agree")
    return retained, deficiency


def coordinate_kernel(periods, axis):
    """Compute one axis's retained native primes and maximum pair load (5o)."""
    supports = {p: tuple(q for q in squarefree_factors(pair[axis]) if q != 3)
                for p, pair in periods.items()}
    counts = Counter(supports.values())
    groups = {s: count for s, count in counts.items() if len(s) >= 2}
    capacities = {q: q - 1 - counts[(q,)] for support in counts for q in support}
    retained, deficiency = maximum_deficiency(groups, capacities)
    loads = defaultdict(Fraction)
    for support, count in groups.items():
        share = Fraction(count, comb(len(support), 2))
        for pair in combinations(support, 2):
            loads[pair] += share
    pair = max(loads, key=loads.get) if loads else None
    return {"retained_coordinates": sorted(retained),
            "retained_primes": sorted(p for p, s in supports.items() if retained.issuperset(s)),
            "maximum_deficiency": deficiency,
            "maximum_pair_load": str(loads[pair] if pair is not None else Fraction(0)),
            "witness_pair": pair}


def two_axis_kernel(periods):
    horizontal = coordinate_kernel(periods, 0)
    vertical = coordinate_kernel(periods, 1)
    common = set(horizontal["retained_primes"]).intersection(vertical["retained_primes"])
    return {"horizontal": horizontal, "vertical": vertical, "joint_retained_primes": sorted(common)}


def lift_axis(axis, kernel, selected, periods, parity, targets, seed, other):
    """Extend one coordinate, preserving the kernel digits and any 3-coordinate."""
    supports = {p: squarefree_factors(pair[axis]) for p, pair in periods.items()}
    all_q = {q for support in supports.values() for q in support}
    protected = set(kernel["retained_coordinates"]) | (all_q & {3})
    charges = {q: [] for q in all_q - protected}
    options = {}
    for p in selected:
        external = tuple(q for q in supports[p] if q != 3)
        eligible = tuple(q for q in external if q not in protected)
        if not eligible:
            continue
        if len(external) == 1:
            charges[eligible[0]].append(p)
        else:
            options[p] = eligible
    capacity = {q: q - 1 - len(items) for q, items in charges.items()}
    if any(value < 0 for value in capacity.values()):
        raise ArithmeticError("negative capacity outside a maximum-deficiency kernel")
    matched = assign_coordinates(options, capacity)
    if matched is None:
        raise ArithmeticError("kernel extension has no required coordinate matching")
    for p, q in matched.items():
        charges[q].append(p)
    base = (9, 25)[axis]
    other_base = (9, 25)[1 - axis]
    multiplier = (3, 5)[axis] ** parity[axis]
    other_multiplier = (3, 5)[1 - axis] ** parity[1 - axis]
    digits = {q: seed % q for q in protected}
    for q, items in charges.items():
        checks = []
        for p in items:
            h = periods[p][axis]
            other_value = pow(other_base, other % periods[p][1 - axis], p)
            rhs = ((targets[p] - other_multiplier * other_value)
                   * pow(multiplier, -1, p)) % p
            checks.append((p, pow(base, h // q, p), pow(rhs, h // q, p)))
        # Equality on the full row would force the q-digit to satisfy this
        # projected equality. Each native prime has at most one such digit.
        for value in range(len(items) + 1):
            if all(pow(generator, value, p) != projected for p, generator, projected in checks):
                digits[q] = value
                break
        else:
            raise ArithmeticError("no free digit despite the checked capacity")
    lifted = crt(digits)
    modulus = prod(protected)
    if (lifted - seed) % modulus:
        raise ArithmeticError("kernel digit changed during extension")
    return lifted, modulus


def lift_instance(parity, targets, seed_a, seed_b):
    periods, _ = native_data(parity, targets)
    kernels = two_axis_kernel(periods)
    core = kernels["joint_retained_primes"]

    def hit(p, a, b):
        h, k = periods[p]
        value = (3**parity[0] * pow(9, a % h, p) + 5**parity[1] * pow(25, b % k, p))
        return (value - targets[p]) % p == 0

    for p in core:
        if hit(p, seed_a, seed_b):
            return {"status": "core_hit", "p": p, "seed": [seed_a, seed_b]}
    horizontal = kernels["horizontal"]["retained_primes"]
    b, p5 = lift_axis(1, kernels["vertical"], horizontal, periods, parity, targets,
                      seed_b, seed_a)
    if any(hit(p, seed_a, b) for p in horizontal):
        raise ArithmeticError("vertical kernel lift failed native verification")
    a, p3 = lift_axis(0, kernels["horizontal"], targets, periods, parity, targets,
                      seed_a, b)
    if (a - seed_a) % p3 or (b - seed_b) % p5 or any(hit(p, a, b) for p in targets):
        raise ArithmeticError("joint lift failed projection or native verification")
    return {"status": "avoider", "a": a, "b": b, "seed": [seed_a, seed_b],
            "projection_moduli": [p3, p5], "joint_retained_primes": core}


def dyadic_series(u, power):
    coefficients = [Fraction(1)]
    for denominator in range(u, u + 4):
        for _ in range(power):
            shifted = [Fraction(0)] + [value / denominator for value in coefficients]
            coefficients = [a + b for a, b in zip(coefficients + [Fraction(0)], shifted)]
    moments = [2]
    for h in range(1, len(coefficients)):
        moments.append(sum(comb(h, i) * moments[i] for i in range(h)))
    return sum(a * b for a, b in zip(coefficients, moments))


def check_symbolic_midpoint():
    # Optional exact polynomial arithmetic, independent of the native control.
    import sympy as sp
    k, i = sp.symbols("k i", integer=True, positive=True)
    n = 2 * k + 1
    m = 4 * k**2 + 3 * k + 1
    total = n * (n - 1)
    a = sp.summation(i * (total + i) + n**2 * i * (n - 1 - i), (i, 1, k))
    b = (sp.summation((i - n) * (n**2 + i - n), (i, k + 1, 2 * k))
         + sp.summation(n**2 * i * (n - i), (i, 1, k)))
    d = n * k * (n**2 + k + 1)
    e = n * k * (n**2 + k)
    assert sp.expand(3 * a - 4 * k**2 * (k + 1)**2 * n) == 0
    assert sp.expand(3 * b - k**2 * (k + 1) * n * (4 * k + 1)) == 0
    largest = 8 * k**2 + 9 * k + 3
    factored = k**2 * (k + 1) * (k + 2) * n**2 * (4 * k + 1) * largest
    assert sp.expand(3 * (a * e + b * d + d * e) - factored) == 0
    assert sp.expand(m * n + 1 - largest - (4 * k + 1) * (2 * k**2 - 1)) == 0
    print("symbolic midpoint identities: PASS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fibrekit", help="path to the frozen reference module")
    parser.add_argument("--symbolic", action="store_true", help="verify polynomial identities with SymPy")
    parser.add_argument("--instance", help="solve one JSON file with keys class and targets")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--row", type=int, help="with --instance, certify an avoider on this ordinary row b")
    mode.add_argument("--kernel", action="store_true",
                      help="with --instance, compute both period-only maximum-deficiency kernels")
    mode.add_argument("--lift", nargs=2, type=int, metavar=("A", "B"),
                      help="with --instance, lift this seed from the joint kernel to a full avoider")
    args = parser.parse_args()
    if args.row is not None and not args.instance:
        parser.error("--row requires --instance")
    if args.kernel and not args.instance:
        parser.error("--kernel requires --instance")
    if args.lift is not None and not args.instance:
        parser.error("--lift requires --instance")
    reference = args.fibrekit
    if args.symbolic:
        check_symbolic_midpoint()
    if args.instance:
        with open(args.instance, encoding="utf-8") as stream:
            data = json.load(stream)
        labels = data["targets"]
        if len(dict(labels)) != len(labels):
            raise ValueError("repeated prime")
        targets = dict(labels)
        if args.kernel:
            periods, _ = native_data(data["class"], targets)
            result = two_axis_kernel(periods)
        elif args.lift is not None:
            result = lift_instance(data["class"], targets, *args.lift)
        elif args.row is not None:
            result = ordinary_row(data["class"], targets, args.row)
        else:
            result = solve_instance(data["class"], targets)
        print(json.dumps(result, ensure_ascii=False))
        return
    primes = (7, 11, 31, 71)
    target = {7: 0, 11: 10, 31: 20, 71: 20}
    c = (0, 1)
    for prime in (*primes, 13, 61, 271):
        assert all(prime % j for j in range(2, isqrt(prime) + 1))
    periods = {p: (order(9, p), order(25, p)) for p in primes}
    assert list(periods.values()) == [(3, 3), (5, 5), (15, 3), (35, 5)]
    assert (order(9, 271), order(25, 271)) == (15, 27)  # excluded
    n3 = lcm(*(v[0] for v in periods.values()))
    n5 = lcm(*(v[1] for v in periods.values()))
    a0 = (-c[0] * pow(2, -1, n3)) % n3
    b0 = (-c[1] * pow(2, -1, n5)) % n5

    def hit(p, a, b):
        return (3**c[0] * pow(9, a, p) +
                5**c[1] * pow(25, b, p) - target[p]) % p == 0

    if reference:
        ref = run_path(reference)
        for p in primes:
            h, k = periods[p]
            assert ref["periods"](p) == periods[p]
            assert set(ref["fibre"](p, c, target[p])) == {
                (a, b) for a in range(h) for b in range(k) if hit(p, a, b)
            }

    visible = {}
    for p, (h, _) in periods.items():
        roots = [x for x in units(h) if hit(p, a0 + x, b0)]
        assert len(roots) <= 1
        if roots:
            visible[p] = roots[0]
    assert (n3, n5, a0, b0) == (105, 15, 0, 7)
    assert visible == {11: 1, 31: 2, 71: 3}
    assert sum(hit(7, a, b) for a in range(3) for b in range(3)) == 3

    direct = {x for x in units(n3) if all(not hit(p, a0 + x, b0) for p in primes)}
    row_counts = []
    for delta in (1, 2):
        bad = defaultdict(set)
        for p, residue in visible.items():
            h = periods[p][0]
            d = h // gcd(h, 3)
            if h == d or residue % 3 == delta:
                bad[d].add(residue % d)
        # The shared coordinate is 5. Only d=35 has a private factor, 7.
        projected = {}
        for d in (5, 35):
            projected[d] = {s for s in units(5)
                            if all(v in bad[d] for v in units(d) if v % 5 == s)}
        assert not projected[35]
        allowed = set(units(5)) - projected[5] - projected[35]
        lifted = {x for x in units(n3)
                  if x % 3 == delta and x % 5 in allowed and x % 35 not in bad[35]}
        assert lifted == {x for x in direct if x % 3 == delta}
        row_counts.append(len(lifted))
    assert row_counts == [17, 11] and len(direct) == 28
    certificate = solve_instance(c, target)
    assert certificate["status"] == "avoider" and certificate["a"] in direct
    assert certificate["b"] == b0
    assert certificate["forest"]["some_labels_cover_one_pin"] is False
    for b in range(n5):
        witness = ordinary_row(c, target, b)
        assert witness["status"] == "avoider" and witness["b"] == b
        assert all(not hit(p, witness["a"], b) for p in primes)
    kernels = two_axis_kernel(periods)
    horizontal, vertical = kernels["horizontal"], kernels["vertical"]
    assert kernels["joint_retained_primes"] == [7]
    lifted = lift_instance(c, target, 22, 7)
    assert lifted["status"] == "avoider" and lifted["projection_moduli"] == [3, 3]
    assert (lifted["a"] - 22) % 3 == (lifted["b"] - 7) % 3 == 0
    assert all(not hit(p, lifted["a"], lifted["b"]) for p in target)
    assert lift_instance(c, target, 1, 0)["status"] == "core_hit"
    projection = Counter((a % 3, b % 3) for a in range(n3) for b in range(n5)
                         if all(not hit(p, a, b) for p in target))
    assert projection == {(0, 0): 151, (0, 2): 151, (1, 1): 151,
                          (1, 2): 151, (2, 0): 151, (2, 1): 117}
    assert sum(projection.values()) == 872
    assert set(projection) == {(a, b) for a in range(3) for b in range(3) if not hit(7, a, b)}
    for a in range(3):
        for b in range(3):
            witness = lift_instance(c, target, a, b)
            if (a, b) in projection:
                assert witness["status"] == "avoider"
                assert (witness["a"] % 3, witness["b"] % 3) == (a, b)
                assert all(not hit(p, witness["a"], witness["b"]) for p in target)
            else:
                assert witness["status"] == "core_hit" and witness["p"] == 7
    assert horizontal == {"retained_coordinates": [], "retained_primes": [7],
                          "maximum_deficiency": 0, "maximum_pair_load": "1",
                          "witness_pair": (5, 7)}
    assert vertical == {"retained_coordinates": [], "retained_primes": [7, 31],
                        "maximum_deficiency": 0, "maximum_pair_load": "0",
                        "witness_pair": None}
    assert 3**10 - 3**5 + 1 == 7 * 31 * 271
    assert pow(25, 27, 271) == 1 and pow(25, 9, 271) != 1
    endpoints = [(11, 9, 0, 2), (13, 10, 2, 16), (17, 13, 0, 129),
                 (19, 14, 0, 85), (23, 17, 0, 83464)]
    for q, t, shift, lower in endpoints:
        product = (2 * q)**t * prod(2 * j - 1 + shift for j in range(1, t + 1))
        assert (56 * product) // 81**q == lower
    assert (4 * 256**2)**3 > 7**3 * 81**7
    assert dyadic_series(8, 3) == Fraction(354191248, 4492125) < 79
    assert dyadic_series(5, 2) == Fraction(80393, 2450) < 33
    assert 9**3 - 1 == 8 * 7 * 13
    assert 9**5 - 1 == 8 * 11**2 * 61
    assert 31 * 91 * 151 > 3**10
    assert 43 * 71 * 99 * 127 > 9**7
    assert 8 * 35**2 > 15 * 9**2 * 3
    assert 8 * 77**2 > 21 * 9**3 * 3
    assert 143**2 > 3 * 9**4
    assert 7 * 14**6 * prod(range(3, 14, 2)) > 16 * 81**6
    assert 22**2 * 19 > 90**2 and 7 * 10**10 > 16 * 9**10
    print("periods", list(periods.items()), "excluded 271: (15, 27)")
    print("center", (a0, b0), "visible", visible, "unit-row", row_counts, "total", len(direct))
    print("ordinary-row matching: all 15 rows directly verified")
    print("maximum-deficiency kernels: horizontal [7], vertical [7, 31], joint [7]")
    print("joint projection: 872 full-torus avoiders on 6 of 9 seeds; every seed lift checked")
    print("PASS")


if __name__ == "__main__":
    main()

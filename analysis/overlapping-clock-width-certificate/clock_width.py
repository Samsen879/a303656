"""Exact and certified evaluation of weighted affine congruence clocks."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, prod


@dataclass(frozen=True)
class Gate:
    modulus: int
    slope: int
    labels: tuple

    def __post_init__(self):
        if type(self.modulus) is not int or self.modulus < 1:
            raise ValueError("a modulus must be a positive integer")
        if type(self.slope) is not int:
            raise ValueError("a slope must be an integer")
        residues = set()
        for residue, weight in self.labels:
            if type(residue) is not int or not 0 <= residue < self.modulus or residue in residues:
                raise ValueError("labels must be distinct canonical residues")
            if not isinstance(weight, (int, Fraction)) or not 0 <= weight <= 1:
                raise ValueError("weights must be exact rationals in [0, 1]")
            residues.add(residue)
        object.__setattr__(self, "slope", self.slope % self.modulus)
        object.__setattr__(self, "labels", tuple(sorted(
            (residue, Fraction(weight)) for residue, weight in self.labels if weight
        )))


@lru_cache(maxsize=None)
def prime_powers(modulus):
    """Return (prime, greatest power dividing modulus) pairs."""
    pairs = []
    divisor = 2
    while divisor*divisor <= modulus:
        power = 1
        while modulus % divisor == 0:
            modulus //= divisor
            power *= divisor
        if power > 1:
            pairs.append((divisor, power))
        divisor += 1
    if modulus > 1:
        pairs.append((modulus, modulus))
    return tuple(pairs)


def strip_private_digits(gates):
    """Average the digits supplied to just one gate, preserving the product law."""
    gates = tuple(gate for gate in gates if gate.labels)
    powers = {}
    for gate in gates:
        for p, power in prime_powers(gate.modulus):
            powers.setdefault(p, []).append(power)
    cap = {p: sorted(values)[-2] if len(values) >= 2 else 1
           for p, values in powers.items()}
    reduced = []
    for gate in gates:
        modulus = prod(min(power, cap[p]) for p, power in prime_powers(gate.modulus))
        divisor = gate.modulus//modulus
        weights = Counter()
        for residue, weight in gate.labels:
            weights[residue % modulus] += weight/divisor
        reduced.append(Gate(modulus, gate.slope, tuple(weights.items())))
    return tuple(reduced)


@dataclass(frozen=True)
class Plan:
    variables: tuple
    order: tuple
    width: int
    largest_bag: int
    table_work: int


def elimination_plan(gates, fixed_u=None):
    """Choose an order by smallest current bag cardinality."""
    powers = {}
    scopes = []
    for gate in gates:
        factors = prime_powers(gate.modulus)
        for p, power in factors:
            powers[p] = max(power, powers.get(p, 1))
        scopes.append(frozenset(p for p, _ in factors))

    sizes = {p: power**(2 if fixed_u is None else 1) for p, power in powers.items()}
    work = sum(prod(sizes[p] for p in scope) for scope in scopes)
    width, largest_bag = 0, 1
    todo = set(powers)
    order = []
    while todo:
        buckets = {p: [scope for scope in scopes if p in scope] for p in todo}
        bags = {p: frozenset.union(*buckets[p]) for p in todo}
        entries = {p: prod(sizes[k] for k in bags[p]) for p in todo}
        p = min(todo, key=lambda k: (entries[k], len(bags[k]), k))
        bag = bags[p]
        width = max(width, len(bag)-1)
        largest_bag = max(largest_bag, entries[p])
        work += (len(buckets[p])+1)*entries[p]
        scopes = [scope for scope in scopes if p not in scope]
        scopes.append(bag-{p})
        order.append(p)
        todo.remove(p)
    return Plan(tuple(sorted(powers.items())), tuple(order), width, largest_bag, work)


def assignments(power, fixed_u):
    if fixed_u is None:
        return product(range(power), repeat=2)
    return ((fixed_u % power, v) for v in range(power))


def input_table(gate, domains):
    factors = prime_powers(gate.modulus)
    scope = tuple(p for p, _ in factors)
    odds = dict(gate.labels)
    crt = tuple((gate.modulus//power)*pow(gate.modulus//power, -1, power)
                for _, power in factors)
    table = {}
    for values in product(*(domains[p] for p in scope)):
        residue = sum(coefficient*((gate.slope*u+v) % power)
                      for (u, v), (_, power), coefficient in zip(values, factors, crt))
        table[values] = 1-odds.get(residue % gate.modulus, Fraction(0))
    return scope, table


def eliminate(gates, plan, fixed_u=None):
    """Evaluate the exclusion weight of a prepared gate family."""
    domains = {p: tuple(assignments(power, fixed_u)) for p, power in plan.variables}
    tables = [input_table(gate, domains) for gate in gates]
    for p in plan.order:
        bucket = [(scope, table) for scope, table in tables if p in scope]
        tables = [(scope, table) for scope, table in tables if p not in scope]
        bag = tuple(sorted(set().union(*(scope for scope, _ in bucket))))
        remaining = tuple(k for k in bag if k != p)
        positions = tuple(bag.index(k) for k in remaining)
        arguments = [(tuple(bag.index(k) for k in scope), values) for scope, values in bucket]
        result = Counter()
        for values in product(*(domains[k] for k in bag)):
            key = tuple(values[i] for i in positions)
            result[key] += prod(table[tuple(values[i] for i in indices)]
                                for indices, table in arguments)
        normalizer = len(domains[p])
        tables.append((remaining, {key: value/normalizer for key, value in result.items()}))
    return Fraction(1)-prod(table[()] for _, table in tables)


def exact_exclusion(gates, fixed_u=None):
    reduced = strip_private_digits(gates)
    return eliminate(reduced, elimination_plan(reduced, fixed_u), fixed_u)


def pair_weight(first, second, fixed_u=None):
    """Compute a weighted two-gate intersection by a single linear congruence."""
    common = gcd(first.modulus, second.modulus)
    slope = first.slope-second.slope
    divisor = gcd(slope, common) if fixed_u is None else common
    shift = 0 if fixed_u is None else slope*fixed_u
    row_period = lcm(first.modulus, second.modulus)
    denominator = row_period*(common//divisor)
    return sum((weight*other_weight/denominator
                for (r, weight), (s, other_weight) in product(first.labels, second.labels)
                if (r-s-shift) % divisor == 0), Fraction(0))


def bounds(gates, pairs, fixed_u=None):
    """Bound the union with marginals, pair caps and a maximum-weight forest."""
    marginals = [sum((weight for _, weight in gate.labels), Fraction(0))/gate.modulus
                 for gate in gates]
    indices = tuple(combinations(range(len(gates)), 2))
    selected = set(pairs)
    if len(selected) != len(pairs) or not selected <= set(indices):
        raise ValueError("invalid pair certificate")
    weights = {(i, j): pair_weight(gates[i], gates[j], fixed_u) for i, j in selected}
    overlap_cap = sum(weights.get((i, j), min(marginals[i], marginals[j]))
                      for i, j in indices)
    total = sum(marginals, Fraction(0))
    lower = max(max(marginals, default=Fraction(0)), total-overlap_cap)

    parent = list(range(len(gates)))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    forest = Fraction(0)
    for (i, j), weight in sorted(weights.items(), key=lambda item: (-item[1], item[0])):
        a, b = root(i), root(j)
        if a != b:
            parent[a] = b
            forest += weight
    return lower, min(Fraction(1), total-forest)


def condition(gates, modulus, u, v):
    """Condition on one full CRT coordinate, expressing the rest in new digits."""
    result = []
    for gate in gates:
        common = gcd(gate.modulus, modulus)
        new_modulus = gate.modulus//common
        inverse = pow(modulus//common, -1, new_modulus)
        phase = gate.slope*u+v
        labels = tuple((((label-phase)//common)*inverse % new_modulus, weight)
                       for label, weight in gate.labels if (label-phase) % common == 0)
        result.append(Gate(new_modulus, gate.slope, labels))
    return tuple(result)


def refine(parent, children):
    count = len(children)
    return (max(parent[0], sum((c[0] for c in children), Fraction(0))/count),
            min(parent[1], sum((c[1] for c in children), Fraction(0))/count))


def make_certificate(gates, *, table_budget, leaf_budget, pair_budget, fixed_u=None):
    """Build a rational certificate with optional exact leaves and conditioning splits."""
    if min(table_budget, pair_budget) < 0 or leaf_budget < 1:
        raise ValueError("invalid certificate budgets")

    def visit(gates, row, leaves):
        reduced = strip_private_digits(gates)
        plan = elimination_plan(reduced, row)
        if plan.table_work <= table_budget:
            value = eliminate(reduced, plan, row)
            return (value, value), {"kind": "exact"}

        pairs = tuple(sorted(combinations(range(len(reduced)), 2),
                             key=lambda ij: (len(reduced[ij[0]].labels)
                                             * len(reduced[ij[1]].labels), ij))[:pair_budget])
        interval = bounds(reduced, pairs, row)
        node = {"kind": "bounds", "pairs": [list(pair) for pair in pairs]}
        if interval[0] == interval[1]:
            return interval, node
        power = min((power for _, power in plan.variables), default=leaves+1)
        size = power**(2 if row is None else 1)
        if size > leaves:
            return interval, node

        next_row = None if row is None else 0
        quotient, remainder = divmod(leaves, size)
        children = [visit(condition(reduced, power, u if row is None else row, v),
                          next_row, quotient+(i < remainder))
                    for i, (u, v) in enumerate(assignments(power, row))]
        node.update(kind="split", power=power, children=[child for _, child in children])
        return refine(interval, [pair for pair, _ in children]), node

    interval, tree = visit(tuple(gates), fixed_u, leaf_budget)
    return {"bounds": [str(value) for value in interval], "tree": tree}


def verify_certificate(gates, certificate, fixed_u=None, max_table_work=1000000):
    """Replay the proof tree, checking exact leaves, pair choices and full partitions."""
    def visit(gates, row, node):
        kind = node["kind"]
        reduced = strip_private_digits(gates)
        if kind == "exact":
            plan = elimination_plan(reduced, row)
            if plan.table_work > max_table_work:
                raise ValueError("this exact certificate leaf exceeds the replay budget")
            result = eliminate(reduced, plan, row)
            return result, result
        if kind not in ("bounds", "split"):
            raise ValueError("unknown certificate node")
        interval = bounds(reduced, tuple(tuple(pair) for pair in node["pairs"]), row)
        if kind == "bounds":
            return interval

        plan = elimination_plan(reduced, row)
        power = node["power"]
        if power not in dict(plan.variables).values():
            raise ValueError("split must name one full CRT coordinate")
        children = node["children"]
        size = power**(2 if row is None else 1)
        if len(children) != size:
            raise ValueError("split must cover the coordinate")
        next_row = None if row is None else 0
        intervals = [visit(condition(reduced, power, u if row is None else row, v),
                           next_row, child)
                     for (u, v), child in zip(assignments(power, row), children)]
        return refine(interval, intervals)

    interval = visit(tuple(gates), fixed_u, certificate["tree"])
    if tuple(Fraction(value) for value in certificate["bounds"]) != interval:
        raise ValueError("recorded certificate bounds disagree with replay")
    return interval

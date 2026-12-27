"""Exact checks of the local cover lemma and target lifting."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def valuation(value, prime):
    assert value
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def bound(span):
    if span < 3:
        return span + 1
    exponent = 0
    while span >= 3:
        span //= 3
        exponent += 1
    return 2 + bound(1 + exponent)


def check_lines():
    for span in range(1, 18):
        points = [(3**c, 5**d) for c, d in product(range(span + 1), repeat=2)]
        lines = defaultdict(set)
        for (x, y), (u, v) in combinations(points, 2):
            if x == u or y == v:
                continue
            divisor = gcd(u - x, v - y)
            a, b = (v - y) // divisor, (x - u) // divisor
            lines[a, b, a*x+b*y].update(((x, y), (u, v)))
        assert max(map(len, lines.values())) <= bound(span)


def check_root_buckets():
    for p, e, span in [(43, 3, 3), (67, 3, 4), (103, 5, 7), (127, 5, 8)]:
        modulus = p**e
        assert modulus > 2 * 15**span
        for c0, d0 in product(range(25), repeat=2):
            normalized = defaultdict(list)
            for i, j in product(range(span + 1), repeat=2):
                residue = (3**(c0+i) + 5**(d0+j)) % modulus
                normalized[residue].append((3**i, 5**j))
            for bucket in normalized.values():
                assert len(bucket) <= bound(span)
                assert len({x for x, _ in bucket}) == len(bucket)
                assert len({y for _, y in bucket}) == len(bucket)
                for (x, y), (u, v), (w, z) in combinations(bucket, 3):
                    assert (u-x)*(z-y) == (v-y)*(w-x)


def predict_lifts(anchor, assignments, prime, maximum):
    modulus = prime**maximum
    forbidden = set()
    for power_sum, exponent in assignments:
        difference = anchor - power_sum
        if exponent < maximum:
            if not difference or valuation(difference, prime) != exponent:
                return set()
        elif difference % modulus:
            return set()
        else:
            forbidden.add((-difference // modulus) % prime)
    return set(range(prime)) - forbidden


def check_lifting():
    count = 0
    for prime in (3, 7, 43, 127):
        for maximum in (1, 3):
            anchor = 2
            modulus = prime**maximum
            sums = {
                3**c + 5**d for c, d in product(range(4), repeat=2)
            }
            sums.update(anchor + digit*modulus for digit in range(prime))
            small_sample = sorted(sums)[:20]
            cells = list(product(small_sample, range(1, maximum + 1, 2)))
            test_cases = list(combinations_with_replacement(cells, 2))
            test_cases.append([(anchor + digit*modulus, maximum)
                               for digit in range(prime)])
            for sample in test_cases:
                assignments = [(anchor, maximum), *sample]
                direct = set()
                for digit in range(prime):
                    target = anchor + digit*modulus
                    if all((target - value) % prime**exponent == 0
                           and (target - value) % prime**(exponent + 1) != 0
                           for value, exponent in assignments):
                        direct.add(digit)
                assert direct == predict_lifts(anchor, assignments, prime, maximum)
                count += 1
    return count


def check_mixed_overlap():
    p, q = 43, 127
    target = 2 + p*q + (p*q)**2 * 5**128
    masks = {}
    for prime in (p, q):
        exponent_masks = set()
        direct = set()
        for c, d in product(range(128), repeat=2):
            residual = target - 3**c - 5**d
            assert residual > 0
            if residual % prime == 0 and residual % prime**2 != 0:
                exponent_masks.add((c, d))
            if valuation(residual, prime) == 1:
                direct.add((c, d))
        assert exponent_masks == direct
        masks[prime] = direct
    assert (0, 0) in masks[p] & masks[q]
    assert masks[p] - masks[q] and masks[q] - masks[p]
    assert all(len({c for c, _ in mask}) > 1 and
               len({d for _, d in mask}) > 1 for mask in masks.values())
    return len(masks[p]), len(masks[q]), len(masks[p] & masks[q])


if __name__ == "__main__":
    check_lines()
    check_root_buckets()
    print("Lifting cases:", check_lifting())
    print("Exact mixed-order mask sizes and intersection:", check_mixed_overlap())

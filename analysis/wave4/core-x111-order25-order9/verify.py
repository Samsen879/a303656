"""Exact checks of the X111 cyclotomic supply and shared row phases."""
from fractions import Fraction
from math import gcd, isqrt, lcm, prod


def prime(number):
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def prime_divisors(number):
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            yield divisor
            while number % divisor == 0:
                number //= divisor
    if number > 1:
        yield number


def order(base, q, bound):
    assert pow(base, bound, q) == 1
    for divisor in prime_divisors(bound):
        while bound % divisor == 0 and pow(base, bound // divisor, q) == 1:
            bound //= divisor
    return bound


supply = {
    5: (11, 71, 521),
    25: (101, 251, 401, 9384251, 1901, 50150933101),
    75: (151, 3301, 1989151, 49892851, 183794551,
         118801, 149439601, 20775901, 24665701),
}
fresh = {}
for m, factors in supply.items():
    x = 25 ** (m // 5)
    phi = sum(x ** k for k in range(5))
    if m == 75:
        phi //= sum(25 ** (5 * k) for k in range(5))
    assert prod(factors) == phi and all(map(prime, factors))
    assert all(order(25, q, m) == m for q in factors)
    fresh[m] = tuple(q for q in factors if q % 4 == 3 and q != 11)
assert fresh == {5: (71,), 25: (251, 9384251), 75: (151, 1989151, 49892851, 183794551)}

old = [(7, -5), (19, -4), (5167, -7), (271, -10), (4159, -19), (31051, -1)]
expected = [[(0, 0)], [(0, 2)], None, [], [], []]
for index, (q, center) in enumerate(old):
    column_order = order(25, q, q - 1)
    row_step = pow(3, 131670, q)
    row_period = order(row_step, q, q - 1)
    hits = []
    for j in range(column_order):
        wanted = (3 + 5 * pow(25, j, q) - pow(5, center, q)) % q
        value = pow(3, 57457, q)
        for u in range(row_period):
            if value == wanted:
                hits.append((u, j))
            value = value * row_step % q
    if q == 5167:
        assert row_period == 41 and hits == [(10, 5)]
        print("5167 phase (u mod 41, j mod 9) =", hits[0])
    else:
        assert hits == expected[index]

digits = {7: 1, 19: 12, 163: 80, 487: 295}
for q, n_digit in digits.items():
    period = order(9, q, q - 1)
    rows = [i for i in range(period) if (3 * pow(9, i, q) + 5) % q == n_digit]
    assert rows == {7: [0], 19: [], 163: [21], 487: [135]}[q]

assert lcm(405, 25, 75) == 2025
known_factors = {
    45: (1171, 169831, 297315901),
    135: (541, 11071, 164701),
    405: (811, 1621, 6481, 921737881),
}
caps = {}
for m, factors in known_factors.items():
    assert all(prime(q) and order(25, q, m) == m for q in factors)
    x = 25 ** (m // 15)
    phi = x**8 - x**7 + x**5 - x**4 + x**3 - x + 1
    cofactor, remainder = divmod(phi, prod(factors))
    assert remainder == 0
    if m == 45:
        p = 60081451169922001
        factors_p_minus_1 = {2: 4, 3: 2, 5: 3, 7: 1, 13: 1, 31: 1, 601: 1, 1968749: 1}
        assert cofactor == p and p % 4 == 1
        assert prod(q**e for q, e in factors_p_minus_1.items()) == p - 1
        assert all(map(prime, factors_p_minus_1))
        assert pow(22, p - 1, p) == 1
        assert all(gcd(pow(22, (p - 1) // q, p) - 1, p) == 1 for q in factors_p_minus_1)
        unknown = 0
    else:
        bound = 10_000_000
        assert all(cofactor % d for d in range(2 * m + 1, bound + 1, 4 * m))
        unknown = 12 if m == 135 else 40
        assert cofactor < (bound + 1) ** (unknown + 1)
    caps[m] = unknown + sum(q % 4 == 3 for q in factors)
assert caps == {45: 2, 135: 13, 405: 41}
assert 3 * (81 - 45 - 1) - sum(caps[m] * (405 // m) for m in caps) == 7
assert sum(len(fresh[m]) for m in (25, 75)) == 6

extra = [q for primes in fresh.values() for q in primes]
extra_cost = sum(Fraction(1, order(9, q, q - 1)) for q in extra)
row_loss = Fraction(20, 21) - Fraction(1, 9) - Fraction(1, 81) - Fraction(1, 243) + extra_cost
assert row_loss < Fraction(11, 12)
assert lcm(592515, 25, 75) == 2962575
assert Fraction(1, 3) + Fraction(1, 200) + sum(Fraction(2, q) for q in extra) < Fraction(2, 5)
print("Fresh roots:", fresh)
print("Joint seed row loss bound:", row_loss)
print("PASS")

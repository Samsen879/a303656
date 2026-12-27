"""Check the inverse list against direct valuations on one frozen menu."""

from math import isqrt


def powers(base, limit):
    value = 1
    while value <= limit:
        yield value
        value *= base


def inert_prime(value):
    return value % 4 == 3 and all(
        value % divisor for divisor in range(2, isqrt(value) + 1)
    )


def inverse(menu, anchor, lower, upper, cutoff):
    hits = set()
    for partner in menu:
        difference = partner - anchor
        for step in range(2, difference // cutoff + 1, 2):
            prime, remainder = divmod(difference, step)
            if remainder or not inert_prime(prime):
                continue
            first = max(step + 1, -((anchor - lower) // prime))
            for quotient in range(first, (upper - anchor) // prime + 1):
                hits.add((anchor + quotient * prime, prime, partner))
    return hits


def odd_valuation(residual, prime):
    exponent = 0
    while residual % prime == 0:
        residual //= prime
        exponent += 1
    return exponent % 2 == 1


def main():
    lower, upper, cutoff = 35, 48, 7
    shifts = {
        x + y for x in powers(3, 52) for y in powers(5, 52)
    }
    menu = {s for s in shifts if s < lower}
    assert max(menu) == 34 and min(shifts - menu) == 52
    assert cutoff**2 > upper - 2
    lifts = {}
    for anchor in (4, 6):
        hits = inverse(menu, anchor, lower, upper, cutoff)
        direct = {
            (n, p, t)
            for n in range(lower, upper + 1)
            for p in range(cutoff, n - anchor + 1)
            if inert_prime(p) and odd_valuation(n - anchor, p)
            for t in menu - {anchor}
            if odd_valuation(n - t, p)
        }
        assert hits == direct
        lifts[anchor] = {n for n, _, _ in hits}
        for hit in hits:
            n, p, partner = hit
            if n in (39, 48):
                print(n, anchor, p, partner)
    assert lifts[4] & lifts[6] == {39, 48}
    assert 39 == 5**2 + 3**2 + 5
    assert 48 == 5**2 + 3**2 + 3**2 + 5


if __name__ == "__main__":
    main()

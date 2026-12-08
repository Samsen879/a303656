"""Independent arithmetic checks using literal factors and trial division."""
from math import isqrt


def inert_primes(bound):
    return [
        p for p in range(3, bound + 1, 4)
        if all(p % q for q in range(2, isqrt(p) + 1))
    ]


def main():
    assert 105 - (3 + 1) == 101 and 105 - (27 + 1) == 77
    assert 24 == 8*3 and 101 % 3 and 77 % 3
    assert 101 % 4 == 77 % 4 == 1
    assert [p for p in inert_primes(23) if p > 3] == [7, 11, 19, 23]
    assert min(101, 77) >= 7*11
    assert 101*77 == 7777 < 33649 == 7*11*19*23
    assert 101 == 10**2 + 1**2 and 77 == 7*11

    assert 35 - (9 + 5) == 21 and 35 - (3 + 25) == 7
    assert 21 == 3*7 and 7 == 7*1
    assert inert_primes(11) == [3, 7, 11]
    assert (28-14) % 7 == 0 and (28-14) % 3 != 0
    assert 21*7 == 3*7**2 < 3*7*11

    assert 53361 == 9*49*121
    for modulus, period in [(9, 6), (49, 42), (121, 55)]:
        a = 1
        for _ in range(period):
            a = a*5 % modulus
        assert a == 1 and 2310 % period == 0
    assert 499 == 9*55+4 == 49*10+2+7 == 121*4+4+11
    print("independent: both packing controls and all three strip congruences pass")


if __name__ == "__main__":
    main()

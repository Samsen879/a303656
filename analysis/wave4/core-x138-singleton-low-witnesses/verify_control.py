"""Check a fixed singleton cover by direct integer division."""
from itertools import product
from math import isqrt, prod

N = 61629758220393122538258995376668284932835000100411590268037562899694482685620
PRIMES = [10079, 10091, 10099, 10103, 10151, 10159, 10247, 10259, 10271, 10303, 10427, 10463, 10531, 10627, 10631, 10639]


def main():
    square = list(product(range(110), repeat=2))
    window = list(product(range(6, 10), range(4)))
    residuals = {(c, d): N - 3**c - 5**d for c, d in square}
    assert 4 * 5**109 <= N < 4 * 5**110
    assert min(residuals.values()) >= N // 2
    assert N % 3 == 0
    assert len(PRIMES) == len(set(PRIMES)) == len(window)
    assert N < prod(p**2 for p in PRIMES)
    for cell, p in zip(window, PRIMES):
        assert p % 4 == 3 and p < 2 * 15**isqrt(110)
        assert all(p % divisor for divisor in range(2, isqrt(p) + 1))
        assert [z for z, r in residuals.items() if r % p == 0] == [cell]
        quotient, remainder = divmod(residuals[cell], p)
        assert remainder == 0 and quotient % p != 0
        assert residuals[cell] % 3 != 0
    print(f"Checked {len(window)} exact singleton witnesses across {len(square)} cells.")


if __name__ == "__main__":
    main()

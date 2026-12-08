"""Check the same results without mask unions, CRT inversion or factorization."""
from itertools import combinations
from math import isqrt, prod


def blocked(n, s, p):
    quotient, remainder = divmod(n - s, p)
    return remainder == 0 and quotient % p != 0


def main():
    primes = (3, 7, 11, 19)
    shifts = (2, 4, 6, 8, 10, 14)
    cumulative = []
    for length in range(7):
        count = 0
        # Inclusion-exclusion over shifts that escape all four primes.
        for size in range(length + 1):
            for escapes in combinations(shifts[:length], size):
                count += (-1)**size * prod(
                    sum(all(not blocked(a, s, p) for s in escapes) for a in range(p*p))
                    for p in primes
                )
        cumulative.append(count)
    histogram = [a-b for a, b in zip(cumulative, cumulative[1:] + [0])]
    assert histogram == [11459973, 5387348, 1912864, 383640, 106536, 12960, 0]
    least = next(
        n for n in range(1, 3446)
        if all(any(blocked(n, s, p) for p in primes) for s in shifts[:5])
    )
    assert least == 3445 and tuple(least % (p*p) for p in primes) == (7, 15, 57, 196)
    assert [tuple(p for p in primes if blocked(least, s, p)) for s in shifts] == [
        (11,), (3,), (19,), (7,), (3,), (),
    ]

    squares = {}
    for y in range(isqrt(least) + 1):
        for x in range(min(y, isqrt(least - y*y)) + 1):
            squares[x*x + y*y] = (x, y)

    rows, successes, obstructions = [], [], []
    a, c = 1, 0
    while a + 1 <= least:
        b, d = 1, 0
        while a + b <= least:
            residual = least - a - b
            rows.append((a+b, c, d))
            if residual in squares:
                successes.append((a+b, c, d, residual, squares[residual]))
            else:
                obstructions.append(residual)
            b, d = b*5, d+1
        a, c = a*3, c+1
    assert len(rows) == 46 and sum(s == least for s, _, _ in rows) == 0
    assert len(successes) == 9 and len(obstructions) == 37
    assert sum(any(blocked(least, s, p) for p in primes) for s, _, _ in rows) == 23
    assert min(successes) == (32, 3, 1, 3413, (7, 58))
    assert 3431 == 47*73 and 3419 == 13*263
    assert all(
        p % 4 == 3 and all(p % q for q in range(2, isqrt(p) + 1))
        and blocked(least, s, p)
        for s, p in [(14, 47), (26, 263)]
    )
    assert 178 == 2*89 and 176 == 16*11
    assert 89 % 3 and 11 % 3 and (89 % 4, 11 % 4) == (1, 3)
    tail = [
        p for p in range(4, 20)
        if p % 4 == 3 and all(p % q for q in range(2, isqrt(p) + 1))
    ]
    assert tail == [7, 11, 19]
    assert 7*11 <= 89 and 7 <= 11 and 89*11 < prod(tail)
    assert 180 == 1 + 1 + 3**2 + 13**2
    print(f"independent histogram={histogram}; least lift={least}")
    print(f"first norm={min(successes)}; equality pairs=0; nonnorm pairs={len(obstructions)}")
    print("pooled constructive check: 979 < 1463 at n=180")


if __name__ == "__main__":
    main()

from collections import Counter
from math import gcd, isqrt, prod

X = 10**12
R = isqrt(X)
s, t = 3**8 + 5**8, 3**16 + 5**8
H = (t - s) // 4
lo, hi = 6 * X // 10, 8 * X // 10

def factors(m):
    p = 2
    while p * p <= m:
        j = 0
        while m % p == 0:
            m //= p
            j += 1
        if j:
            yield p, j
        p = 3 if p == 2 else p + 2
    if m > 1:
        yield m, 1

def pair_factors(n):
    return tuple(factors(n - s)) + tuple(factors(n - t))

def reps(m):
    r = isqrt(m)
    for x in range(-r, r + 1):
        d = m - x*x
        y = isqrt(d)
        if y*y == d:
            yield x, y
            if y:
                yield x, -y

def check_missed(r, phase, n, expected):
    assert lo < n <= hi and n % 216 == r
    ff = pair_factors(n)
    assert len(ff) == expected and all(p % 4 == 1 for p, j in ff)
    first, second = tuple(reps(n - s)), tuple(reps(n - t))
    assert len(first) * len(second) == 16 * prod(j + 1 for p, j in ff)
    for u, v in first:
        for w, z in second:
            if (u-w) % 2 or (v-z) % 2:
                continue
            a, b = (u-w)//2, (v-z)//2
            x, y = (u+w)//2, (v+z)//2
            assert not (
                R <= 16*a <= 2*R and R <= 16*b <= 2*R
                and a % 216 == 1 and b % 216 == 0
                and x % 216 == 0 and y % 216 == phase
            )

def replay(r, phase):
    grid = 0
    hits = Counter()
    for a in range(216*290 + 1, 216*386 + 1, 216):
        if gcd(a, H) != 1:
            continue
        for b in range(216*290, 216*386, 216):
            if gcd(a, b) != 1:
                continue

            def value(y):
                return (H - b*y + a*a)**2 + a*a*(y+b)**2

            def last(endpoint):
                left, right = 0, 2*R
                bound = a*a*(endpoint-s)
                assert value(left) <= bound < value(right)
                # The quadratic sublevel interval contains y=0.
                while right-left > 1:
                    mid = (left+right)//2
                    if value(mid) <= bound:
                        left = mid
                    else:
                        right = mid
                return left

            lower, upper = last(lo), last(hi)
            y0 = H * pow(b, -1, a) % a
            y0 += a * ((phase-y0) * pow(a, -1, 216) % 216)
            step = 216*a
            y0 += step * ((lower-y0)//step + 1)
            for y in range(y0, upper+1, step):
                x = (H-b*y)//a
                n = s + (x+a)**2 + (y+b)**2
                assert a*x+b*y == H and n == t+(x-a)**2+(y-b)**2
                assert lo < n <= hi and n % 216 == r
                grid += 1
                if all(p % 4 == 1 for p, j in pair_factors(n)):
                    hits[n] += 1
    histogram = Counter()
    full_weight = 0
    for n, m in hits.items():
        ff = pair_factors(n)
        k, w = len(ff), prod(j+1 for p, j in ff)
        assert 2**k <= w and m <= 16*w
        histogram[k] += m
        full_weight += 16*w
    return grid, sum(hits.values()), len(hits), full_weight, histogram

for r, phase, n, k, expected in (
    (71, 54, 600000002063, 2, (55, 50, 50, 139840)),
    (179, 0, 600000000227, 3, (50, 45, 45, 148736)),
):
    row = replay(r, phase)
    assert row[:4] == expected
    check_missed(r, phase, n, k)
    print(r, row[:4], sorted(row[4].items()), "missed", n, k)

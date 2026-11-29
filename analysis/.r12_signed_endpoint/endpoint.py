from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import isqrt

import numpy as np


def powers(base, limit):
    value = 1
    while value <= limit:
        yield value
        value *= base


def divisors(n):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d*d != n:
                yield n//d


def chamizo_even(h):
    odd = h
    power = 1
    while odd % 2 == 0:
        power *= 2
        odd //= 2
    return F(8*(2*power-3)*sum(divisors(odd)), power*odd)


def log_bounds(a, terms=80):
    z = F(a-1, a+1)
    lower = 2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    upper = lower + 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return lower, upper


def bounds(lo, hi, scale):
    assert lo <= hi
    return (lo.numerator*scale//lo.denominator,
            -((-hi.numerator*scale)//hi.denominator))


def certificate(X, log2_X=None):
    N = 2*X
    labels = Counter(a+b for a in powers(3, N)
                     for b in powers(5, N) if a+b <= N)
    s = np.array(sorted(labels), dtype=np.int64)
    w = np.array([labels[int(t)] for t in s], dtype=np.int64)
    J = sum(labels.values())

    assert 8*isqrt(N) < 2**31
    r = np.zeros(N+1, dtype=np.int32)
    for d in range(1, N+1, 4):
        r[d::d] += 4
    for d in range(3, N+1, 4):
        r[d::d] -= 4
    r[0] = 1

    grid = np.zeros_like(r)
    squares = np.arange(isqrt(N)+1, dtype=np.int64)**2
    signs = np.full(squares.size, 2, dtype=np.int32)
    signs[0] = 1
    for a2, sign_a in zip(squares, signs):
        length = isqrt(N-int(a2)) + 1
        grid[a2+squares[:length]] += sign_a*signs[:length]
    assert np.array_equal(r, grid)
    rmax = int(r.max())
    assert max(X*(J*rmax)**2, (N+1)*rmax**2) < 2**63

    g = np.zeros(X, dtype=np.int64)
    pref = np.empty(N+2, dtype=np.int64)
    pref[0] = 0
    np.cumsum(np.square(r, dtype=np.int64), out=pref[1:])
    diagonal = 0
    for shift, mult in sorted(labels.items()):
        i = max(0, shift-X-1)
        lo, hi = X+1+i-shift, N-shift
        g[i:] += mult*r[lo:hi+1].astype(np.int64)
        diagonal += mult**2*(int(pref[hi+1])-int(pref[lo]))
    raw = int(g @ g)

    diagonal_grid = 0
    for i in range(0, X, 4096):
        j = min(i+4096, X)
        diff = np.arange(X+1+i, X+1+j, dtype=np.int64)[:, None] - s
        rows = grid[np.maximum(diff, 0)].astype(np.int64)
        rows[diff < 0] = 0
        assert np.array_equal(rows @ w, g[i:j])
        diagonal_grid += int(np.square(rows*w).sum())
    assert diagonal == diagonal_grid

    length_weight, zero_weight = Counter(), Counter()
    reference_main = F(0)
    reference_zero = 0
    full_length_excess = F(0)
    direct_small = F(0)
    for (left, m), (right, n) in combinations(sorted(labels.items()), 2):
        h = right-left
        weight = 2*m*n
        length = N-right-max(X-right, 0)
        length_weight[h] += weight*length
        coeff = chamizo_even(h)
        reference_main += weight*length*coeff
        full_length_excess += weight*(X-length)*coeff
        if X == 10:
            direct_small += weight*(sum(int(grid[j])*int(grid[j+h])
                                       for j in range(max(1,X+1-right),N-right+1))
                                   - length*coeff)
        if right > X:
            zero_weight[h] += weight
            reference_zero += weight*int(grid[h])
    divisor_weight = Counter()
    for h, weight in length_weight.items():
        for d in divisors(h):
            if d % 2:
                divisor_weight[d] += 4*weight
            elif d % 4 == 0:
                divisor_weight[d] += 24*weight
    singular = sum(F(weight, d) for d, weight in divisor_weight.items())
    origin = sum(weight*int(r[h]) for h, weight in zero_weight.items())
    assert (singular, origin) == (reference_main, reference_zero)
    remainder = F(raw-diagonal-origin) - singular
    print("X labels distinct lag-count rmax:", X, J, len(labels),
          len(length_weight), rmax)
    print("raw diagonal origin:", raw, diagonal, origin)
    if X == 10:
        assert (raw, diagonal, origin+singular, remainder) == (
            3505, 1137, F(29744, 15), F(5776, 15))
        assert remainder == direct_small
        print("singular and signed residual:", singular, remainder)
        return

    edge = next((a, b) for a, b in combinations(sorted(labels), 2)
                if b > X and grid[b-a] != 0)
    for x, left, right in [(14, 2, 28), (28, 2, 28),
                           (X, 2, 28), (X, *edge)]:
        h = right-left
        y1, y2 = max(x-right, 0), 2*x-right
        start = max(x+1, right)
        u = grid[start-left:2*x-left+1].astype(np.int64)
        v = grid[start-right:2*x-right+1].astype(np.int64)
        direct = int(u @ v)

        def prefix(y):
            return int(r[1:y+1].astype(np.int64) @
                       r[1+h:y+1+h].astype(np.int64))

        zero = int(r[h]) if right > x else 0
        prefix_difference = prefix(y2)-prefix(y1)
        assert direct == prefix_difference+zero
        print("pair x left right Y1 Y2 positive origin total:",
              x, left, right, y1, y2, prefix_difference, zero, direct)

    assert X == 2**log2_X
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    e, f = log_bounds(5)
    scales = ((c*e)**2/(X*(log2_X*b)**4),
              (d*f)**2/(X*(log2_X*a)**4))
    lo, hi = sorted(remainder*factor for factor in scales)
    rep = f"{remainder.numerator:x}/{remainder.denominator:x}".encode("ascii")
    print("singular x10^6 enclosure:", *bounds(singular, singular, 10**6))
    print("unscaled remainder x10^6 enclosure:", *bounds(remainder, remainder, 10**6))
    print("normalized remainder x10^15 enclosure:", *bounds(lo, hi, 10**15))
    fake = remainder - full_length_excess
    print("remainder with all lengths X x10^6 enclosure:", *bounds(fake, fake, 10**6))
    print("remainder denominator bits and hex-fraction SHA256:",
          remainder.denominator.bit_length(), sha256(rep).hexdigest())
    print("r SHA256:", sha256(r.astype("<i4", copy=False)).hexdigest())
    print("G SHA256:", sha256(g.astype("<i8", copy=False)).hexdigest())


certificate(10)
certificate(2**22, 22)

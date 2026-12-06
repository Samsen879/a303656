"""Directed positive series for the 60 ordinary residue moments."""

from bisect import bisect_right
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, isqrt
from struct import iter_unpack

from order_input import (
    MODULUS_CUTOFF, ORDER_CUTOFF, PRIME_CUTOFF, SCALE, ceil_scaled, cycle, masses,
)


STATES = tuple(sorted({(3**c+5**d) % 120 for c in range(1, 5) for d in (1, 2)}))
assert len(STATES) == 8


def strip(n, p):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return n, e


def valuations(m):
    m, d = strip(m, 2)
    m, i = strip(m, 3)
    _, k = strip(m, 5)
    return d, i, k


def dyadic_num(d, j, x, y):
    # Four times the kernel accompanying the dyadic coefficient in divisor_weight.
    if d:
        return 4*int(x % 4 == y % 4 == j % 4)
    if (x-y) % 4:
        return 2*int(j % 2 == x % 2)
    offset = (j-x) % 4
    if offset == 1:
        return 8
    if (x-y) % 8:
        return 2*int(offset == 0)
    return int(offset == 0) + 4*int(offset == 2)


def odd_num(p, j, x, y, deep):
    a, b = (x-j) % p == 0, (y-j) % p == 0
    if deep:
        return (6 if p == 3 else 30)*int(a and b)
    if p == 3:
        return 0 if a and b else 1 if a or b else 4
    return 20 if a and b else 9 if a or b else 4


def kernel_numerator(d, i, k, j, x, y):
    return dyadic_num(d, j, x, y)*odd_num(3, j, x, y, i >= 2)*odd_num(5, j, x, y, k >= 2)


def compatible(d, i, k, x, y):
    return (not d or (x-y) % 8 == 0) and (not i or (x-y) % 3 == 0) and (
        not k or (x-y) % 5 == 0)


TYPES = tuple(product((0, 4), (0, 2), (0, 2)))
KERNELS = {typ: {(x, y): tuple(kernel_numerator(*typ, j, x, y) for j in range(60))
                 for x in STATES for y in STATES if x <= y and compatible(*typ, x, y)}
           for typ in TYPES}


def divisor_weight(m, d):
    return F(1, 16*m) if d == 0 else F(3, 8*m) if d >= 4 else F(0)


def packed_indicators(values, m):
    assert len(values) <= m < 2**16
    digits = bytearray(2*m)
    for v in values:
        digits[2*v] = 1
    return int.from_bytes(digits, "little")


def joint_counts(m):
    modulus = lcm(m, 15)
    left, right = defaultdict(set), defaultdict(set)
    threes, fives = cycle(3, modulus), cycle(5, modulus)
    for x in threes:
        assert x % 3 == 0 and x % m not in left[x % 5]
        left[x % 5].add(x % m)
    for x in fives:
        assert x % 5 == 0 and x % m not in right[x % 3]
        right[x % 3].add(x % m)
    encoded_left = {i: packed_indicators(v, m) for i, v in left.items()}
    encoded_right = {j: packed_indicators(v, m) for j, v in right.items()}
    counts = {}
    for x in STATES:
        packed = encoded_left[x % 5]*encoded_right[x % 3]
        words = [v for v, in iter_unpack("<H", packed.to_bytes(4*m, "little"))]
        counts[x] = [words[r]+words[r+m] for r in range(m)]
    den = len(threes)*len(fives)
    assert all(8*sum(counts[x]) == den for x in STATES)
    if m <= 31:
        lifted = lcm(m, 120)
        direct = Counter(((a+b) % m, (a+b) % 120)
                         for a, b in product(cycle(3, lifted), cycle(5, lifted)))
        assert all(counts[x][r] == direct[r, x] for r in range(m) for x in STATES)
    return counts, den


def collision(m, d, i, k):
    counts, den = joint_counts(m)
    kernel = KERNELS[(min(d, 4), min(i, 2), min(k, 2))]
    result = [0]*60
    for (x, y), weights in kernel.items():
        dot = sum(a*b for a, b in zip(counts[x], counts[y]))*(1 if x == y else 2)
        for j, coeff in enumerate(weights):
            result[j] += dot*coeff
    return result, 720*den**2


def order_upper():
    smooth, sigma, _ = masses()
    cumulative = [[], []]
    for a, mass in zip(smooth, sigma):
        power = a & -a
        odd = mass/(2-F(1, power))
        cumulative[0].append(odd/16)
        cumulative[1].append(odd*F(3, 8)*max(0, F(1, 8)-F(1, power)))
    exact = [row.copy() for row in cumulative]
    smooth_totals, residual_totals = [0, 0], [0, 0]
    powers = [1]
    while powers[-1] < 3**ORDER_CUTOFF:
        powers.append(powers[-1]*(PRIME_CUTOFF+1))
    cube = 1
    for n in range(1, ORDER_CUTOFF+1):
        cube *= 3
        tail, rem = divmod(cube-1, smooth[n])
        assert not rem
        k = bisect_right(powers, tail)-1
        assert 0 <= k < PRIME_CUTOFF
        residual_factor = F(k, n*(PRIME_CUTOFF-k))
        for j in range(2):
            value = exact[j][n]
            assert value >= 0
            smooth_totals[j] += ceil_scaled(value/n)
            residual_totals[j] += ceil_scaled(cumulative[j][n]*residual_factor)
            for multiple in range(2*n, ORDER_CUTOFF+1, n):
                exact[j][multiple] -= value
    for n in range(1, 9):
        limit = 3**n-1
        direct = [F(0), F(0)]
        for m in range(1, limit+1):
            if limit % m == 0 and len(cycle(3, m)) == n:
                d, _, _ = valuations(m)
                w = divisor_weight(m, d)
                direct[d >= 4] += w
        assert [row[n] for row in exact] == direct
    high = F(3773, 122880)
    return tuple(F(smooth_totals[j]+residual_totals[j], SCALE)+high*factor
                 for j, factor in enumerate((F(4096, 131071), F(3, 128))))


def tail_factor(d, i, j):
    choices = []
    for k in (0, 2):
        total = 0
        for y in STATES:
            weights = sorted((kernel_numerator(d, i, k, j, x, y)
                              if compatible(d, i, k, x, y) else 0
                              for x in STATES), reverse=True)
            total += sum(weights[:2])
        choices.append(F(total, 16*720))
    return max(choices)


def certified():
    lower = [F(0)]*60
    prefixes = {typ: F(0) for typ in product((0, 4), (0, 2))}
    for m in range(1, MODULUS_CUTOFF+1):
        d, i, k = valuations(m)
        a = divisor_weight(m, d)
        if not a or i == 1:
            continue
        prefixes[min(d, 4), min(i, 2)] += a/len(cycle(3, m//3**i))
        if k != 1:
            values, den = collision(m, d, i, k)
            for j, value in enumerate(values):
                lower[j] += a*F(value, den)
    full = dict(zip((0, 4), order_upper()))
    tails = {key: full[key[0]]/(1 if not key[1] else 6)-value for key, value in prefixes.items()}
    assert all(value > 0 for value in tails.values())
    upper = [v+sum(tail_factor(d, i, j)*tail for (d, i), tail in tails.items())
             for j, v in enumerate(lower)]
    return lower, upper, tails


def rounded(v, digits=9, up=False):
    scale = 10**digits
    integer = (v*scale).__ceil__() if up else (v*scale).__floor__()
    return F(integer, scale)


def fixed(v, digits=9):
    scale = 10**digits
    x = v*scale
    assert x.denominator == 1
    return f"{x.numerator//scale}.{x.numerator%scale:0{digits}d}"


def interval(low, high, digits=9):
    return f"[{fixed(rounded(low, digits), digits)}, {fixed(rounded(high, digits, True), digits)}]"


def divisors(n):
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            yield d
            if d*d != n:
                yield n//d


def scalar(h):
    odd, v = strip(h, 2)
    return F(abs(2*2**v-3), 8*2**v)*sum(F(1, q) for q in divisors(odd))


def direct_pair(s, t):
    s, t = sorted((s, t))
    h = t-s
    assert h > 0 and h % 2 == 0
    if h % 4:
        two = (scalar(h)/2, 0, scalar(h)/2, 0)
    else:
        quarter, half = scalar(h//4)/4, scalar(h//2)/2
        two = (quarter, scalar(h)-half, half-quarter, 0)
    p_weights = []
    for p, norm in ((3, (1, 4, 4)), (5, (9, 4, 4, 4, 4))):
        _, e = strip(h, p)
        S = sum(F(1, p**b) for b in range(e+1))
        correction = (p*p-1)*sum(F(1, p**b) for b in range(1, e))-1 if e else 0
        counts = tuple(norm[(j-t) % p]*norm[(j-s) % p] + correction*((j-t) % p == 0)
                       for j in range(p))
        p_weights.append(tuple(F(c, p*(p*p-1)*S) for c in counts))
    return tuple(two[(j-t) % 4]*p_weights[0][j % 3]*p_weights[1][j % 5] for j in range(60))


def expansion_pair(s, t):
    result = [F(0)]*60
    for m in divisors(abs(s-t)):
        d, i, k = valuations(m)
        a = divisor_weight(m, d)
        if a and i != 1 and k != 1:
            for j in range(60):
                result[j] += a*F(kernel_numerator(d, i, k, j, s, t), 720)
    return tuple(result)


def grouped_terms(labels):
    shifts = Counter(s for _, _, s in labels)
    result = [F(0)]*60
    for m in range(1, max(shifts)-min(shifts)+1):
        d, i, k = valuations(m)
        a = divisor_weight(m, d)
        if not a or i == 1 or k == 1:
            continue
        cells = defaultdict(Counter)
        for s, mass in shifts.items():
            cells[s % m][s % 120] += mass
        for counts in cells.values():
            for (x, cx), (y, cy) in product(counts.items(), repeat=2):
                for j in range(60):
                    result[j] += a*F(cx*cy*kernel_numerator(d, i, k, j, x, y), 720)
        for s, mass in shifts.items():
            for j in range(60):
                result[j] -= a*F(mass**2*kernel_numerator(d, i, k, j, s, s), 720)
    return tuple(result)


def finite_tests():
    for h in (2, 4, 8, 16, 32, 48, 60, 180, 600, 3600, 2**8*3**3*5**2):
        for s in (2, 4):
            assert direct_pair(s, s+h) == expansion_pair(s, s+h) == expansion_pair(s+h,s)

    physical_shifts = tuple(3**c+5**d for c in range(1, 5) for d in (1, 2))
    for finite, expected in ((False, (F(1, 60), F(11, 384))), (True, (F(4, 315), F(19, 840)))):
        pairs = [(s, t) for s, t in product(physical_shifts, repeat=2) if not finite or s != t]
        dyadic = [F(dyadic_num(0, 1, s, t), 4) for s, t in pairs]
        odd = [F(odd_num(3, 1, s, t, False)*odd_num(5, 1, s, t, False), 180) for s, t in pairs]
        n = len(pairs)
        joint = sum(a*b for a, b in zip(dyadic, odd))/n
        separated = sum(dyadic)*sum(odd)/n**2
        assert (joint, separated) == expected
        print(f"Native phase control ({n} pairs): joint {joint}, decoupled {separated}.")

    X = F(107, 4)
    lo, hi = X.__floor__(), (2*X).__floor__()
    labels = [(c, d, 3**c+5**d) for c in range(5) for d in range(4) if 3**c+5**d <= hi]
    assert [(c,d) for c,d,s in labels if s == 28] == [(1,2), (3,0)]
    for lower, upper in ((0, lo), (lo, hi)):
        weighted = [F(0)]*60
        for (_, _, s), (_, _, t) in product(labels, repeat=2):
            if s == t or max(s, t) > upper:
                continue
            b = max(s, t)
            D = max(0,upper-b+1)-max(0,lower-b+1)
            assert D == sum(n >= b for n in range(lower+1, upper+1))
            for j, a in enumerate(direct_pair(s, t)):
                weighted[j] += a*D
        summation = [F(0)]*60
        for n in range(max(2, lower+1), upper+1):
            terms = grouped_terms([lab for lab in labels if lab[2] <= n])
            for j, a in enumerate(terms):
                summation[j] += a
        assert weighted == summation
        print(f"Integer window ({lower},{upper}]: availability-weighted coefficients match.")

    norms = Counter(a*a+b*b for b in range(isqrt(hi)+1) for a in range(b+1))
    mult = Counter(s for _, _, s in labels)
    equal = 0
    for n in range(lo+1, hi+1):
        raw = sum(norms[n-s]**2 for (_, _, s), (_, _, t) in product(labels, repeat=2) if s == t)
        squared_mult = sum(m*m*norms[n-s]**2 for s, m in mult.items())
        assert raw == squared_mult
        equal += raw
    assert mult[28]**2*norms[0]**2 == 4
    print(f"Equal-shift contribution {equal} in ({lo},{hi}], including four pairs at n=28.")


def support(uppers):
    from allocation_input import SIX_HIGH, THREE_HIGH, first_profiles, mu_squared_enclosure

    mu = mu_squared_enclosure()[0]
    a = [mu*f*f for f in first_profiles()]
    base = sum(c/u for c, u in zip(a, uppers))
    groups = [sum(uppers[k::6]) for k in range(6)]
    floor = [max(F(0), u-v) for u,v in zip(groups,SIX_HIGH)]
    slope = [min(c/u**2 for c,u in zip(a[k::6],uppers[k::6])) for k in range(6)]
    joined = base
    for j in range(3):
        k = j+3
        remainder = max(F(0), groups[j]+groups[k]-THREE_HIGH[j]-floor[j]-floor[k])
        joined += slope[j]*floor[j]+slope[k]*floor[k]+min(slope[j],slope[k])*remainder
    assert base < F("0.8848644002") < joined
    assert joined > F("0.8958")
    print(f"Individual caps only: directed bound {interval(base,base,10)}.")
    print(f"Combined mod-60, mod-6 and mod-3 tangent bound {interval(joined,joined,10)}.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact controls execute.")
    finite_tests()
    lo, hi, tails = certified()
    for typ, value in tails.items():
        print(f"Order tail {typ}: {interval(value,value,12)}")
    for j, (a, b) in enumerate(zip(lo, hi)):
        print(f"mod-60 class {j:2}: {interval(a,b,9)}")
    support([rounded(x,9,True) for x in hi])


if __name__ == "__main__":
    main()

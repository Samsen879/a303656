"""Rebuild positive mod-15 series prefixes and directed caps."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm
from struct import iter_unpack

from order_input import MODULUS_CUTOFF, by_order, cycle, weight
from allocation_input import (
    PARITY_HIGH, PARITY_LOW, SIX_HIGH, SIX_LOW, THREE_HIGH, THREE_LOW, TOTAL_HIGH,
    first_profiles, mu_squared_enclosure,
)


ACTIVE = tuple(r for r in range(15) if r % 3 and r % 5)


def remove_power(n, p):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return n, e


def divisor_parts(m):
    q, i = remove_power(m, 3)
    q, k = remove_power(q, 5)
    return q, i, k


def b_num(p, j, x, y, deep):
    a, b = (x-j) % p == 0, (y-j) % p == 0
    if deep:
        return (6 if p == 3 else 30) * (a and b)
    if p == 3:
        return 0 if a and b else 1 if a or b else 4
    return 20 if a and b else 9 if a or b else 4


def coefficients(i, k, left, right):
    return tuple(b_num(3, j, left, right, i >= 2)*b_num(5, j, left, right, k >= 2)
                 for j in range(15))


KERNELS = {(i, k): {(x, y): coefficients(i, k, x, y)
                    for x in ACTIVE for y in ACTIVE if x <= y}
           for i, k in product((0, 2), repeat=2)}


def folded_counts(left, right, m):
    assert len(left) <= m < 2**16 and len(right) <= m
    def pack(values):
        digits = bytearray(2*m)
        for x in values:
            digits[2*x] = 1
        return int.from_bytes(digits, "little")

    packed = pack(left)*pack(right)
    if m > 1:
        words = [x for x, in iter_unpack("<H", packed.to_bytes(4*m, "little"))]
        output = [words[i]+words[i+m] for i in range(m)]
    else:
        output = [packed]
    assert sum(output) == len(left)*len(right)
    return output


def joint_counts(m):
    modulus = lcm(m, 15)
    left = defaultdict(set)
    right = defaultdict(set)
    three, five = cycle(3, modulus), cycle(5, modulus)
    for x in three:
        assert x % 3 == 0 and x % m not in left[x % 5]
        left[x % 5].add(x % m)
    for x in five:
        assert x % 5 == 0 and x % m not in right[x % 3]
        right[x % 3].add(x % m)
    values = {r: folded_counts(left[r % 5], right[r % 3], m) for r in ACTIVE}
    denominator = len(three)*len(five)
    assert all(8*sum(values[r]) == denominator for r in ACTIVE)
    if m <= 31:
        direct = Counter(((a+b) % m, (a+b) % 15) for a, b in product(three, five))
        assert all(values[j][r] == direct[r, j] for r in range(m) for j in ACTIVE)
    return values, denominator


def collision(m, i, k):
    values, denominator = joint_counts(m)
    result = [0]*15
    kernel = KERNELS[min(i, 2), min(k, 2)]
    for (x, y), weights in kernel.items():
        dot = sum(a*b for a, b in zip(values[x], values[y]))
        if x != y:
            dot *= 2
        for j, w in enumerate(weights):
            result[j] += w*dot
    return result, 180*denominator**2


def tail_factors():
    factors = []
    for i, k in product((0, 2), repeat=2):
        for j in range(15):
            one = {x: F(b_num(3, j, x, x, i == 2)*b_num(5, j, x, x, k == 2), 180)
                   + F(1, 90)*(i == k == 0 and x % 3 == j % 3 and x % 5 == j % 5)
                   for x in ACTIVE}
            for x, y in product(ACTIVE, repeat=2):
                xy = F(b_num(3, j, x, y, i == 2)*b_num(5, j, x, y, k == 2), 180)
                assert xy <= (one[x]+one[y])/2
            factors.append(sum(one.values())/len(ACTIVE))
    return tuple(max(factors[j], factors[15+j]) for j in range(15)), tuple(
                 max(factors[30+j], factors[45+j]) for j in range(15))


def interval_table():
    lower = [F(0)]*15
    prefixes = [F(0), F(0)]
    cutoff = MODULUS_CUTOFF
    for m in range(1, cutoff+1):
        w = weight(m)
        if not w:
            continue
        _, i, k = divisor_parts(m)
        if i == 1:
            continue
        coeff = w/m
        prefixes[i >= 2] += coeff/len(cycle(3, m//3**i))
        if k != 1:
            values, denom = collision(m, i, k)
            for j, n in enumerate(values):
                lower[j] += F(n, denom)*coeff
    smooth, residual = by_order()
    order_upper = smooth[1]+residual[1]+F(3773, 8*122880)
    tails = order_upper-prefixes[0], order_upper/6-prefixes[1]
    assert 0 < tails[0] < F("0.006367272589")
    assert 0 < tails[1] < F("0.002123243441")
    base, deep = tail_factors()
    upper = tuple(l + b*tails[0] + d*tails[1] for l, b, d in zip(lower, base, deep))
    return tuple(lower), upper, tails


def rounded_interval(low, high, digits=9):
    scale = 10**digits
    lo, hi = (low*scale).__floor__(), (high*scale).__ceil__()
    def fmt(k):
        return f"{k//scale}.{k%scale:0{digits}d}"
    return f"[{fmt(lo)}, {fmt(hi)}]"


def direct_pair_terms(s, t):
    h = abs(s-t)
    assert h > 0 and h % 2 == 0
    odd, v2 = remove_power(h, 2)
    scalar = F(2*2**v2-3, 8*2**v2)*sum(F(1, d) for d in range(1, odd+1) if odd % d == 0)
    shares = []
    for p, norms in ((3, (1, 4, 4)), (5, (9, 4, 4, 4, 4))):
        _, e = remove_power(h, p)
        by_p = []
        for j in range(p):
            term = norms[(j-s) % p]*norms[(j-t) % p]
            if e and (j-s) % p == 0:
                term += (p*p-1)*sum(F(1, p**i) for i in range(1, e))-1
            scale = p*(p*p-1)*sum(F(1, p**i) for i in range(e+1))
            by_p.append(F(term, scale))
        shares.append(by_p)
    return tuple(scalar*shares[0][j % 3]*shares[1][j % 5] for j in range(15))


def grouped_finite_terms(labels):
    mult = Counter(s for _, _, s in labels)
    amount = [F(0)]*15
    for m in range(1, max(mult)-min(mult)+1):
        a = weight(m)/m
        _, i, k = divisor_parts(m)
        if not a or i == 1 or k == 1:
            continue
        same = defaultdict(Counter)
        for s, v in mult.items():
            same[s % m][s % 15] += v
        for r in same.values():
            for (x, count_x), (y, count_y) in product(r.items(), repeat=2):
                for j, w in enumerate(coefficients(i, k, x, y)):
                    amount[j] += a*F(w*count_x*count_y, 180)
        for s, v in mult.items():
            for j, w in enumerate(coefficients(i, k, s, s)):
                amount[j] -= a*F(w*v*v, 180)
    return amount


def finite_tests():
    x = F(107, 4)
    lo, hi = x.__floor__(), (2*x).__floor__()
    labels = [(c, d, 3**c+5**d) for c, d in product(range(5), range(4)) if 3**c+5**d <= hi]
    assert [(c, d) for c, d, s in labels if s == 28] == [(1, 2), (3, 0)]
    available = [F(0)]*15
    for (_, _, s), (_, _, t) in product(labels, repeat=2):
        if s == t:
            continue
        b = max(s, t)
        length = max(0, hi-b+1)-max(0, lo-b+1)
        assert length == sum(n >= b for n in range(lo+1, hi+1))
        for j, v in enumerate(direct_pair_terms(s, t)):
            available[j] += length*v
    grouped = [F(0)]*15
    for n in range(lo+1, hi+1):
        eligible = [item for item in labels if item[2] <= n]
        for j, v in enumerate(grouped_finite_terms(eligible)):
            grouped[j] += v
    assert available == grouped

    norms = Counter(a*a+b*b for b in range(isqrt(hi)+1) for a in range(b+1))
    mult = Counter(s for _, _, s in labels)
    assert norms[0] == 1 and mult[28]**2*norms[0]**2 == 4
    equal = [0]*15
    for n in range(lo+1, hi+1):
        raw = sum(norms[n-s]**2 for (_, _, s), (_, _, t) in product(labels, repeat=2) if s == t)
        packed = sum(v*v*norms[n-s]**2 for s, v in mult.items())
        assert raw == packed
        equal[n % 15] += packed

    values, denom = joint_counts(4)
    counts = [sum(values[r][i] for r in ACTIVE) for i in range(4)]
    collide4 = F(sum(c*c for c in counts), denom**2)
    collide4and5 = F(sum(sum(values[r][i] for r in ACTIVE if r % 5 == j)**2
                         for j in (1, 2, 3, 4) for i in range(4)), denom**2)
    assert collide4 == F(1, 2) and collide4and5 == F(1, 4) != collide4*F(1, 4)
    for h in (2, 30, 180, 450, 2250, 20250):
        s, t = 2, 2+h
        terms = direct_pair_terms(s, t)
        expanded = [F(0)]*15
        for m in range(1, h+1):
            _, i, k = divisor_parts(m)
            if h % m == 0 and i != 1 and k != 1 and weight(m):
                for j, w in enumerate(coefficients(i, k, s, t)):
                    expanded[j] += weight(m)*F(w, 180*m)
        assert tuple(expanded) == terms

    print(f"Integer cut ({lo},{hi}] with {len(labels)} labels and equal-shift vector {tuple(equal)}")
    print("Matched availability sums and all four pairs of the shift-28 labels at n=28.")
    print("Collision mod 4 and mod 5: joint 1/4, marginal product 1/8.")


def rounded_caps(lower, upper, digits=9):
    scale = 10**digits
    return tuple(F((v*scale).__floor__(), scale) for v in lower), tuple(
                 F((v*scale).__ceil__(), scale) for v in upper)


def mod15_only(profiles, upper, mu_squared):
    total = [F(0), F(0)]
    for j, cap in enumerate(upper):
        group = sorted(profiles[j::15], reverse=True)
        assert cap > 60*mu_squared[1]*sum(f*f for f in group)
        for k in range(4):
            fixed, free = group[:k], group[k:]
            b, K = sum(free), 60*sum(f*f for f in fixed)
            slope_lo = (cap/mu_squared[1]-K)/b
            slope_hi = (cap/mu_squared[0]-K)/b
            if 60*max(free) <= slope_lo and (not fixed or slope_hi <= 60*min(fixed)):
                for end, u in enumerate(mu_squared):
                    total[end] += F(k, 60)+u*b*b/(cap-u*K)
                break
        else:
            raise AssertionError("Active set did not certify over the pi enclosure")
    return tuple(total)


DUAL = {
    (15, 0): F("1.66020168"), (15, 5): F("4.09802874"), (15, 10): F("4.08935589"),
    (6, 1): F("2.25987510"), (6, 3): F("0.95835791"), (6, 5): F("2.19024039"),
    (3, 0): F("3.00664690"), (3, 1): F("5.93769914"), (3, 2): F("5.90354042"),
}
PRIMAL = (
    3231658818, 1523963961, 2357004532, 3506028967, 2350215001, 1249635319,
    5284397244, 1523963961, 2357004532, 3506028967, 1377941172, 3016426403,
    5284397244, 3016426403, 2357004532, 2943527682, 2350215001, 3016426403,
    5284397244, 3016426403, 1379695681, 3506028967, 2350215001, 1533704376,
    5284397244, 1244788828, 2357004532, 3506028967, 2350215001, 1533704376,
    3231658818, 3016426403, 2357004532, 7722051592, 2350215001, 1249635319,
    5284397244, 3016426403, 2357004532, 7722051592, 1377941172, 1533704376,
    5284397244, 1523963961, 2357004532, 2943527682, 2350215001, 1533704376,
    5284397244, 1523963961, 1379695681, 7722051592, 2350215001, 3016426403,
    5284397244, 1244788828, 2357004532, 7722051592, 2350215001, 3016426403,
)


def sqrt_lower(value):
    scale = 10**16
    return F(isqrt((value*scale**2).__floor__()), scale)


def joint_support(profiles, lower, upper, mu_squared):
    constraints = {15: (lower, upper), 6: (SIX_LOW, SIX_HIGH), 3: (THREE_LOW, THREE_HIGH),
                   2: (PARITY_LOW, PARITY_HIGH), 1: ((F(0),), (TOTAL_HIGH,))}
    lo, hi = mu_squared
    candidate = tuple(max(60*hi*f*f, F(v-10, 10**12)) for f, v in zip(profiles, PRIMAL))
    assert len(candidate) == 60
    for m, (bottom, top) in constraints.items():
        for j, (a, b) in enumerate(zip(bottom, top)):
            assert a <= sum(candidate[j::m]) <= b
    feasible = sum(hi*f*f/z for f, z in zip(profiles, candidate))

    dual = -sum(v*constraints[m][1][j] for (m, j), v in DUAL.items())
    assert all(v > 0 for v in DUAL.values())
    for r, f in enumerate(profiles):
        penalty = sum(v for (m, j), v in DUAL.items() if r % m == j)
        assert penalty > 0
        b = lo*f*f
        floor = 60*b
        dual += F(1, 60)+penalty*floor if penalty*floor**2 >= b else 2*sqrt_lower(penalty*b)
    assert dual <= feasible
    return dual, feasible


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    finite_tests()
    lower, upper, tails = interval_table()
    print("Order-envelope tails:", *(rounded_interval(t, t, 12) for t in tails))
    caps = rounded_caps(lower, upper)
    for j, (lo, hi) in enumerate(zip(*caps)):
        print(f"mod 15 class {j:2}: {rounded_interval(lo, hi)}")
    profile = first_profiles()
    mu_squared = mu_squared_enclosure()
    only = mod15_only(profile, caps[1], mu_squared)
    combined = joint_support(profile, *caps, mu_squared)
    assert only[0] > F("0.870848494") and only[1] < F("0.870848496")
    assert combined[0] > F("0.884864400") and combined[1] < F("0.884864405")
    print("Mod-15 only relaxed optimum:", rounded_interval(*only, 10))
    print("Joint mod-15, mod-6, mod-3 and total relaxed optimum:", rounded_interval(*combined, 10))


if __name__ == "__main__":
    main()

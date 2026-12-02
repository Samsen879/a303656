"""One targeted 120-refinement of the A303656 support estimator."""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import isqrt, lcm

from allocation_input import (
    PARITY_HIGH, PARITY_LOW, SIX_HIGH, SIX_LOW, THREE_HIGH, THREE_LOW, TOTAL_HIGH,
)
from baseline import first_profiles, interval, lower_upper_mu, second_solution
from moment_inputs import GROUP15, GROUP60, ODD4

LIGHT, HEAVY = 2, 62
CLASSES = (LIGHT, HEAVY)
CUTOFF = 128


def cycle(base, modulus):
    seen = {}
    value = 1
    while value not in seen:
        seen[value] = len(seen)
        value = base * value % modulus
    return tuple(seen)[seen[value]:]


def strip(n, p):
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return n, e


def valuation_indices(m):
    odd, b = strip(m, 2)
    rest, i = strip(odd, 3)
    _, k = strip(rest, 5)
    return b, i, k


def dyadic_base(j, s, t):
    """The coefficient of the base term, in units of 1/128."""
    assert j % 2 == s % 2 == t % 2 == 0
    a, b = ((j - s) // 2) % 4, ((j - t) // 2) % 4
    gap = s - t
    if gap % 4:
        return 4 * ((a == 1 and b % 2 == 0) or (b == 1 and a % 2 == 0))
    if gap % 8:
        return 2 * (a % 2 == 0)
    if gap % 16:
        return (2, 8, 0, 0)[a]
    return (1, 8, 4, 0)[a]


def odd_kernel(p, j, s, t, deep):
    """The kernel at p, in units of 1/6 or 1/30."""
    at_s, at_t = (s - j) % p == 0, (t - j) % p == 0
    if deep:
        return (6 if p == 3 else 30) * (at_s and at_t)
    if p == 3:
        return 0 if at_s and at_t else 1 if at_s or at_t else 4
    return 20 if at_s and at_t else 9 if at_s or at_t else 4


def kernel(m, indices, j, s, t):
    b, i, k = indices
    if b:
        two = F(3, 8 * m) * (j % 8 == s % 8 == t % 8)
    else:
        two = F(dyadic_base(j, s, t), 128 * m)
    return two * F(odd_kernel(3, j, s, t, i >= 2), 6) * F(odd_kernel(5, j, s, t, k >= 2), 30)


def allowed(indices):
    b, i, k = indices
    return (b == 0 or b >= 5) and i != 1 and k != 1


def joint_counts(m):
    modulus = lcm(m, 240)
    left, right = cycle(3, modulus), cycle(5, modulus)
    cells = defaultdict(Counter)
    for a, b in product(left, right):
        shift = a + b
        cells[shift % m][shift % 240] += 1
    denominator = len(left) * len(right)
    phase_counts = Counter()
    for counts in cells.values():
        phase_counts.update(counts)
    native = {((3**c + 5**d) % 240) for c, d in product(range(1, 5), repeat=2)}
    assert set(phase_counts) == native and len(native) == 16
    assert all(16 * count == denominator for count in phase_counts.values())
    return cells, denominator


def prefix(limit):
    lower = {j: F(0) for j in CLASSES}
    used = 0
    for m in range(1, limit + 1):
        indices = valuation_indices(m)
        if not allowed(indices):
            continue
        used += 1
        cells, denominator = joint_counts(m)
        pairs = Counter()
        for counts in cells.values():
            for (s, a), (t, b) in product(counts.items(), repeat=2):
                pairs[s, t] += a * b
        for j in CLASSES:
            lower[j] += sum(mass * kernel(m, indices, j, s, t)
                            for (s, t), mass in pairs.items()) / denominator**2
    return lower, used


def first_split():
    norm_count = Counter((a*a + b*b) % 120 for a, b in product(range(120), repeat=2))
    shifts = [3**c + 5**d for c, d in product(range(1, 5), repeat=2)]
    return {j: F(sum(norm_count[(j-s) % 120] for s in shifts), 16 * 120**2)
            for j in CLASSES}


def divisors(n):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if n != d*d:
                yield n//d


def coarse_dyadic(v, k):
    k %= 4
    if v == 1:
        return F(1, 32) * (k % 2 == 0)
    if v == 2:
        return (F(1, 32), F(1, 8), F(0), F(0))[k]
    return (F(1, 16) - F(3, 8 * 2**v), F(1, 8), F(1, 16), F(0))[k]


def fine_dyadic(j, s, t):
    gap = abs(s-t)
    _, v = strip(gap, 2)
    if v == 1:
        return F(dyadic_base(j, s, t), 128)
    return coarse_dyadic(v-1, (j-t)//2)/2


def exact_odd(p, j, s, t):
    _, e = strip(abs(s-t), p)
    n = 1 if p == 3 else 9
    left, right = (n if (j-x) % p == 0 else 4 for x in (s, t))
    common_zero = (j-s) % p == (j-t) % p == 0
    base = F(left * right - common_zero, p * (p*p-1))
    return base + common_zero * sum(F(1, p**i) for i in range(2, e+1))


def r(k):
    if k < 0:
        return 0
    return sum((b := isqrt(k-a*a))**2 == k-a*a and b >= a
               for a in range(isqrt(k//2)+1))


def finite_controls():
    # The chart forced by a gap of 2 moves with the physical shifts.
    assert r(6-2)*r(6-4) == r(10-6)*r(10-8) == 1
    assert r(10-2)*r(10-4) == r(14-6)*r(14-8) == 0
    assert fine_dyadic(2, 2, 4) == fine_dyadic(6, 6, 8) == 0
    assert fine_dyadic(6, 2, 4) == fine_dyadic(2, 6, 8) == F(1, 32)

    # Native pairs selecting opposite lifts of the actual target class.
    assert r(62-4)*r(62-26) == r(122-6)*r(122-32) == 1
    assert r(122-4)*r(122-26) == r(62-6)*r(62-32) == 0

    # Even a common phase modulo 240 leaves the high v_2 part to divisor tests.
    anchor, small, large = 3**2 + 5**3, 3**0 + 5**1, 3**0 + 5**5
    assert (anchor, small, large) == (134, 6, 3126)
    assert small % 240 == large % 240
    assert dyadic_base(6, anchor, small) == dyadic_base(6, anchor, large) == 1
    assert fine_dyadic(6, anchor, small) == F(29, 1024)
    assert fine_dyadic(6, anchor, large) == F(1, 128)

    # Verify every local dyadic stratum and the positive divisor expansion.
    native = [2, 4, 6, 8, 14, 26, 28, 32, 34, 52, 86, 106, 134, 3126]
    cases = list(product(native, repeat=2))
    cases += [(2, 2+u*2**v) for u, v in product((1, 3, 5), range(1, 10))]
    for s, t in cases:
        if s == t:
            continue
        gap = abs(s-t)
        odd, v = strip(gap, 2)
        sigma = sum(F(1, d) for d in divisors(odd) if d % 3 and d % 5)
        factors = [(d, valuation_indices(d)) for d in divisors(gap)]
        for j in CLASSES:
            new = sum(kernel(d, indices, j, s, t)
                      for d, indices in factors if allowed(indices))
            old = fine_dyadic(j, s, t) * sigma * exact_odd(3,j,s,t) * exact_odd(5,j,s,t)
            assert new == old, (j, s, t, new, old)
        for j in range(0, 60, 2):
            assert fine_dyadic(j,s,t)+fine_dyadic(j+60,s,t)==coarse_dyadic(v,j-t)

    # Real cuts, both label orders, zero atom and the two labels of shift 28.
    x = F(107, 4)
    labels = [(0, 0, 2), (1, 0, 4), (0, 1, 6), (1, 1, 8),
              (0, 2, 26), (1, 2, 28), (3, 0, 28)]
    duplicate_pairs = 0
    for low, high in ((F(0), x), (x, 2*x)):
        integers = range(low.__floor__()+1, high.__floor__()+1)
        for _, _, s in labels:
            for _, _, t in labels:
                for n in integers:
                    if n % 2:
                        continue
                    full = r(n-s)*r(n-t)
                    assert full == r((n-s)//2)*r((n-t)//2)
                    if abs(s-t) % 4 == 2 and n >= max(s,t):
                        assert not full or dyadic_base(n,s,t)
                    if n == 28 and {s,t} == {26,28}:
                        duplicate_pairs += full
    assert duplicate_pairs == 4
    print("Native lifted and excluded residues, dyadic tails, both cuts and four ordered pairs at 28 checked.")


def check_coarse(z, profile, mhi):
    assert all(lo <= value <= hi for (lo, hi), value in zip(GROUP60, z))
    assert all(60*(mhi*f)**2 <= value for f, value in zip(profile, z))
    for modulus, bounds in ((2, zip(PARITY_LOW, PARITY_HIGH)), (3, zip(THREE_LOW, THREE_HIGH)),
                            (6, zip(SIX_LOW, SIX_HIGH)), (15, GROUP15)):
        assert all(lo <= sum(z[r::modulus]) <= hi for r,(lo,hi) in enumerate(bounds))
    assert all(lo <= sum(z[r::4]) <= hi for r,(lo,hi) in ODD4.items())
    assert sum(z) <= TOTAL_HIGH


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    mlo, mhi = lower_upper_mu()
    finite_controls()
    f = first_profiles()
    first = first_split()
    assert first == {LIGHT: F(11,2400), HEAVY: F(1,100)}
    total_f = sum(first.values())
    assert total_f == f[LIGHT] == F(7,480)
    rho = first[HEAVY]/total_f

    # Only these two new second-moment lower inputs are evaluated.
    lower, used = prefix(CUTOFF)
    for j in CLASSES:
        print(f"mod-120 class {j} positive prefix:", interval(lower[j], lower[j], 15))
    print(f"Used {used} nonnegative divisor terms through {CUTOFF}.")
    with redirect_stdout(StringIO()):
        star = second_solution()

    total_low, total_upper = GROUP60[LIGHT]
    heavy = lower[HEAVY]
    delta = heavy - rho*total_upper
    assert delta > 0 and heavy > total_upper/2
    print("Uniform second split defect:", interval(delta, delta, 15))
    defect_cubed = delta**2 * sum(1/m for m in first.values())
    print("Uniform third surplus over its own coarse Jensen value:",
          interval(defect_cubed/mhi, defect_cubed/mlo, 15))
    direct_gap = (total_f*delta)**2 / (total_upper*heavy*(total_upper-heavy))
    capacity_hi = 120*(mhi*first[HEAVY])**2
    assert rho*total_upper < capacity_hi < heavy
    capacity_defect = capacity_hi-rho*total_upper
    capacity_certificate_hi = (mhi*total_f*capacity_defect)**2 / (
        total_upper*capacity_hi*(total_upper-capacity_hi))
    assert mlo*mlo*direct_gap > capacity_certificate_hi
    print("Upper enclosure of the heavy capacity floor:", interval(capacity_hi,capacity_hi,15))
    old = sum(fj*fj/zj for fj,zj in zip(f,star))
    print("Direct support certificate:", interval(mlo*mlo*(old+direct_gap), mhi*mhi*(old+direct_gap)))
    print("Guaranteed added support mass:", interval(mlo*mlo*direct_gap, mhi*mhi*direct_gap))

    # Coarse lower endpoints and one finer extremizer minimize the absolute bound.
    # Using the upper enclosure for mu checks both fine capacity floors.
    z = [lo for lo, _ in GROUP60]
    check_coarse(z, f, mhi)
    light = total_low - heavy
    assert light >= lower[LIGHT] and heavy > rho*total_low
    assert heavy >= 120*(mhi*first[HEAVY])**2
    assert light >= 120*(mhi*first[LIGHT])**2
    local = light**2/first[LIGHT] + heavy**2/first[HEAVY]
    coarse_local = z[LIGHT]**2/total_f
    target = star[LIGHT]**2/total_f
    assert coarse_local < local < target
    print("Absolute class-2 Jensen floor:", interval(local/mhi, local/mlo))
    print("Class-2 optimizer threshold:", interval(target/mhi, target/mlo))
    minimum = [zi*zi/fi for zi,fi in zip(z,f)]
    minimum[LIGHT] = local
    thresholds = [zi*zi/fi for zi,fi in zip(star,f)]
    for key in range(3):
        value, threshold = sum(minimum[key::3]), sum(thresholds[key::3])
        assert value < threshold
        print(f"Absolute floor mod-3 class {key}:", interval(value/mhi,value/mlo))
    assert sum(minimum)<sum(thresholds)
    old_absolute = sum(zi*zi/fi for zi,fi in zip(z,f))
    print("Original full Jensen floor:", interval(old_absolute/mhi,old_absolute/mlo))
    print("Absolute full Jensen floor:", interval(sum(minimum)/mhi,sum(minimum)/mlo))
    print("The exact feasible two-point model stays below all tested fixed third thresholds.")


if __name__ == "__main__":
    main()

"""Exact replay of the joint mod-6/mod-3 allocation."""

from collections import Counter
from fractions import Fraction as F


SIX_LOW = tuple(map(F, (
    "0.046535166084", "0.019114746826", "0.019963747605",
    "0.048751486545", "0.019905955366", "0.019163401468",
)))
SIX_HIGH = tuple(map(F, (
    "0.048967503332", "0.020651139111", "0.021806506462",
    "0.050799377600", "0.021748697709", "0.020699793753",
)))
THREE_LOW = tuple(map(F, ("0.095293024798", "0.039024695549", "0.039131175457")))
THREE_HIGH = tuple(map(F, ("0.099537873191", "0.042208741467", "0.042315221375")))
PARITY_LOW = tuple(map(F, ("0.086383029271", "0.087016801503")))
PARITY_HIGH = tuple(map(F, ("0.092701431602", "0.092299749332")))
TOTAL_HIGH = F("0.184361195934")


def first_profiles():
    norms = Counter((a*a + b*b) % 60 for a in range(60) for b in range(60))
    for base, period in ((3, 4), (5, 2)):
        cycle = [pow(base, j, 60) for j in range(1, period + 1)]
        assert len(set(cycle)) == period and pow(base, period + 1, 60) == cycle[0]
    shifts = tuple(3**c + 5**d for c in range(1, 5) for d in range(1, 3))
    rho_4 = (F(1, 4), F(1, 2), F(1, 4), F(0))
    profiles = []
    for r in range(60):
        direct = F(sum(norms[(r - s) % 60] for s in shifts), 8 * 60**2)
        a3 = F(4, 9) if r % 3 == 0 else F(5, 18)
        a5_even = F(4, 25) + F(1, 10) * (r % 5 in (1, 4))
        a5_odd = F(4, 25) + F(1, 10) * (r % 5 in (2, 3))
        crt = a3 * (rho_4[(r-2) % 4] * a5_even + rho_4[r % 4] * a5_odd) / 2
        assert direct == crt > 0
        profiles.append(crt)
    assert sum(profiles) == 1
    return profiles


def arctan_sum(x, terms):
    return sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(terms))


def mu_squared_enclosure():
    # arctan(1/2) + arctan(1/3) = pi/4 by the addition formula.
    def mu(terms):
        return (arctan_sum(F(1, 2), terms) + arctan_sum(F(1, 3), terms)) / 2

    return mu(24)**2, mu(25)**2


def verify_group(values, budget, floor_at_or_above, mu_sq):
    floor = tuple(f for f in values if f >= floor_at_or_above)
    free = tuple(f for f in values if f < floor_at_or_above)
    k = 60 * sum(f*f for f in floor)
    b = sum(free)
    assert b > 0
    slope_low = (budget / mu_sq[1] - k) / b
    slope_high = (budget / mu_sq[0] - k) / b
    assert 60 * max(free) < slope_low <= slope_high
    if floor:
        assert slope_high < 60 * min(floor)
    objective = tuple(F(len(floor), 60) + u*b*b / (budget-u*k) for u in mu_sq)
    return len(floor), b, k, (slope_low, slope_high), objective


def decimal(value, digits):
    scale = 10**digits
    units = value*scale
    assert units.denominator == 1
    whole, tail = divmod(units.numerator, scale)
    return f"{whole}.{tail:0{digits}d}"


def outward(low, high, digits):
    scale = 10**digits
    lo = F((low*scale).__floor__(), scale)
    hi = F((high*scale).__ceil__(), scale)
    return f"[{decimal(lo, digits)}, {decimal(hi, digits)}]"


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact replay checks execute.")
    profiles = first_profiles()
    mu_sq = mu_squared_enclosure()
    budgets = [F(0)] * 6
    cap_classes = (3, 1, 5)
    for j, capped in enumerate(cap_classes):
        mate = (capped + 3) % 6
        budgets[capped] = SIX_HIGH[capped]
        budgets[mate] = THREE_HIGH[j] - budgets[capped]

    assert all(lo < b <= hi for lo, b, hi in zip(SIX_LOW, budgets, SIX_HIGH))
    assert all(THREE_LOW[j] < budgets[j] + budgets[j+3] == THREE_HIGH[j] for j in range(3))
    assert sum(budgets) < TOTAL_HIGH < sum(SIX_HIGH)
    assert all(THREE_HIGH[j] < SIX_HIGH[j] + SIX_HIGH[j+3] for j in range(3))
    parity = tuple(sum(budgets[p::2]) for p in range(2))
    assert all(lo < b < hi for lo, b, hi in zip(PARITY_LOW, parity, PARITY_HIGH))

    groups = []
    for j, budget in enumerate(budgets):
        values = profiles[j::6]
        floor_threshold = max(values) if j in cap_classes else F(1)
        floor_count, b, k, slope, objective = verify_group(values, budget, floor_threshold, mu_sq)
        print(f"mod 6 class {j}: budget {decimal(budget, 12)}, "
              f"floors {floor_count}, B={b}, K={k}")
        groups.append((slope, objective))
    for j, capped in enumerate(cap_classes):
        mate = (capped + 3) % 6
        assert groups[capped][0][1] < groups[mate][0][0]
        print(f"mod 3 class {j}: slope in capped class {capped} < slope in class {mate}")

    legacy_thresholds = (F(7, 300), F(13, 720), F(13, 720))
    legacy = [
        verify_group(profiles[j::3], THREE_HIGH[j], floor, mu_sq)[-1]
        for j, floor in enumerate(legacy_thresholds)
    ]
    new_lo, new_hi = (sum(group[1][end] for group in groups) for end in range(2))
    old_lo, old_hi = (sum(group[end] for group in legacy) for end in range(2))
    assert F("0.879200648842") < new_lo <= new_hi < F("0.879200648843")
    assert F("0.874940550065") < old_lo <= old_hi < F("0.874940550066")
    gain_lo, gain_hi = 100 * (new_lo - old_hi), 100 * (new_hi - old_lo)
    assert F("0.4260098776675") < gain_lo <= gain_hi < F("0.4260098776685")

    print("total", decimal(sum(budgets), 12))
    print("parity", *(decimal(x, 12) for x in parity))
    print("six independent caps violate all three mod-3 caps and the total cap")
    print("mod-3-only support", outward(old_lo, old_hi, 12))
    print("joint support", outward(new_lo, new_hi, 12))
    print("gain in percentage points", outward(gain_lo, gain_hi, 13))


if __name__ == "__main__":
    main()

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


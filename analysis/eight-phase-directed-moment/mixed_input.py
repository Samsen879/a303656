"""Archived 61-cell optimizer and directed omitted order envelopes."""
from fractions import Fraction as F

from allocation_input import SIX_HIGH, THREE_HIGH
from baseline import fill
from fine_input import check_coarse
from moment_inputs import GROUP15, GROUP60

def optimize(load, split, profile, mu_hi):
    marked = 2
    uppers = [hi for _,hi in GROUP60]
    new_z = [F(0)]*60
    prices = {}
    for j in range(3):
        even = j if not j % 2 else j+3
        group15 = next(r for r in range(0,15,5) if r%3==j)
        even5, even_unit, odd5, odd_unit = [], [], [], []
        for r in range(j,60,3):
            lists = (even5, even_unit) if not r%2 else (odd5,odd_unit)
            lists[bool(r%5)].append(r)
        for r in odd5:
            new_z[r] = uppers[r]
        odd_fixed = sum(new_z[r] for r in odd5)
        even5_budget = GROUP15[group15][1] - odd_fixed
        even_unit_budget = SIX_HIGH[even] - even5_budget
        if marked in even_unit:
            new_z[marked] = uppers[marked]
            even_unit.remove(marked)
            even_unit_budget -= new_z[marked]
        odd_unit_budget = THREE_HIGH[j] - SIX_HIGH[even] - odd_fixed
        p_hi = fill(even5,even5_budget,profile,uppers,new_z)
        p_mid = fill(even_unit,even_unit_budget,profile,uppers,new_z)
        p_lo = fill(odd_unit,odd_unit_budget,profile,uppers,new_z)
        prices[3,j], prices[6,even], prices[15,group15] = p_lo, p_mid-p_lo, p_hi-p_mid
    check_coarse(new_z,profile,mu_hi)
    for (q,r),value in prices.items():
        cap = {3:THREE_HIGH,6:SIX_HIGH,15:[hi for _,hi in GROUP15]}[q][r]
        assert value >= 0 and sum(new_z[r::q]) == cap
    for r, z in enumerate(new_z):
        price = sum(v for (q,j),v in prices.items() if r%q==j)
        derivative = (profile[r]/z)**2 if r!=marked else (split[2]/(z-load))**2
        assert derivative>=price if z==uppers[r] else derivative==price
    result = sum(profile[r]**2/z for r,z in enumerate(new_z) if r!=marked)
    result += split[62]**2/load + split[2]**2/(new_z[marked]-load)
    return new_z, result


TAIL_ENVELOPES = {
    (0, 0): F("0.001678724883"),
    (0, 2): F("0.000411582467"),
    (4, 0): F("0.001127462501"),
    (4, 2): F("0.000433181481"),
}

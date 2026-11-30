from fractions import Fraction as F

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def exp_bounds(value):
    x = F(value)
    term = total = F(1)
    for n in range(1, 101):
        term = term*x/n
        total += term
    return total, total + term*x/101/(1-x/102)

lo, hi = exp_bounds(1)
assert F(158,10)**2 < 250 < F(159,10)**2
assert hi**18 < 78000000 < 39480499 + 2496966*F(158,10)
assert 39480499 + 2496966*F(159,10) < 80000000 < lo**19
assert hi**3 < 44 < 49 < lo**4
assert hi**2 < 10 and lo**3 > 20 and lo**5 > 125
assert 24**2 - 23*5**2 == 39480499**2 - 250*2496966**2 == 1

log4_hi, sqrt3_hi = F(1387,1000), F(1733,1000)
assert exp_bounds(log4_hi)[0] > 4 and sqrt3_hi**2 > 3
coefficient = F(7,5)*30**6*3**4*sqrt3_hi*16*(1+log4_hi)
assert coefficient < 55*10**11 and coefficient*8*38 < 17*10**14
K = 17*10**14*F(51,50)
assert K*4/10**14 < F(347,5) and K*36 < F(10**50,4)

m0 = R + 18*M
assert R > 10**100
assert m0 > 5*10**101 * 10**14 * 3*len(str(m0))
print("Exact constant checks pass. Frozen minimum exponent has",
      len(str(m0)), "digits.")

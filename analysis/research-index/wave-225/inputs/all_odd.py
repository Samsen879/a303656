from fractions import Fraction as F

K = F(15007470831624601, 14371504259765625)
J = K * F(2268000, 3220063) * F(1575, 1095)
assert J == F(3131932635744, 2960479184375) < F(9,8)
assert F(1,36) / F(3,4) * F(5,6) == F(5,162)
assert F(162,5)*F(9,8) == F(729,20)

# Recheck the separate Gaussian threshold increment in #1166.
a = F(1,2**160)
error = 2**(12+5*384//16)*2*a + F(1,2**(384-28))/a**2
assert error == F(513,68719476736)
assert F(224885250841757,10**18)+error < F(224893,10**9)
assert F(227577731963248,10**18)+error < F(227586,10**9)

def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

# Native shift 8 = 3+5. At p=7, the three columns are
# coarse survivor, all-odd survivor, valuation-one survivor.
for n, flags in (
    (8+7**3, (False, False, True)),
    (8+7**2, (False, True, True)),
    (8+11,   (True,  True, True)),
):
    e = valuation(n-8,7)
    assert (e == 0, e % 2 == 0, e != 1) == flags
assert 49 == 7**2+0**2
assert valuation(11,11) == 1  # survives through 7, fails true norm


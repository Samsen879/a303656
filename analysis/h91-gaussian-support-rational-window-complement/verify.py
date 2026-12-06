from fractions import Fraction
from math import gcd, isqrt

Z = 127600000000000000000775808
x = 624112000744805587759636191
p, q = 22, 5
KZ = 200*Z*Z + 36
N = p*p - 11*q*q
center, reach = Fraction(KZ*q*q, N), Fraction(Z, q)

for offset, y in [(0, 25155775499427941), (2, 25155776513847941)]:
    D = x*x + y*y
    F = D*(KZ + 11*D) - 16
    v2, rem = divmod(F, 100)
    assert gcd(x, y) == 1 and D % 40 == 2 and rem == 0
    assert [v2 % prime for prime in (8,5,11,29)] == [1,1,9,1]
    assert 17*Z*Z <= D <= 29*Z*Z
    assert center+offset*reach <= D <= center+(offset+1)*reach
    assert isqrt(F)**2 != F

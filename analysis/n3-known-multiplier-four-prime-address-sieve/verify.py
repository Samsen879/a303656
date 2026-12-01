from fractions import Fraction
from math import gcd, isqrt, lcm

p, q = 39929, 67362697
P = 114399845016951322909879911366867541743002035181
C, tail = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*p)
assert tail == 0 and C.bit_length() == 832
D = 25000**2 * 49 * p
n = D*C
r, tail = divmod(25000**2*(3**113 - 7986363) + 8*5**70 + 1, 9)
assert tail == 0 and r == 3*1627*37*41*q*P
assert gcd(n, r) == gcd(C, D) == 1
for power, modulus, expected in [(64, 8, 1), (49, 7, 3), (5**10, 5, 4)]:
    assert (n//power * pow(r, -1, modulus)) % modulus == expected

assert all(p % d for d in range(2, isqrt(p)+1))
assert p-1 == 8*7*23*31
assert pow(3, p-1, p) == 1
assert all(pow(3, (p-1)//d, p) != 1 for d in (2, 7, 23, 31))
for base, log in zip((37, 41, q, P, 3, 1627),
                     (15715, 8712, 10749, 19626, 1, 20475)):
    assert pow(3, log, p) == base % p
assert gcd(10749, p-1) == 1
assert pow(q, 2, 5) != 1 and pow(q, 4, 5) == 1
assert pow(q, 4, 25) != 1

def ratio(c, m):
    return (r//37 * pow(37, -2, m) * pow(41, 13, m) * pow(q, c, m) * P) % m

assert pow(q, 168, 64*49*5) == 1
assert [ratio(117, m) for m in (64, 49, 5)] == [1, 15, 1]
cstar = (-35350 + 3*15715 - 13*8712 - 19626) * pow(10749, -1, p-1) % (p-1)
assert cstar == 39653 and cstar % 56 == 117 % 56 and ratio(cstar, p) == 1

M = lcm(32, 42, 12500, p-1)
assert M == 1497300000
for m in (64, 49, 15625, p):
    assert pow(37, M, m) == pow(q, M, m) == 1

for c, at5, atp in [(151286973, 1, 13232),
                     (112436973, 1, 1),
                     (301016973, 6251, 13232)]:
    assert c % 168 == 117
    assert [ratio(c, m) for m in (64, 49, 15625, p)] == [1, 15, at5, atp]
    z = (at5-1)//3125
    print(c, "5 pass", (1-z*z) % 5 in (1, 4), "39929 pass", atp != 1)

density = (1 - Fraction(23, 30*625))*Fraction(712, 713)
assert density == Fraction(6666812, 6684375)

from fractions import Fraction
from math import gcd, prod

M = 216 * prod((7, 19, 31, 11, 71))
a = 1339546211 % M
X, Y, q = 10**12, 101 * M, 43
shifts = [3**c + 5**8 for c in (10, 12, 16)]

assert a % 216 == 179
assert all(gcd(a-s, M) == 1 and (a-s) % 4 == 1 for s in shifts)
assert [s % q for s in shifts] == [23, 17, 36]
physical = range(X+1+(a-X-1) % M, X+Y+1, M)

total = occupied = 0
mass = occupied_mass = absolute_error = Fraction(0)
for u in range(q+1, 2*q+1):
    if gcd(u, M*q) != 1:
        continue
    hits = 0
    for s in shifts:
        for t in shifts:
            if s == t:
                continue
            j0 = (a-s) * pow(u, -1, M) % M
            k0 = ((t-s)*pow(u, -1, q)-j0) * pow(M, -1, q) % q
            r = s + u*(j0+M*k0)
            period = M*u*q
            count = (X+Y-r)//period - (X-r)//period
            direct = sum((n-s) % u == 0 and (n-t) % q == 0
                         for n in physical)
            assert count == direct
            hits += count
    main = Fraction(6*Y, M*u*q)
    assert 0 < main < 1
    total += hits
    mass += main
    absolute_error += abs(hits-main)
    if hits:
        occupied += 1
        occupied_mass += main

assert (total, occupied) == (3, 3)
assert mass == Fraction(5928578477618400576, 2732241917710537349)
assert occupied_mass == Fraction(7780434, 11509595)
assert total - occupied_mass == Fraction(26748351, 11509595)
assert absolute_error == total + mass - 2*occupied_mass

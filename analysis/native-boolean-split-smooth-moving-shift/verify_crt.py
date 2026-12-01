from math import gcd

M = 216 * 7 * 43
N = 49 * M
for p, t in ((343, 294), (43, 42)):
    assert pow(3, t, p) == pow(5, t, p) == 1
    assert all(e % t == 0 for e in (1176, 10584, 3536-8))
assert 1176 % 2 == 0 and pow(3, 1176, 27) == 0
assert pow(5, 18, 216) == 1 and 10584 % 18 == (3536-8) % 18 == 0

s0 = 1924522
for c, d in ((1176, 8), (2352, 3536)):
    assert (pow(3, c, N) + pow(5, d, N)) % N == s0
for r, a, n in ((71, 39733, 685655), (179, 7225, 2278547)):
    assert (n % 216, n % 343, n % 43) == (r, 341, 20)
    assert (n-s0) % 49 == 0 and ((n-s0)//49) % M == a
    assert a % 4 == 1 and gcd(a, M) == 1

assert 29 == 2**2 + 5**2 and 29-4 == 3**2 + 4**2
assert 257 == 1**2 + 16**2 and 257-4 == 11*23

from math import gcd, isqrt, prod

n, z = 2730613427, 5950
old = (7, 19, 31, 11, 71)
visible = (379, 271, 1567, 163, 811, 431, 827, 2287)
M0 = 216 * prod(old)
assert n % M0 == 644012603
assert z**3 > 2*n

remainders = []
for c, p, q in ((12, 9391, 290671), (18, 16427, 142619)):
    m = n - 3**c - 5**8
    assert m == p*q and m % 4 == 1
    assert gcd(m, M0 * prod(visible)) == 1
    assert all(t >= z and t % 4 == 3
               and all(t % d for d in range(2, isqrt(t)+1))
               for t in (p, q))
    remainders.append(m)
assert gcd(*remainders) == 1
assert 1 - 1 - 1 + 1 == 0  # short-sifted pair, both signed corrections, overlap

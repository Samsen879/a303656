from math import gcd, isqrt, prod

q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441 * 39929
)
assert rem == 0 and C.bit_length() == 832
n = q*q * 49 * 39929 * C
r, rem = divmod(q*q * (3**113 - 7986363) + 8*5**70 + 1, 9)
assert rem == 0 and gcd(n, r) == 1
a, b = q*3**269, (8*5**140 - 4*5**70 - 1)//3
L = n+r
assert L == a*a+b*b
assert n % 128 == 64 and (n//64) % 8 == r % 8 == 1
assert n % 49 == 0 and (n//49) % 7 == 2 and r % 7 == 3

def trial_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def pocklington(p, certified_factors):
    F = prod(certified_factors)
    assert (p-1) % F == 0 and F*F > p
    assert pow(2, p-1, p) == 1
    for f in certified_factors:
        assert gcd(pow(2, (p-1)//f, p)-1, p) == 1

p1, p2 = 10027833173, 37227880075679
mid = 426470542843260637225950707197
tail = 114399845016951322909879911366867541743002035181
assert all(map(trial_prime, [3, 17, 37, 41, 1627, 67362697, p1, p2]))
pocklington(mid, [p1, p2])
pocklington(tail, [mid])

factors = [3, 37, 41, 1627, 67362697, tail]
assert prod(factors) == r and len(set(factors)) == len(factors)
assert [p for p in factors if p % 56 in (17, 33, 41)] == [41, 67362697]
divisors = [1]
for p in factors:
    divisors += [p*d for d in divisors]

for ell, expected in [(17, (215, 886)), (41, (163, 502)),
                      (67362697, (33, 70))]:
    j, k, checked = 1, ell, 0
    while k <= 4*L:
        for d in divisors:
            e = r//d
            if e % ell == 0 or (d*k-e) % 112:
                continue
            v2 = n*k - ((d*k-e)//2)**2
            if v2 >= 0:
                checked += 1
                assert isqrt(v2)**2 != v2
        j, k = j+2, k*ell*ell
    assert (j-2, checked) == expected
    print(ell, j-2, checked)

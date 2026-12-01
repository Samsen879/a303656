from itertools import combinations
from math import gcd, isqrt, prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0 and gcd(n, r) == 1
L, H = n+r, 4*(n+r)
assert n % 128 == 64 and n % 49 == 0 and (n//49) % 7 == 2
assert r % 16 == 1 and r % 7 == 3

def prime_small(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def pocklington(p, certified_factors):
    F = prod(certified_factors)
    assert (p-1) % F == 0 and F*F > p
    assert pow(2, p-1, p) == 1
    for f in certified_factors:
        assert gcd(pow(2, (p-1)//f, p)-1, p) == 1

s, t = 10027833173, 37227880075679
mid = 426470542843260637225950707197
P = 114399845016951322909879911366867541743002035181
small = [3, 37, 41, 1627, 67362697]
assert all(map(prime_small, small + [s, t]))
pocklington(mid, [s, t])
pocklington(P, [mid])
factors = small + [P]
assert len(set(factors)) == 6 and prod(factors) == r

D = [1]
for p in factors:
    D += [p*d for d in D]
assert sum(d*d % 16 == 9 for d in D if d < r//d) == 16

def powers(p):
    x = p
    while x <= H*H:
        yield x, x % 112
        x *= p

bases = [37, 41, 67362697, P]
expected = [51107, 10487, 1720, 20216, 1184, 304]
for (p, q), want in zip(combinations(bases, 2), expected):
    ds = [(d, r//d, d % p == 0, d % q == 0) for d in D]
    q_powers = list(powers(q))
    checked = 0
    for x, xm in powers(p):
        for y, ym in q_powers:
            km = xm*ym
            if km % 8 != 1 or km % 7 not in (3, 5, 6):
                continue
            nk = n*x*y
            for d, e, px, py in ds:
                xm_side, ym_side = (xm, 1) if px else (1, xm)
                xn_side, yn_side = (ym, 1) if py else (1, ym)
                if (d*xm_side*xn_side - e*ym_side*yn_side) % 112:
                    continue
                X = d*(x if px else 1)*(y if py else 1)
                Y = e*(1 if px else x)*(1 if py else y)
                if X >= Y:
                    continue
                v2 = nk - ((Y-X)//2)**2
                if v2 >= 0:
                    checked += 1
                    assert isqrt(v2)**2 != v2
    assert checked == want
    print(p, q, checked)

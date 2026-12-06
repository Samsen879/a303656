from array import array
from collections import Counter
from fractions import Fraction as F
from heapq import heappush, heapreplace
from itertools import product
from math import gcd, isqrt

Y, T, R = 35801, 10**7, 10**24

def up(n, d):
    return (n + d - 1) // d

spf = array("I", range(T + 1))
for q in range(2, isqrt(T) + 1):
    if spf[q] == q:
        for n in range(q*q, T + 1, q):
            if spf[n] == n:
                spf[n] = q

def factors(n):
    while n > 1:
        q, power = spf[n], 1
        while n % q == 0:
            n, power = n // q, power * q
        yield q, power

def order(g, p, fac):
    d = p - 1
    for q, _ in fac:
        while d % q == 0 and pow(g, d//q, p) == 1:
            d //= q
    return d

def projected(n, previous):
    a = 1
    for q, power in factors(n):
        old = previous.get(q, 1)
        if power > old:
            a *= power // old
            previous[q] = power
    return a

def keep(heap, limit, row):
    if len(heap) < limit:
        heappush(heap, row)
    elif row > heap[0]:
        heapreplace(heap, row)

left, right = {}, {}
top, fresh, part = [], [], []
counts, gains = Counter(), Counter()
inv, base = R, 0
D = 0
for p in range(7, T + 1, 4):
    if spf[p] != p:
        continue
    fac = list(factors(p - 1))
    A, raw = order(9, p, fac), order(5, p, fac)
    B = raw // gcd(raw, 18)
    a, b = projected(A, left), projected(B, right)
    if p > Y:
        z = max(a, b)
        old = up(inv*p, (p-1)**2 * max(A, B))
        cheap = min(old, up(inv*(p-z), (p-1)**2*z))
        kind = "fresh" if (A, B) == (a, b) else "part" if z > 1 else "shared"
        counts[kind] += 1
        if kind == "fresh":
            D += cheap
        gains[kind] += old - cheap
        base += old
        row = (old, p, A, B, a, b, inv, cheap)
        keep(top, 40, row)
        if kind == "fresh":
            keep(fresh, 15, row)
        elif kind == "part":
            keep(part, 15, row)
    inv = up(inv*p, p-1)

assert base == 10980334048499900119
assert counts == {"fresh": 38137, "part": 39008, "shared": 253339}
assert sum(gains.values()) == 483167440949741586

def bezout(a, b):
    if not b:
        return 1, 0
    x, y = bezout(b, a % b)
    return y, x - (a//b)*y

def stat(p, g, a, b, z):
    h = gcd(a, b)
    L = a*b//h
    e, f = bezout(L//a, L//b)
    dx = pow(g, ((p-1)//a)*e, p)
    dy = pow(g, -((p-1)//b)*f, p)
    x, y, zeros, hist = 1, z, 0, Counter()
    for _ in range(L):
        t = (x+y) % p
        if t:
            hist[pow(t, h, p)] += 1
        else:
            zeros += h
        x, y = x*dx % p, y*dy % p
    assert zeros + h*sum(hist.values()) == a*b
    largest = max(zeros, max(hist.values(), default=0))
    return largest, zeros**2 + h*sum(v*v for v in hist.values())

selected = {row[1]: row for group in (top, fresh, part) for row in group}
extra = 0
for old, p, A, B, a, b, iv, cheap in selected.values():
    fac = list(factors(p - 1))
    g = next(g for g in range(2, p)
             if all(pow(g, (p-1)//q, p) != 1 for q, _ in fac))
    L, ell = A*B//gcd(A, B), a*b//gcd(a, b)
    phases = {}
    for c, d in product(range(2), range(18)):
        z = pow(5, d, p)*pow(3, -c, p) % p
        phases[pow(z, L, p)] = z
    M = max(stat(p, g, A, B, z)[0] for z in phases.values())
    cap = F(M*(p-1), A*B*p)
    rho = F(1)
    if ell > 1:
        step, v = pow(g, (p-1)//L, p), L//ell
        peak = max(sum(stat(p, g, a, b, z*pow(step, j, p) % p)[1]
                       for j in range(v)) for z in phases.values())
        rho = F(peak, v*(a*b)**2)
    term = F(iv*p, (p-1)**2)*min(cap, rho-F(1, p))
    new = min(cheap, up(term.numerator, term.denominator))
    extra += cheap - new
    if (A,B) == (a,b):
        D += new - cheap
    if p == 42787:
        assert (A, B, a, b, rho) == (7131, 2377, 2377, 2377, F(316397, 13430356633))

assert D == 759407019371064967
print("direct #326 budget deletion:", D)
assert (len(selected), extra) == (66, 707733677133521834)
gain = sum(gains.values()) + extra
C = F(272962975397210, 10**18) - F(gain, R)
assert C == F(271772074279126736580, R)

s = C/F(273, 10**6)
avg, mx = F(227803047565269, 10**18), F(230534015944024, 10**18)
mult = s/(1 - (1-s)*mx)
result = tuple(up(10**18*x.numerator, x.denominator) for x in (C, mult*avg, mult*mx))
assert result == (271772074279127, 226778648205542, 229497335790477)
print("rows, reduction:", len(selected), gain)
print("tail, overall, worst slice at 10^18:", *result)

P = (7, 19, 31, 11, 71)
J = [(c, d) for c, d in product(range(2), range(18))
     if (11-3**c-5**d) % 8 in (0, 1, 2, 4, 5)
     and ((11-5**d) % 3 or (11-5**d) % 27 in (9, 18))]
seed = {}
for c, d in J:
    seed[c, d] = Counter(
        u % 9 for u, v in product(range(315), range(5))
        if all((pow(3, c+2*u, p)+pow(5, d+18*v, p)) % p != 3 for p in P)
    )
phase = min(J, key=lambda phi: (-sum(seed[phi].values()), phi))
assert phase == (0, 5)
cnt = seed[phase]
assert (sum(cnt.values()), cnt[7]) == (1341, 131)
p = 45127
ys = [pow(5, 5+18*v, p) for v in range(109)]
hit = Counter(u % 9 for u in range(981) for y in ys if (pow(9, u, p)+y) % p == 0)
assert hit == {7: 109}
posterior = F(9*cnt[7], 1341*981)
assert posterior == F(131,146169) and posterior != F(1,981)
print("seed posterior, prior:", posterior, F(1, 981))


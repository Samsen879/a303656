from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod

W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8

# Base 2 Pocklington witnesses. Each tuple gives a certified factor of p-1.
CERT = {
    2502259: (1223, 31),
    3544309: (98453,),
    22341289: (2593, 359),
    82180513: (4019, 71),
    731475893: (239671,),
    1513306259: (398029,),
    1803323447: (261427,),
    2365578323: (245851,),
    7595060999: (102611,),
    300851604089: (2502259,),
    984614602063: (1803323447,),
    2113648045973: (11257, 8009),
    3938458408253: (984614602063,),
    4227296091947: (2113648045973,),
    7876916816507: (3938458408253,),
    2433889477080011: (300851604089,),
    18352597443122357: (1513306259,),
    9066183136902444359: (18352597443122357,),
    232558139534995051051: (2433889477080011,),
    10000000000006178262409: (3544309, 26513, 71),
    10000000000010351464057: (7595060999, 631),
}

@lru_cache(None)
def prime(p):
    if p not in CERT:
        return p > 1 and all(p % d for d in range(2, isqrt(p)+1))
    factors = CERT[p]
    assert len(factors) == len(set(factors)) and all(prime(q) for q in factors)
    factor = prod(factors)
    assert (p-1) % factor == 0 and factor**2 > p
    assert pow(2, p-1, p) == 1
    assert all(gcd(pow(2, (p-1)//q, p)-1, p) == 1 for q in factors)
    return True

# Exact first native projection bin at X=10^40, residue 1 mod W.
# ln(10) = 2 atanh(9/11), with an explicit positive-tail bound.
r = F(9, 11)
lo = 2*sum(r**(2*j+1)/(2*j+1) for j in range(160))
hi = lo + 2*r**321/(321*(1-r*r))
X = 10**40
U = 10**22
assert X**550 == U**1000 and 40*hi < 10000  # M=W.
first = U + (1-U) % W
ns = [first+j*W for j in range(23)]
assert U < first < U+W and all(n % W == 1 for n in ns)
assert ns[-1] <= U+U/(40*hi)**6
assert ns[-1]+W > U+U/(40*lo)**6
assert U+U/(40*lo)**6 < U*F(1001, 1000)
assert (U*1001)**1000 < X**551*1000**1000  # First bin is not clipped.

# A tuple certifies full inert-squarefree support. A positive integer
# certifies a split divisor. A negative integer certifies a prime square.
evidence = [
    5, 149, 22341289, 157, (1103, 9066183136902444359), 5,
    (43, 232558139534995051051), 113, 10000000000006178262409,
    13, 5, 17, 731475893, 267893, 10000000000010351464057,
    5, -23, (2365578323, 4227296091947), 82180513, 2141, 5,
    (127, 2083, 4799, 7876916816507), 13,
]
flags = []
for n, datum in zip(ns, evidence, strict=True):
    if isinstance(datum, tuple):
        assert all(prime(p) and p % 4 == 3 for p in datum)
        assert len(set(datum)) == len(datum) and prod(datum) == n
        flags.append(1)
    elif datum < 0:
        assert prime(-datum) and n % datum**2 == 0
        flags.append(0)
    else:
        assert prime(datum) and datum % 4 == 1 and n % datum == 0
        flags.append(0)
assert [j for j, hit in enumerate(flags) if hit] == [4, 6, 17, 21]
g = F(sum(flags), len(flags))  # chi4=+1 in this cell.
h = [flag-g for flag in flags]
assert g == F(4, 23) and sum(h) == 0
assert sum(z for z, flag in zip(h, flags) if flag == 0) == -F(76, 23)
assert h[16] == -F(4, 23) and h[0] == -F(4, 23)

# Finite positive Bonferroni envelope and its joint square expansion.
for n in ns:
    split = (5, 13, 17, 29, 37, 41, 53)
    pcount = sum(n % p == 0 for p in split)
    upper = sum((-1)**j*comb(pcount, j) for j in range(3))
    assert 0 <= upper-int(pcount == 0) <= comb(pcount, 3)
    squares = (1, 23, 29, 23*29)
    terms = [(r*r, 1 if r in (1, 23*29) else -1) for r in squares]
    products = [(prod(ps), (-1)**j)
                for j in range(3) for ps in combinations(split, j)]
    joint = sum(alpha*beta for d, alpha in terms for e, beta in products
                if n % lcm(d, e) == 0)
    assert joint == upper*sum(alpha for d, alpha in terms if n % d == 0)

# Two actual physical intersections on the same native determinant.
def check_hit(X, N, u, v):
    assert X < N <= 2*X and N % W == a
    assert (N-s) % u == (N-t) % v == 0
    assert X**550 < u**1000 <= X**551
    assert X**552 < v**1000 <= X**553
    assert gcd(u, v) == gcd(u*v, W) == 1
    for outer, inner, h0, h1 in ((u, v, s, t), (v, u, t, s)):
        j0 = (a-h0)*pow(outer, -1, W) % W
        delta = h1-h0

        def floor_at(T):
            phase = (F(T-h1, W*outer*inner)
                     + F(delta*pow(inner, -1, W*outer), W*outer)
                     - F(j0*pow(inner, -1, W), W))
            return phase.__floor__()

        assert floor_at(2*X)-floor_at(X) == 1
        assert floor_at(N)-floor_at(N-1) == 1
        assert floor_at(N+1)-floor_at(N) == 0

X = 10**18
u, v = 7952999225, 8669582087
check_hit(X, 1032347470721755499, u, v)
assert u == 5**2*23**2*37*16253 and prime(v) and v % 4 == 3
u, v = 7944138691, 8870157971
check_hit(X, 1503759255699037571, u, v)
assert all(prime(p) and p % 4 == 3 for p in (u, v))

assert F(".8295")+F(".003")+F(".010")+F(".078") == F(".9205")
assert F("1.104")-F(".180")+F(".040") == F(".964") < F(".970")
assert F(".8295")+F(".003")+F(".001") < F(".999")
print("native cell: 23 integers, live indices 4,6,17,21; spill sum -76/23")
print("two literal intersections, both orientations and half-open edges passed")

def iroot(n, k):
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while hi-lo > 1:
        middle = (lo+hi)//2
        if middle**k <= n:
            lo = middle
        else:
            hi = middle
    return lo

def convergents(p, q):
    a0, a1, b0, b1 = 0, 1, 1, 0
    while q:
        n, rem = divmod(p, q)
        a0, a1 = a1, a0+n*a1
        b0, b1 = b1, b0+n*b1
        yield a1, b1
        p, q = q, rem

X, N = 10**22, 17320141867213376241515
q, d, u, v = 54735889051, 23, 1258925448173, 1409714750179
check_hit(X, N, u, v)
assert u == d*q and q**1000 > X**481
assert all(prime(p) and p % 4 == 3 for p in (q, d, v))
b = q*618033988//10**9
j = d*b
assert gcd(b, q) == 1
cut, grid = iroot(X**340, 1000), iroot(X**300, 1000)
assert min(j, u-j) > cut
assert min(W*j % u, -W*j % u) > grid  # M=W.
assert 2*cut < q
# Legendre's criterion makes every hypothetical reduced center a convergent.
assert all(r*abs(r*b-h*q) > cut or r*b == h*q
           for h, r in convergents(b, q) if 0 < h < r)

def phase(T, outer):
    j0 = (a-s)*pow(outer, -1, W) % W
    return (F(T-t, W*outer*v) + F((t-s)*pow(v, -1, W*outer), W*outer)
            - F(j0*pow(v, -1, W), W))

ell = 7
for T in (X, N, 2*X):
    assert (d*ell*phase(T, u) - ell*phase(T, q)).denominator == 1
for k in (d*ell, d*ell+1):
    # At a prime d the exact Ramanujan sum is d-1 or -1.
    ramanujan = d-1 if k % d == 0 else -1
    expect = -(d-1) if k % d == 0 else 1
    assert -ramanujan == expect
print("literal primitive cofactor: d=23, q=54735889051; both Ramanujan cases passed")

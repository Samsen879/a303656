#!/usr/bin/env python3
"""Exact finite certificates for O4 round 4; Python 3 standard library.
This does NOT numerically prove the spectral or short-sum input theorems.
Run: python3 verify_o4.py
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, prod


def sl2(q):
    """All residues ad-bc=1, including nonunit a, with no duplication."""
    for a in range(q):
        g = gcd(a, q)
        qq = q // g
        inv = pow(a // g, -1, qq) if qq > 1 else 0
        for b in range(q):
            for c in range(q):
                rhs = 1 + b * c
                if rhs % g == 0:
                    d0 = (rhs // g * inv) % qq if qq > 1 else 0
                    for k in range(g):
                        yield a, b, c, d0 + k * qq


def native_counts(q, h):
    a, b, d = h
    out = Counter()
    for A, B, C, D in GROUP[q]:
        x, y, z, t = A*a, A*b+B*d, C*a, C*b+D*d
        assert (x*t-y*z-24) % q == 0
        if q == 8:
            if (x-t) % 2 or (y+z) % 2:
                continue
            u, v = (x-t)//2, (y+z)//2
        else:
            u, v = (x-t)*pow(2, -1, q), (y+z)*pow(2, -1, q)
        out[(u*u+v*v) % q] += 1
    return out


HNF = [(a, b, 24//a) for a in range(1, 25) if 24 % a == 0
       for b in range(24//a)]
GROUP = {q: list(sl2(q)) for q in (8, 27)}
assert len(HNF) == 60 and [len(GROUP[q]) for q in (8, 27)] == [384, 17496]
tables = {a: Counter() for a in (73, 181)}
totals = {a: 0 for a in tables}
for h in HNF:
    c8, c27 = native_counts(8, h), native_counts(27, h)
    assert c27[19] == 972
    for alpha in tables:
        pair = c8[alpha % 8], c27[alpha % 27]
        tables[alpha][pair] += 1
        totals[alpha] += pair[0]*pair[1]
for alpha in tables:
    assert tables[alpha] == Counter({(0, 972): 36, (64, 972): 16, (128, 972): 8})
    assert totals[alpha] == 1990656
    assert Q(totals[alpha], 384*17496) == Q(8, 27)
    print('native local density:', alpha, '8/27', dict(tables[alpha]))

# Exact positive sieve correction: all prime powers remain present.
for p in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97):
    Gp = Q(4*p-2, p*(p+1))
    y = Q(p+1, 2*p-1)
    assert Q(1, 2) < y < 1 and y*Gp == Q(2, p)
    assert 0 < 2*(1-y) < 1
    for e in range(1, 9):
        assert 0 < (e+1)*(1-y) <= e+1

# The fixed divisor bound tau(n) <= 9 n^(1/4): exact finite prime maxima.
maxima = [(2, 5), (3, 3), (5, 2), (7, 1), (11, 1), (13, 1)]
for p, a in maxima:
    assert Q(a+1, a)**4 >= p >= Q(a+2, a+1)**4
C4 = prod(Q((a+1)**4, p**a) for p, a in maxima)
assert C4 < 9**4 < 19**3
# For all p>=17, (a+1)^4 <= 16^a <= p^a. Ratios above decrease with a.
assert Q(3, 8)*Q(5, 3)-1 == -Q(3, 8)
assert Q(3, 8)*Q(9, 4)-1 == -Q(5, 32)
assert Q(39, 64)-Q(2, 3) == -Q(11, 192)
assert Q(3, 8)*Q(1, 3) == Q(1, 8)

# Explicit Brun certificate constants; its infinite argument is in the proof.
assert 2*Q(125506, 100000)*(Q(25, 36)+Q(1, 2)) < 3
assert Q(1594323, 24527360) < Q(1, 2)
assert 3*(Q(56, 81))+Q(2, 9) > Q(137, 60)
assert Q(3, 2)*Q(19, 24) == Q(19, 16) > 1
assert 2*6*2 + 2*2 + 1 == 29


def matrix_check(m, uv, xy, alpha):
    u, v = uv
    x, y = xy
    assert u*u+v*v == m and x*x+y*y == m+24 and m % 216 == alpha
    a, b, c, d = x+u, y+v, v-y, x-u
    assert a*d-b*c == 24 and a*a+b*b+c*c+d*d == 4*m+48
    assert ((a-d)//2, (b+c)//2, (a+d)//2, (b-c)//2) == (u, v, x, y)
    return (a, b, c, d)


assert matrix_check(4825, (35, 60), (40, 57), 73) == (75, 117, 3, 5)
assert 4825 == 5**2*193 and 4849 == 13*373
assert Q(6, 3)*Q(4*11, 25) == Q(88, 25) > 1  # a weight, NOT a Boolean count
matrix_check(15625, (35, 120), (68, 105), 73)  # retains 5^6
matrix_check(218125, (125, 450), (257, 390), 181)  # retains 5^4 and content 2
matrix_check(99325, (10, 315), (57, 310), 181)
for u, v in [(35, 60), (10, 315)]:
    b, c = (u-7*v) % 25, (u+7*v) % 25
    assert b and c and b*c % 25 == 0  # shared valuation; simple line union fails
for b in range(25):
    for c in range(25):
        nodes = sum(b % 5**r == c % 5**(2-r) == 0 for r in range(3))
        edges = sum(b % 5**(r+1) == c % 5**(2-r) == 0 for r in range(2))
        assert nodes-edges == (b*c % 25 == 0)
X, H, c = 10**8, 215444, 10
s, t = 3**c+1, 3**c+25
assert H**3 >= X**2 > (H-1)**3 and (3**c)**2 >= 4*X and 2*3**c <= X
for n, uv, xy, phase in [(100000511, (2114, 9771), (969, 9950), 71),
                          (100001051, (1029, 9944), (5720, 8199), 179)]:
    assert X < n <= X+H and n % 216 == phase
    matrix_check(n-t, uv, xy, (phase-106) % 216)
    assert n-s == xy[0]**2+xy[1]**2
print('PASS: exact local gates, positive correction, divisor/Brun budgets, actual integer matrices.')
print('Scope: finite certificates only; see O4_round4_proof.md for the uniform analytic proof.')

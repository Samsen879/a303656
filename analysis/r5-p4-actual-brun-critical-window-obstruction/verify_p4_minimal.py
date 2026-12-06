#!/usr/bin/env python3
"""Independent exact finite audit. Python stdlib; no imported project routines.
This checks codecs and actual controls, NOT the unproved critical remainder.
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt, prod

def reps(n):
    out = []
    for u in range(-isqrt(n), isqrt(n) + 1):
        v = isqrt(n - u*u)
        if u*u + v*v == n:
            out += [(u, v)] if v == 0 else [(u, v), (u, -v)]
    return out

# Independent matrix enumeration versus direct square coordinates.
bound = 1200
sector = Counter()
hnfs = Counter()
limit = isqrt(bound + 12)
for A in range(-limit, limit + 1):
    if not A % 2:
        continue
    for B in range(-limit//2, limit//2 + 1):
        for C in range(-limit//2, limit//2 + 1):
            if (6 + 4*B*C) % A:
                continue
            D = (6 + 4*B*C)//A
            m = A*A + D*D + 4*(B*B + C*C) - 12
            if not 0 < m <= bound:
                continue
            u, v, x, y = A-D, 2*(B+C), A+D, 2*(B-C)
            assert u*u+v*v == m and x*x+y*y == m+24
            assert (2*A)*(2*D)-(4*B)*(4*C) == 24
            g = gcd(A, 2*C)
            k = 6//g
            good = [h for h in range(0, k, 2)
                    if (2*B-(A//g)*h) % k == 0
                    and (D-(2*C//g)*h) % k == 0]
            assert g in (1, 3) and len(good) == 1
            h = good[0]
            a, b, c, d = A//g, (2*B-(A//g)*h)//k, C//g, (D-(2*C//g)*h)//k
            assert a*d-2*b*c == 1 and (B+C-h//2-b-c) % 2 == 0
            assert (m % 216 in (73, 181)) == ((m+12) % 27 == 4)
            for p in (5, 13, 17):
                assert (m*(m+24) % p == 0) == (((m+12)**2-144) % p == 0)
            sector[m] += 1
            hnfs[g, h, k] += 1
for m in range(1, bound + 1, 4):
    assert len(reps(m))*len(reps(m+24)) == 8*sector[m]
assert set(hnfs) == {(1, 0, 6), (1, 2, 6), (1, 4, 6), (3, 0, 2)}

# Literal v=137 Brun polynomial: top box has 14 primes, cutoff 13;
# the other nonempty box consists of 5, with no truncation.
P = [p for p in range(5, 138, 4)
     if all(p % d for d in range(2, isqrt(p)+1))]
assert P == [5,13,17,29,37,41,53,61,73,89,97,101,109,113,137]
def brun137(N):
    e = [Q(1)] + [Q(0)]*14
    for p in P[1:]:
        z = Q(p+1, 2*p-1) if N % p == 0 else Q(0)
        for j in range(14, 0, -1):
            e[j] += z*e[j-1]
    return sum((-1)**j*e[j] for j in range(14)) * (Q(1,3) if N % 5 == 0 else 1)

negative = Q(-30348323325121, 482393548410648875)
for phase, t, seed in [(73,7423767731891278682941572,(75,117,3,5)),
                       (181,6944607134273410231747277,(67,625,5,47))]:
    a,b,c,d = seed
    a,b = a+216*t*c, b+216*t*d
    u,v,x,y = (a-d)//2,(b+c)//2,(a+d)//2,(b-c)//2
    m = u*u+v*v
    assert a*d-b*c == 24 and x*x+y*y == m+24 and m % 216 == phase
    assert brun137(m*(m+24)) == negative < 0

# Actual countercontrol to a renormalized convolution-power minorant.
mean = prod(Q(p-2,p) for p in (5,13,17))
small = prod(Q(p-2,2*p-1) for p in (5,13,17))
dimension = prod(p*(p+1)//2 for p in (5,13,17))
assert (mean,small,dimension) == (Q(99,221),Q(1,15),208845)
assert mean*(1-dimension*Q(2,9)**9) == Q(114274457,352345383) > small
for phase,m,uv,xy in [(73,339401263825,(299735,499560),(299740,499557)),
                      (181,52910676325,(24310,228735),(24357,228730))]:
    assert sum(a*a for a in uv) == m and sum(a*a for a in xy) == m+24
    assert m % 216 == phase and m % 1105 == 0

# A genuinely critical finite window, independent of all factorization code.
X,H,Z = 100**3,100**2,100**3-3**8-25
for phase,boolean,weighted in [(73,15,3200),(181,8,1984)]:
    vals = [len(reps(m))*len(reps(m+24))
            for m in range(Z+1,Z+H+1) if m % 216 == phase]
    assert sum(bool(a) for a in vals) == boolean and sum(vals) == weighted
print('PASS: four native orbits, factors, character, literal determinant 24.')
print('PASS: actual negative Brun weights, actual power-minorant countercontrols.')
print('PASS: X=10^6, H=X^(2/3), both original Boolean phase counts (15,8).')
print('UNKNOWN: the uniform signed high-spectrum/Kloosterman critical gate.')

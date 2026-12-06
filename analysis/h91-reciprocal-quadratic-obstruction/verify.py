#!/usr/bin/env python3
"""Exact finite discriminant check and two genuine residue controls."""
from collections import Counter
from fractions import Fraction as Q
from math import isqrt

T = 25000
assert 16*Q(89,4)**2 - 7920 == 1
assert 32*Q(89,4) == 712 and T > 7920
assert 32*T - 281600 > 0
assert (1424*T)**2 - 4*(32*T-281600)*T*(T+2) < 0
cases = Counter()
for t in range(1,T):
    a,b,c = 281600-32*t, -1424*t, -t*(t+2)
    if a == 0:
        assert t == 8800 and (-c) % b
        cases["linear impossible"] += 1
    else:
        D = b*b-4*a*c
        if D < 0:
            cases["negative"] += 1
        else:
            assert isqrt(D)**2 != D
            cases["positive nonsquare"] += 1
assert cases == {"linear impossible":1,"negative":359,"positive nonsquare":24639}

p,z = 1721,217
assert all(p%d for d in range(2,isqrt(p)+1))
assert 231**2 % p == 10 and 814**2 % p == 11
assert (z**8+356*z**6+49286*z**4+356*z*z+1) % p == 0
assert (8*z**7+2136*z**5+197144*z**3+712*z) % p == 1456
square_residues = {i*i%p for i in range(p)}
assert (z*z-4)%p in square_residues
B,c = Q(-89,8802),Q(3560,4401)
assert (16*B*B+712*B+1,-160*B) == (1-11*c*c,2*c)
delta = (z*z-4*B.numerator*pow(B.denominator,-1,p)) % p
assert delta == 816 and delta not in square_residues
print("Discriminants: 24639 nonnegative nonsquares, 359 negative, one impossible linear case.")
print("Both residue controls verified at the same simple H91 root; rational delta 816 is nonsquare.")

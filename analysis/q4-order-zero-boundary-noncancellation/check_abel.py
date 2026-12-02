"""Exact polynomial check of the three hard-interval Abel steps."""
from fractions import Fraction as F


def add(poly, shift, coeffs, sign=1):
    for j,c in enumerate(coeffs,shift):
        poly[j] = poly.get(j,0)+sign*c


def one_minus_to(power):
    out = [1]
    for _ in range(power):
        new = [0]*(len(out)+1)
        for j,c in enumerate(out):
            new[j] += c
            new[j+1] -= c
        out = new
    return out


for length in (4,7,13):
    # Check on the coefficient basis, so arbitrary real endpoint weights
    # have the same polynomial identity.
    for i in range(length):
        w = [int(i==j) for j in range(length)]
        direct, decomposed = {}, {}
        add(direct,i,one_minus_to(3))
        for order in range(3):
            multiplier = one_minus_to(2-order)
            add(decomposed,order,[w[0]*x for x in multiplier])
            add(decomposed,length,[w[-1]*x for x in multiplier],-1)
            w = [b-a for a,b in zip(w,w[1:])]
        add(decomposed,3,w)
        assert all(direct.get(k,0)==decomposed.get(k,0) for k in direct.keys()|decomposed.keys())

assert F(1,2)-3*F(1,5)+3*F(1,40)==-F(1,40)
print("three exact Abel differences, six hard ends and signed power budget passed")

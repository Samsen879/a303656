"""Finite controls for the arithmetic interface, not the analytic estimate."""
from fractions import Fraction
from math import isqrt

N = 40000
r2 = [0] * (N+1)
for a in range(-isqrt(N), isqrt(N)+1):
    m = N-a*a
    for b in range(-isqrt(m), isqrt(m)+1):
        r2[a*a+b*b] += 1

def v(n,p):
    j = 0
    while n % p == 0:
        j += 1
        n //= p
    return j

n_cases = 0
for p in (3,7,11,19,23):
    # Real noninteger endpoints with unequal h, both choices of stripped axis.
    for h in (1, 2*p, p*p, 2*p*p, 2*p*p+2):
        for sign in (-1,1):
            diff = sign*h
            for L,U in ((Fraction(703,3),Fraction(24001,2)), (Fraction(9017,4),Fraction(61111,3))):
                vals = range(int(L)+1, int(U)+1)
                observed = sum(r2[n]*r2[n+diff] for n in vals if n%p**2==0 and n+diff>0)
                us = range(int(L/p**2)+1, int(U/p**2)+1)
                if v(h,p) == 1:
                    assert observed == 0
                elif v(h,p) >= 2:
                    assert observed == sum(r2[u]*r2[u+diff//p**2] for u in us if u+diff//p**2>0)
                else:
                    assert observed == sum(r2[u]*r2[p**2*u+diff] for u in us if p**2*u+diff>0)
                n_cases += 1
# A genuine untruncated weight outside the no-inert-prime support.
assert r2[9] == 4 and r2[13] == 8 and v(9,3)==2
# Adverse example: valuation-one legacy branch would charge nonzero r2 without the exact veto.
assert r2[49] > 0 and r2[49-14] == 0
print(f"{n_cases} endpoint/sign/valuation controls passed; finite only")

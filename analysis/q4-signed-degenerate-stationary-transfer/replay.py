from fractions import Fraction as F
from math import isqrt

def root(n, d):
    lo, hi = 0, 1 << ((n.bit_length()+d-1)//d)
    while hi-lo > 1:
        j = (lo+hi)//2
        if j**d <= n: lo = j
        else: hi = j
    return lo

L = 864
for phase,a,b,c,e,l,u in (
    (73,1000004233,600361424,3877445400,2327858788,578706,854381),
    (181,1000009093,600119594,-3585167112,-2151509468,578709,786843),
):
    assert a*e-b*c == 4 and c%2 == e%2 == 0
    m = ((6*a-e)//2)**2 + ((6*b+c)//2)**2
    assert m%216 == phase
    assert ((6*a+e)//2)**2 + ((6*b-c)//2)**2 == m+24
    q = a*a+b*b
    X = 24*q
    H, D = root(X**2,3), root(X**19,20)

    def count(Y):
        rad = a*a*(q*(4*Y+48-36*q)-16)
        if rad < 0:
            return 0
        v, z, step = isqrt(rad), q*c+4*b, q*L*a
        return (v-z)//step - (-v-1-z)//step

    for shift,Z in enumerate((m-H,m)):
        assert X <= 3*Z <= 3*X
        assert count(Z+H)-count(Z) == 1-shift
        def live(j):
            w = b%L+L*j
            Q = a*a+w*w
            return (a < 2*w and 4*w < 3*a and X < 32*Q
                    and 16*Q <= X and D <= Z-(9*Q+F(4,Q)-12) <= 2*D)
        for r in (2048,3072):
            inside = lambda j: live(j) and live(j+r)
            assert inside(l) and inside(u+shift-r)
            assert not inside(l-1) and not inside(u+shift-r+1)
print("Both native phases and both sharp endpoint conventions")

from fractions import Fraction as F
from math import isqrt

M = 1512
cap = F(1000*43, 8*42*M*M)
assert cap == F(5375, 96018048)
assert 85000*cap < F(24,5)

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert s % 343 == t % 343 == 292
assert s % 43 == t % 43 == 14 and (t-s) % 196 == 0
J, a, b = (t-s)//196, 6511, 1512
assert a % 17 == 0 and J % 17 == 8
for r, v, r43, reads in (
    (71, 3642786, 7, (2,11)),
    (179,6103944, 1, (6,15)),
):
    assert (J-b*v) % a == 0
    u = (J-b*v)//a
    m, w = (u+a)**2+(v+b)**2, (u-a)**2+(v-b)**2
    n = s+49*m
    assert n == t+49*w
    assert (n%216,n%343,n%43) == (r,341,r43)
    assert ((u+a-4*(v+b))%17,(u-a-4*(v-b))%17) == reads

def orbits_after_5_veto(n):
    return [(x,y) for x in range(1,isqrt(n)+1)
            for y in range(isqrt(n)+1)
            if x*x+y*y == n and (x-2*y)%5]

# z = sqrt(85). The marked primes are 13 on the left and 17 on the right.
P, Q = orbits_after_5_veto(65), orbits_after_5_veto(85)
assert len(P) == len(Q) == 2
A0 = AS = AT = AST = len(P)*len(Q)
assert A0-F(AS+AT,2)+F(AST,4) == 1
print("native norm and direction reads, box ceiling, and signed identity passed")
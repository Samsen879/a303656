from fractions import Fraction

D, Z, E, k = 8, 6, 98881, 60060
kap, u = 61*1621, 1
assert E == kap*u*u
t = 500*Z**4 + 180*Z**2
assert t+4 == 628**2 + 510**2
assert t+9 == 792**2 + 165**2
assert k*k == E*(t+4) - ((1-5*E)//2)**2

L = 50*Z*Z+9
C = 125*E**2+194*E+5
a,b = 2*kap*u*L, 2*k
assert a*a-5*kap*b*b == kap*C

# (3+sqrt(8))^4 = 577+204*sqrt(8).
q0,q1 = 17**2 + 8*6**2, 2*17*6
assert (q0,q1) == (577,204)
assert Fraction(25,2*D)*(2*q0-2)+9 == L

assert 2396217167350200 % 16 == 8
assert {5*r*r % 3 for r in range(3)} == {0,2}
print(L,a,b,kap*C)

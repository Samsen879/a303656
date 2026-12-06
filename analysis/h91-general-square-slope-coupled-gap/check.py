from fractions import Fraction as Q
from math import gcd, isqrt

h = 181

def chart(m, n):
    q, ell = m*m - 11*n*n, 220*n - 150*m
    v = (20*q + 2*n*ell, q, 150*q + 2*m*ell)
    g = gcd(*v)
    assert (2200*h) % g == 0
    a, b, w = (abs(x//g) for x in v)
    assert w*w == 11*a*a + 100*h*b*b
    return a, b, w

def data(a, b, w, Z, r):
    j = h*b*r - a*Z
    f, d = Q(2,h*b*b), Q(100*h*b*b,w)
    N = h*b*b*(Q(550*j*j,w**3) + Q(9,w))
    S = Q(2*h*r*(100*b*Z+11*a*r)+18*a,w) + Q(1100*a*j*j,w**3)
    E = 2*f*f*N*d*j*(a*Z+j) - f*f*a*a*N*N - 16
    D = 2*h*r*r
    F = D*(200*Z*Z+36+11*D)-16
    assert F == S*S+E and (w**3*S).denominator == 1
    return j, S, E, F

d = 10**4  # eta = 1/d
r = 41**320
for shift in (181, -699):
    Z, rem = divmod(h*r-shift,20)
    assert rem == 0 and Z%44 == 0 and 2*h*r*r%40 == 2
    j,S,E,F = data(20,1,150,Z,r)
    assert j == shift and d**3*abs(j) <= Z and (d*abs(j))**3 <= Z
    assert 0 < abs(E) < S/150**3 and isqrt(F)**2 != F
    print("off center", j, (E>0)-(E<0))

j,S,E,F = data(20,1,150,h*44*10**6,20*44*10**6)
assert j == 0 and (150*S).denominator == 1 and 0 < -E < S/150
print("center square", isqrt(F)**2 == F)

a,b,w = chart(10**9,1)
Z = 1000000000006546940732797592469420
r,rem = divmod(a*Z+9,h*b)
assert rem == 0 and 2*h*r*r%40 == 2 and Z%44 == 0
j,S,E,F = data(a,b,w,Z,r)
assert (d*b)**3 <= Z*Z and (d*abs(j))**3 <= Z
assert d**3*b*b*abs(j) > Z and E > 2*S/w**3
print("old box fails", b, j)

for m in range(-30,31):
    for n in range(1,31):
        if gcd(m,n) == 1:
            chart(m,n)
print("conic gcd controls passed")

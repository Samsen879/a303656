from math import isqrt

q, d = 79, 790
a, b, c = -3768, 224, 1643
assert b*b-a*c == 10*d*d
assert pow(-10 % 79, 39, 79) == 78

T = a+c
L = 596*d*d-120*T*q*q
K = 10*d*d-4*T*q*q-16*q**4
N = (abs(L)+abs(K))//(90*d)
bound = (abs(K)+N*N+d*N)*(abs(L)+190*d*N)
assert isqrt(bound) == 3680100725

for p, ar, x, y, j in ((3,1,0,1,1),(31,28,3,22,23),(79,8,19,68,25)):
    assert (x*x+y*y-ar)%p == 0
    assert (a*x*x+2*b*x*y+c*y*y+4)%p == 0
    assert 4*(x*(b*x+c*y)-y*(a*x+b*y))%p == j
print("aligned discriminant, integer height bound, three local roots: PASS")


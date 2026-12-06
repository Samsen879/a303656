from math import gcd, isqrt

L, K, v = 83, 8300, 8300
A, B = 9**L, 25**L
D, E, F = 12*B-3*A, A+10*B, B-2*A
h, W = D-5, (93906, 1)
a, b = 3*v*(isqrt(2*(144*K*K)**2)//5), 3*v+1
C = [(40*F*a*a-20*a*b-b*b, 2*a*(h+10)*b),
     (40*F*a*a-b*b, 2*a*(h+10)*b)]

def norm(z):
    return z[0]**2 + z[1]**2

def rot(Q, G):
    x, z = Q
    u, w = G
    m, r = divmod(x*u+z*w, norm(G))
    k, s = divmod(z*u-x*w, norm(G))
    assert r == s == 0
    R = m*u+k*w, k*u-m*w
    assert norm(R) == norm(Q)
    return R

roots = [(0, 10), (4925079755, norm(W))]
for (x, z), sign in zip(C, (1, -1)):
    m = norm((x, z))
    assert gcd(m, 10*norm(W)*D*E*a*b) == 1
    I = -x*pow(z, -1, m) % m
    r = (2*h+10+sign*10*I+b*I*pow(a, -1, m))*pow(10, -1, m)
    roots.append((r % m, m))
y, T = 0, 1
for r, m in roots:
    y += T*((r-y)*pow(T, -1, m) % m)
    T *= m
Y = 2**(K//4)
y += T*((13*Y//16-y+T-1)//T)
assert 13*Y//16 <= y < 7*Y//8
t, rem = divmod(5*y*y-h*y+5+3*h-E, 10)
assert rem == 0
P = h-3*t, t
S = norm(P)
n = S + 3**167 + 5**168
U = rot(P, W)
assert 2**K <= S < 2**(K+1) and (25*B)**16 <= n < A**32
qs = []
for Q, G, gap, (c,d) in zip(
    ((P[0]+1,P[1]+3),(P[0]+3-y,P[1]-1-3*y)),
    C, (D,E), ((168,166),(166,167))
):
    assert norm(Q)+3**c+5**d == n
    scores = []
    for Z in ((1,0), G, (-G[1],G[0])):
        R = rot(Q, Z)
        x,z = R[0]-U[0], R[1]-U[1]
        assert x % 2 == z % 2 == gcd(x,z) == 1
        q = (x*x+z*z)//2
        assert 2*q*S == (gap-q)**2+(x*U[1]-z*U[0])**2
        scores.append(64*K*K*(K+1)*q-K*S)
        if 0 < scores[-1] < S:
            qs.append(q)
    r,s,j = scores
    assert 0 < s < r < S < j and 100*(r-s) > 33*S
assert len(set(qs)) == 4 and n % 120 == 78 and T.bit_length() == 1968

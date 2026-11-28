from math import gcd

L, K, y = 3, 300, 30742894854893509959140
A, B = 9**L, 25**L
D, E = 12*B - 3*A, A + 10*B
h = D - 5
t, rem = divmod(5*y*y - h*y + 5 + 3*h - E, 10)
assert rem == y % 10 == 0

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c

def conj(z): return z[0], -z[1]
def norm(z): return z[0]**2 + z[1]**2

P = h-3*t, t
S = norm(P)
n = S + 3**7 + 5**8
assert 2**K <= S < 2**(K+1) and (25*B)**16 <= n <= A**32
pi = 21, 4
assert B-2*A == 31*norm(pi) and (y+1+109) % 457 == 0

p = 457
g = 25 * pow(9, -1, p*p) % (p*p)
assert norm(pi) == p
assert pow(g,3,p*p) == 2+69*p
assert pow(g,228,p*p) == 1+151*p

critical = []
for (dx, dz), C, gap, label in (
    ((1, 3), (6795, -2), D, (8, 6)),
    ((3-y, -1-3*y), (16974, -5), E, (6, 7)),
):
    Q = P[0]+dx, P[1]+dz
    assert norm(Q) + 3**label[0] + 5**label[1] == n
    checks = []
    for G in ((1, 0), pi, C, mul(C, pi)):
        a, b = mul(Q, conj(G))
        d = norm(G)
        assert a % d == b % d == 0
        rx, rz = mul((a//d, b//d), conj(G))
        x, z = rx-P[0], rz-P[1]
        assert x % 2 == z % 2 == gcd(x, z) == 1
        q = norm((x, z))//2
        v = x*P[1] - z*P[0]
        assert v % 2 == 0 and 2*q*S == (gap-q)**2 + v*v
        checks.append(64*K*K*q < S < 64*K*(K+1)*q)
        if checks[-1]:
            critical.append(q)
    assert checks == [False, False, True, False]
assert len(set(critical)) == 2

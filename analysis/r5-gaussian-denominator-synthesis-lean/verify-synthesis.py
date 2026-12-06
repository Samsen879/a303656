from fractions import Fraction as Q
from math import gcd


def root(p, r, exponent):
    modulus = p
    for _ in range(1, exponent):
        error = (r*r+1)//modulus
        digit = -error * pow(2*r, -1, p) % p
        r += modulus*digit
        modulus *= p
    assert (r*r+1) % modulus == 0
    return r


def crt(a, m, b, n):
    residue = (a+m*((b-a)*pow(m, -1, n) % n)) % (m*n)
    return residue or m*n


def outputs(u, v, a, s, d, t):
    def mul(x, y):
        return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]

    def add(x, y):
        return x[0]+y[0], x[1]+y[1]

    def scale(k, x):
        return k*x[0], k*x[1]

    n = u*u+v*v
    w = scale(Q(1, 2*n), mul((u, v), (s-n*a, t-n*d)))
    az, diz = (a*u, a*v), (-d*v, d*u)
    return scale(2, mul(w, add(add(w, az), diz))), scale(2, mul(add(w, az), add(w, diz)))


for h, k in [(1, 1), (1, 4), (3, 2), (6, 5), (11, 13)]:
    u, v, n = 3, -2, 13
    D, E = 5**h, 17**k
    rD, rE = root(5, 2, 2*h), root(17, 4, 2*k)
    K = crt(n*rE, E**2, 2*v*E**2, 2*n)
    L = crt(2*n*rD, D**2, 2*u*D**2+n, 2*n)
    a, s, d, t = Q(2*E, D), Q(K*D, E), Q(D, E), Q(L*E, D)
    assert (a.denominator, s.denominator, d.denominator, t.denominator) == (D, E, E, D)
    assert ((n*a).denominator, (n*d).denominator) == (D, E)
    assert (a*s, d*t, 2*a*d) == (2*K, L, 4)
    assert gcd(n, 2*K) == gcd(n, L) == 1 and L % 2 == 1
    P, R = outputs(u, v, a, s, d, t)
    assert all(x.denominator == 1 for x in P+R)
    if (h, k) == (1, 1):
        assert (K, L, P, R) == (6852, 7, (63338, -142486), (63386, -142466))
        assert outputs(u, -v, a, s, d, t)[0][0] == Q(9561098, 169)
assert all((r*r+1) % 3 != 0 for r in range(3))
print("PASS: independent exact CRT, orientations and five exponent pairs")

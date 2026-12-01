from fractions import Fraction as F
from math import gcd, isqrt

W, a, X = 695533608, 644012603, 10**22
s, t = 3**10+5**8, 3**12+5**8
d, r = 23, 43
fixtures = [
    (10302403162558613718923, 1258944016303, 1421612381911, 1272946427, 33829138771, -1, 1),
    (10011763802925849305267, 1258934533771, 1430156980207, 1272936839, 33828883956, 22, 0),
    (11090992395993738055523, 1258925427059, 1400149662959, 1272927631, 33828639231, 0, 0),
]

def psi(x):
    return x-x.__floor__()-F(1, 2)

def convergents(p, q):
    n0, n1, d0, d1 = 0, 1, 1, 0
    while q:
        i, rem = divmod(p, q)
        n0, n1, d0, d1 = n1, n0+i*n1, d1, d0+i*d1
        yield n1, d1
        p, q = q, rem

for N, u, v, Q, b, expected, hit in fixtures:
    q, L = r*Q, d*r
    assert u == L*Q and q**1000 > X**481
    assert X < N <= 2*X and N % W == a
    assert X**550 < u**1000 <= X**551 and X**552 < v**1000 <= X**553
    assert all(p % 4 == 3 and all(p % i for i in range(2,isqrt(p)+1))
               for p in (d,r,Q,v))
    assert gcd(u*v,W) == gcd(u,v) == 1
    assert (N-s) % Q == (N-t) % v == 0
    j = d*b
    assert gcd(b,q) == 1 and min(j,u-j)**1000 > X**340
    assert min(W*j%u,-W*j%u)**1000 > X**300  # Here M=W.
    assert q**1000 > 2**1000*X**444
    for h, R in convergents(b,q):  # Every possible center by Legendre.
        if 0<h<R and R*b != h*q:
            assert (R*abs(R*b-h*q))**1000 > X**444

    P = W*Q*v
    R = N % P
    z = (N-t)//v
    B = (t-R)//v
    c = -B*pow(W*Q,-1,L)%L
    def phase(T):
        x = F(T-t,W*u*v) + F(B*pow(L,-1,W*Q),W*Q)
        assert (x-F(T-R,L*P)-F(c,L)).denominator == 1
        return x

    def projected(T):
        x = phase(T)
        return sum(psi(x+F(y,r))-psi(d*(x+F(y,r)))/d
                   for y in range(1,r))

    expected_formula = (d-1 if z%d == 0 else -1) if z%r else 0
    assert expected_formula == expected
    assert projected(X)-projected(2*X) == F(expected,d)
    assert projected(N-1)-projected(N) == F(expected,d)
    assert projected(N)-projected(N+1) == 0

    def native_floor(T, outer, inner, h0, h1):
        j0 = (a-h0)*pow(outer,-1,W)%W
        return (F(T-h1,W*outer*inner)
                +F((h1-h0)*pow(inner,-1,W*outer),W*outer)
                -F(j0*pow(inner,-1,W),W)).__floor__()
    for outer, inner, h0, h1 in ((u,v,s,t),(v,u,t,s)):
        ff = lambda T: native_floor(T,outer,inner,h0,h1)
        assert ff(2*X)-ff(X) == ff(N)-ff(N-1) == hit
        assert ff(N+1)-ff(N) == 0
    print(N, z, expected, hit)

assert F("1.104")-F(".12") == F(".984")
assert F(".553")+F(".553")-F(".361")/2+F(".001") == F(".9265")
assert F("1.160")-F(".361")/2 == F(".9795")

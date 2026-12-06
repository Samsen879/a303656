from fractions import Fraction
from math import gcd, isqrt


def pairs(n, lo, hi):
    for l in range(lo, hi+1):
        h, rem = divmod(n, l)
        if rem == 0:
            yield l, h
            if h != l:
                yield h, l


def raw(x, j, k, t):
    return (13*x)**2+t*t, j*j+k*k, 2*(k*t-13*x*j), x*j


def solve(x, j, k, t):
    assert j*t % 13 == 0
    A, S = x*k, j*t//13
    B = A+S
    V = isqrt(2*B*B+25)
    P, Q, I, T = raw(x, j, k, t)
    M = P*Q
    db, dv = (26*B)**2-4*M, (26*V)**2-4*M
    assert db == -4*(13*x*j-t*k)**2
    full = {(X, Y) for X, Y in pairs(M, 1, isqrt(M)) if 26*B<X+Y<=26*V}
    if dv < 0:
        assert not full
        return B, V, dv, full, set()

    root = isqrt(dv)
    lo = max(1, (26*V-root+1)//2)
    hi = isqrt(M) if db < 0 else min(isqrt(M), (26*B-isqrt(db)-1)//2)
    menu = set(pairs(M, lo, hi))
    assert menu == full

    def gates(X, Y):
        u, rem = divmod(X+Y, 26)
        c = Y-X
        phase = (5*c+12*I)%338 == (-12*c+5*I)%338 == 0
        assert phase == ((c-268*I)%338 == 0)
        return rem == 0 and T%13 == 0 and phase and (u%64, u%3) == (27, 2)

    from_pairs = set()
    for X, Y in menu:
        g = gcd(P, X)
        D, E = isqrt(P//g), isqrt(X//g)
        if (D*D, E*E) == (P//g, X//g) and gates(X, Y):
            assert gcd(D, E) == 1 and Q % (E*E) == 0
            assert Y == D*D*(Q//(E*E))
            from_pairs.add((D, E, (X+Y)//26))

    # Independent exhaustive scan of integer denominator divisors on these
    # small inputs. This never uses the interval or denominator-recovery gcd.
    ds = [d for d in range(1, isqrt(P)+1) if P % (d*d) == 0]
    es = [e for e in range(1, isqrt(Q)+1) if Q % (e*e) == 0]
    from_denominators = set()
    for D in ds:
        for E in es:
            if gcd(D, E) != 1:
                continue
            X, Y = E*E*(P//(D*D)), D*D*(Q//(E*E))
            if 26*B < X+Y <= 26*V and gates(X, Y):
                from_denominators.add((D, E, (X+Y)//26))
    assert from_pairs == from_denominators
    return B, V, dv, menu, from_pairs


def gaussian(a, s, d, t):
    B, C = a*s+d*t, d*t-a*s
    U = (169*(a*a+d*d)+s*s+t*t)/26
    p = (3*s+2*t-13*(3*a+2*d))/26
    q = (-2*s+3*t-13*(-2*a+3*d))/26
    A, B1, C1, D = 3*a, -2*a, 2*d, 3*d
    minus = (2*(p*(p+A+C1)-q*(q+B1+D)), 2*(p*(q+B1+D)+q*(p+A+C1)))
    plus = (2*((p+A)*(p+C1)-(q+B1)*(q+D)), 2*((p+A)*(q+D)+(q+B1)*(p+C1)))
    assert sum(v*v for v in minus) == U*U-B*B
    assert sum(v*v for v in plus) == U*U-C*C
    assert all(x.denominator == 1 for x in (*minus, *plus))
    return minus, plus


B, V, dv, menu, good = solve(4, 897, 846, 99)
assert (B, V, dv, len(menu), good) == (10215, 14446, 65025698716, 26, {(1,5,14363)})
assert (312625, 60813) in menu and (60813, 312625) in menu
assert (5*(312625-60813)+12*74220) % 338 == 20
assert gaussian(Fraction(20),Fraction(846,5),Fraction(69,5),Fraction(495)) == (
    (-1090,10038),(5534,12798))
assert solve(24, 13, 18, 31017) == (31449, 44475, -560217697776, set(), set())
B, V, dv, menu, good = solve(18, 533, 540, 243)
assert (B, 9963-9720) == (3**9, 3**5)
assert (len(menu), good) == (2, set())
assert (5*(575689-113805)+12*12996)%338 == (-12*(575689-113805)+5*12996)%338 == 0
assert 26519 % 64 == 23
assert 26-2 == isqrt(26**2-4*25)
print("PASS: 26 ordered pairs, unique rational control; swapped sign and strict edge rejected")
print("PASS: no height at the negative allocation; power-stock chart rejected at small orientation/head gates")

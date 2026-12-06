#!/usr/bin/env python3
"""Exact D=13 S-side inverse for one specified J, including nonunitary J.

This module restores d,t from an ORIGINAL T. It does not rescale L or sigma,
and it does not claim that either original A-side square has been proved.
All height lifts are retained. The iterator intentionally has no search cap.
Python 3.10+, standard library; no repository or network dependency.
"""
from math import gcd, isqrt

if not __debug__:
    raise SystemExit('Run without -O.')


def ceildiv(a, b):
    assert b > 0
    return -((-a)//b)


def crt(a, m, b, n):
    assert m > 0 and n > 0 and gcd(m, n) == 1
    if n == 1:
        return a % m
    return (a+m*((b-a)*pow(m, -1, n) % n)) % (m*n)


def inverse_s_axis(T, S, H, J, T2lo, T2hi):
    """Yield ALL exact (d,t) for this original trace, height, and gcd(d,H)=J.

    Required input domain: T>0, S,H>0, H|S, gcd(H,S/H)=gcd(H,78)=1,
    J|H, and 0<T2lo<=T*T<=T2hi. The proof is in research sections 3 and 8.
    It is mathematically complete even if H1=1 or the interval has many lifts.
    """
    assert min(T, S, H, J, T2lo) > 0
    assert S % H == H % J == 0 and gcd(H, S//H) == gcd(H, 78) == 1
    assert T2lo <= T*T <= T2hi
    W = T2hi-T2lo
    Vlo = isqrt(T2lo+52*S)
    Vlo += Vlo*Vlo < T2lo+52*S
    Vhi = isqrt(T2hi+52*S)

    c2 = gcd(T*T, H)
    c = isqrt(c2)
    if c*c != c2 or J % c:
        return
    assert T % c == S % c2 == H % c2 == 0
    T1, S1, H1, J1 = T//c, S//c2, H//c2, J//c
    if H1 % J1:
        return
    K1 = H1//J1
    if gcd(J1, K1) != 1:
        return
    assert gcd(T1, H1) == 1
    mod = H1*H1
    correction = 0 if mod == 1 else (26*S1*pow(T1, -1, mod)) % mod
    r = crt((T1+correction) % (J1*J1), J1*J1,
            (-T1-correction) % (K1*K1), K1*K1)

    # Equivalent to H1^2 * 3^q > W/c^2; no floating-point logarithm.
    q, three = 0, 1
    while H*H*three <= W*c2:
        q += 1
        three *= 3
    low, high = ceildiv(Vlo, c), Vhi//c
    n0, n1 = ceildiv(low-r, mod), (high-r)//mod
    for n in range(n0, n1+1):
        V1 = r+n*mod
        E1 = V1*V1-T1*T1-52*S1
        assert E1 % mod == 0
        if E1 % three:
            continue
        assert abs(E1)*c2 <= W < mod*three*c2
        assert E1 == 0
        V = c*V1
        if (V-T) % 26 or (V+T) % 2:
            continue
        d, t = (V-T)//26, (V+T)//2
        assert d > 0 and t > 0 and d*t == S and gcd(d, H) == J
        yield dict(d=d, t=t, V=V, c=c, H1=H1, least_root=r,
                   lift=n, ternary_precision=q)


def fixture():
    # An algebraic D=13 fixture, NOT the frozen power-parameter mother problem.
    S, H, J, d, t = 16875, 625, 5, 5, 3375
    T, V = t-13*d, t+13*d
    rows = list(inverse_s_axis(T, S, H, J, T*T, T*T))
    assert len(rows) == 1 and (rows[0]['d'], rows[0]['t']) == (d, t)
    assert rows[0]['least_root'] == 63 and rows[0]['lift'] == 1
    assert rows[0]['V']//rows[0]['c'] == 688
    assert gcd(rows[0]['c'], rows[0]['H1']) == 5
    # Fully stripped H1=1, with the same original T and 13 coefficient.
    d2, t2, H2 = 25, 675, 625
    T2 = t2-13*d2
    rows2 = list(inverse_s_axis(T2, S, H2, 25, T2*T2, T2*T2))
    assert len(rows2) == 1 and (rows2[0]['d'], rows2[0]['t']) == (d2, t2)
    assert rows2[0]['H1'] == 1 and rows2[0]['least_root'] == 0
    return {'nonleast_lift': rows[0], 'modulus_one': rows2[0]}


if __name__ == '__main__':
    print(fixture())

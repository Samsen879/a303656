from math import gcd, isqrt
from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[s] for s in ("R", "M", "pell"))
W = lambda z: 100*z**4 + 36*z*z + 5

def order(g, p, limit):
    x, y = 1, 0
    a, b = g
    for j in range(1, limit+1):
        x, y = (x*a+250*y*b) % p, (x*b+y*a) % p
        if (x, y) == (1, 0):
            return j
    raise AssertionError("no return")

assert M % 13 == 0 and M % 169 != 0 and R % 13 == 2
for p, n, t, k, sig, digit, unit in [
    (6163, 1027, 79, 8, (463, 5880), None, 5130),
    (66587, 33293, 2561, 294, (51275, 22738), 8, 41943),
    (699323, 349661, 26897, 9146, (472994, 374808), 7, 146756),
]:
    assert all(p % d for d in range(2, isqrt(p)+1))
    assert order(pell(4, p), p, n) == n
    assert n // gcd(n, M) == t
    step = pell(2*M, p)
    assert order(step, p, t) == t
    assert pow(5, (p-1)//2, p) == p-1

    u, z = pell(2*R, p)
    a, b = step
    hits = []
    for i in range(t):
        if W(z) % p == 0:
            hits.append(i)
        u, z = (u*a+250*z*b) % p, (u*b+z*a) % p
    assert hits == [k]
    assert pell(4*(R+M*k)*(n//13), p) == pell(4*R*(n//13), p) == sig
    assert W(pell(2*(R+M*k), p*p)[1]) % (p*p) == p*unit

    if digit is not None:
        q = n//169
        target = pell(4*M*k*q, p)
        assert [j for j in range(13) if pell(4*M*j*q, p) == target] == [digit]

p, k = 66587, 71142313
assert W(pell(2*(R+M*k), p**3)[1]) % p**3 == p*p*41870

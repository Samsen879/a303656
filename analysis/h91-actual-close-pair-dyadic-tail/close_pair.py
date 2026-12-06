from math import gcd
from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[k] for k in ("R", "M", "pell"))
W = lambda z: 100*z**4 + 36*z*z + 5

def cycle(start, step, p):
    g, h = step
    u, z = start
    out = []
    while True:
        out.append((u, z))
        u, z = (u*g+250*z*h) % p, (u*h+z*g) % p
        if (u, z) == start:
            return out

def check(k, p, e, unit):
    q = p**(e+1)
    z = pell(2*(R+M*k), q)[1]
    assert W(z) % q == p**e*unit

assert M % 13 == 0 and (2*R) % 13 == 4
p = 6163
n = len(cycle((1, 0), pell(4, p), p))
orbit = cycle(pell(2*R, p), pell(2*M, p), p)
assert (n, gcd(n, M), len(orbit)) == (1027, 13, 79)
assert pow(5, (p-1)//2, p) == p-1
assert [k for k, (_, z) in enumerate(orbit) if W(z) % p == 0] == [8]
check(8, p, 1, 5130)
check(453547, p, 2, 1782)

for p, k, l, traces, q, units in [
    (839, 36, 55, (116, 116), 30, (397, 542)),
    (25799, 3794, 11195, (23600, 1843), 21080, (25515, 603)),
]:
    trace = lambda i: (4*pell(2*(R+M*i), p)[0]**2-2) % p
    assert (trace(k), trace(l)) == traces
    assert 2*pell(4*M*(l-k), p)[0] % p == q
    if traces[0] == traces[1]:
        assert (q*q-28164*q+2428856324) % p == 0
    else:
        assert (q*q-49284*q+28164) % p == 0
    check(k, p, 1, units[0])
    check(l, p, 1, units[1])

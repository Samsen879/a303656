from math import isqrt
from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[key] for key in ("R", "M", "pell"))
W = lambda z: 100*z**4 + 36*z*z + 5

for p, want in ((823, (103, [(42, 624), (77, 137)])),
                (5483, (2741, [(2, 2907), (2610, 3291)])),
                (65519, (41, []))):
    assert all(p % d for d in range(2, isqrt(p)+1))
    start = (u, z) = pell(2*R, p)
    g, h = pell(2*M, p)
    packet = []
    for s in range(p+1):
        if W(z) % p == 0:
            w = W(pell(2*(R+M*s), p*p)[1]) % (p*p)
            packet.append((s, w//p))
        u, z = (u*g+250*z*h) % p, (u*h+z*g) % p
        if (u, z) == start:
            break
    assert (s+1, packet) == want
    print(p, s+1, packet)

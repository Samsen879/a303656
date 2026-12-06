from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))

def W(z):
    return 100*z**4 + 36*z*z + 5

groups = defaultdict(list)
count = 0
for p in range(3, 12001, 4):
    if any(p % d == 0 for d in range(2, isqrt(p)+1)):
        continue
    count += 1
    base = (u, z) = pell(2*R, p)
    g, h = pell(2*M, p)
    roots = []
    for k in range(p+1):
        if W(z) % p == 0:
            roots.append(k)
        u, z = (u*g+250*z*h) % p, (u*h+z*g) % p
        if (u, z) == base:
            break
    else:
        raise AssertionError(p)
    T = k+1
    if not roots:
        continue

    g, h = pell(2*M*T, p*p)
    assert (g % p, h % p) == (1, 0)
    for k in roots:
        u, z = pell(2*(R+M*k), p*p)
        dz = ((g-1)*z + u*h)//p
        assert (400*z**3+72*z)*dz % p
    groups[T].append((p, roots))

assert count == 730 and len(groups) == 25
assert sum(map(len, groups.values())) == 27
assert sorted(T for T, G in groups.items() if len(G) > 1) == [1973, 2993]
moduli = [T*prod(p for p, _ in G) for T, G in groups.items()]
assert all(gcd(a, b) == 1 for a, b in combinations(moduli, 2))

density = Fraction(1)
for T, G in groups.items():
    flat = [r for _, S in G for r in S]
    assert len(flat) == len(set(flat)) and 0 not in flat
    density *= 1-sum(Fraction(len(S)*p, T*(p+1)) for p, S in G)

print(count, len(groups), sum(map(len, groups.values())))
print(density)
print(float(density))

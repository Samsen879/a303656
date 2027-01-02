"""SIEVE §2 (P-WD3-21): (i) the Frobenius translation  m | e_l  <=>  l = 1 mod m, 3^{(l-1)/m} = 5^{(l-1)/m} = 1
(m odd, l = 3 mod 4), with e_l = (l-1)/(2 lcm(h_l,g_l)); (ii) the Chebotarev density (26)
|C|/|G| = 1/(2 m^2 phi(m) s) of A(m,s;x), which encodes the claimed full Kummer degree
[L:Q] = 2 phi(n) n m, n = ms (including 3|m or 5|m).  Empirical counts for l <= 5e6 vs prediction."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from nt import phi

X0 = 5_000_000
spf = np.zeros(X0 + 1, dtype=np.int64)
for i in range(2, X0 + 1):
    if spf[i] == 0:
        spf[i::i][spf[i::i] == 0] = i
primes = [int(p) for p in np.nonzero(spf == np.arange(X0 + 1))[0] if p >= 2]
NPI = len(primes)


def fac(n):
    f = []
    while n > 1:
        p = int(spf[n]); f.append(p)
        while n % p == 0:
            n //= p
    return f


def order(a, l, fl):
    o = l - 1
    for q in fl:
        while o % q == 0 and pow(a, o // q, l) == 1:
            o //= q
    return o


data = []
for l in primes:
    if l <= 5 or l % 4 != 3:
        continue
    fl = fac(l - 1)
    h, g = order(9, l, fl), order(25, l, fl)
    D = h * g // math.gcd(h, g)
    e = (l - 1) // (2 * D)
    assert (l - 1) % (2 * D) == 0 and e % 2 == 1
    data.append((l, e))
print(f"primes <= {X0}: {NPI}; inert (>5): {len(data)}")

ok = True
# (i) translation
for m in (3, 5, 7, 9, 15, 21, 25, 27, 45):
    bad = 0
    for l, e in data:
        lhs = e % m == 0
        rhs = (l - 1) % m == 0 and pow(3, (l - 1) // m, l) == 1 and pow(5, (l - 1) // m, l) == 1
        bad += lhs != rhs
    ok &= bad == 0
    print(f"  translation m={m}: mismatches {bad}")


def A(m, s):
    qs = [q for q in range(2, s + 1) if s % q == 0 and all(q % r for r in range(2, int(q ** .5) + 1))]
    c = 0
    for l, e in data:
        if e % m:
            continue
        if all((l - 1) % q == 0 and pow(9, (l - 1) // q, l) != 1 for q in qs):
            c += 1
    return c


print("\n   (m,s)    observed   predicted   z-score")
zmax = 0
for (m, s) in [(1, 1), (3, 1), (5, 1), (7, 1), (9, 1), (15, 1), (25, 1), (1, 7), (1, 11), (1, 77),
               (3, 7), (5, 7), (7, 11), (9, 7), (1, 91), (3, 77), (21, 1), (5, 11)]:
    dens = 1 / (2 * m * m * phi(m) * s)
    pred = NPI * dens
    obs = A(m, s)
    z = (obs - pred) / math.sqrt(pred * (1 - dens))
    zmax = max(zmax, abs(z))
    print(f"  ({m:2d},{s:3d})  {obs:9d}  {pred:10.1f}   {z:+6.2f}")
# a wrong Kummer degree by a factor q would shift a prediction by a factor >= 3: check not consistent
ok &= zmax < 5
print("\nmax |z| =", round(zmax, 2), "(a missing factor of 3 or 5 in the degree would give |z| >> 10)")
print("ALL", "PASS" if ok else "FAIL")

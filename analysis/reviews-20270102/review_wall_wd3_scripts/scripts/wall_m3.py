"""MODEL §2 (M3): for odd M, in C the map (U,V) -> U-V (U != V in mu_M) is injective;
in F_p (p = 1 mod M) it can fail only for primes dividing a nonzero norm
N = prod_{zeta primitive} (zeta^i - zeta^j - zeta^k + zeta^l), |N| <= 4^phi(M).

Checks: (1) all norms nonzero and <= 4^phi(M) for small M (exhaustive tuples);
(2) for primes p = 1 mod M up to a bound, find every collision U-V = U'-V' != 0 and verify
p divides the corresponding norm; (3) report the fraction of primes satisfying (M3)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import mpmath as mp
from nt import primes_upto, element_of_order, phi
from math import gcd

mp.mp.dps = 60


def norm(M, i, j, k, l):
    prod = mp.mpc(1)
    for a in range(1, M):
        if gcd(a, M) != 1:
            continue
        z = mp.e ** (2j * mp.pi * a / M) if False else mp.exp(2 * mp.pi * 1j * a / M)
        prod *= z ** i - z ** j - z ** k + z ** l
    re = int(mp.nint(prod.real))
    assert abs(prod.imag) < mp.mpf(10) ** -20 and abs(prod.real - re) < mp.mpf(10) ** -20, prod
    return re


allok = True
# (1) exhaustive norms for small M
for M in (3, 5, 7, 9, 11, 15):
    bad = 0
    maxratio = 0
    cache = {}
    for i in range(M):
        for j in range(M):
            if i == j:
                continue
            for k in range(M):
                for l in range(M):
                    if (i, j) == (k, l):
                        continue
                    N = norm(M, i, j, k, l)
                    cache[(i, j, k, l)] = N
                    if N == 0 or abs(N) > 4 ** phi(M):
                        bad += 1
                    maxratio = max(maxratio, abs(N) / 4 ** phi(M))
    print(f"M={M}: tuples={len(cache)} zero-or-too-big norms={bad} max|N|/4^phi={maxratio:.3e} {'PASS' if bad == 0 else 'FAIL'}")
    allok &= bad == 0
    # (2) primes p = 1 mod M
    ps = [p for p in primes_upto(20000) if p % M == 1 and p % 4 == 3]
    fails, divides = 0, 0
    for p in ps:
        z = element_of_order(M, p)
        mu = [pow(z, e, p) for e in range(M)]
        diffs = {}
        collided = False
        for i in range(M):
            for j in range(M):
                if i == j:
                    continue
                dv = (mu[i] - mu[j]) % p
                if dv in diffs:
                    (k, l) = diffs[dv]
                    collided = True
                    N = cache.get((i, j, k, l))
                    if N is None:
                        N = norm(M, i, j, k, l)
                    if N % p == 0:
                        divides += 1
                    else:
                        print("   !! collision not explained by norm", p, (i, j, k, l), N)
                        allok = False
                else:
                    diffs[dv] = (i, j)
        fails += collided
    print(f"   inert p=1 mod {M} up to 2e4: {len(ps)} primes, (M3) fails for {fails}; every collision divides its norm: {'PASS' if allok else 'FAIL'} ({divides} collisions)")
print("ALL", "PASS" if allok else "FAIL")

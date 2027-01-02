"""Independent check of MODEL §3.1 (M4) and the per-q counting of §5.1.

(a) Every direction mod q^{2K} is assigned to exactly one kept record (k, z mod q^k).
(b) For every primitive W=(i,j) with small norm and every alpha, the number of kept records
    of depth k that agree with P=(i,-j) mod q^{k-alpha} obeys
      u=k-alpha<=L :  <= q^alpha * (1+1/q if u==0) * ceil(q/(K/2))/q * ceil(q/2)/q
      u>L          :  total over k <= 2 q^alpha.
    (MODEL uses (2/K+1/q)(1/2+1/(2q)) <= 2/K which needs q >> K; here the exact
    small-q version of the same digit argument is checked.)
Directions: chart 1 = (1,z), z mod q^k;  chart 2 = (z,1) with q | z.
"""
import sys, itertools
from math import gcd, ceil


def digit(z, j, q):
    return (z // q ** j) % q


def depth(z, q, K, L):
    k0 = K + 2 * (digit(z, L, q) % (K // 2))
    return k0 + (digit(z, k0 - 1, q) % 2)


def records(q, K, L):
    """kept records: (chart, k, z mod q^k) with depth(z)=k"""
    recs = []
    for k in range(K, 2 * K):
        mod = q ** k
        for z in range(mod):
            if depth(z, q, K, L) == k:
                recs.append((1, k, z))
        for z in range(0, mod, q):
            if depth(z, q, K, L) == k:
                recs.append((2, k, z))
    return recs


def agrees(chart, z, k, P, u, q):
    """does the direction (chart,z) mod q^k agree with P=(a,b) mod q^u (as directions)?"""
    if u == 0:
        return True
    a, b = P
    m = q ** u
    # direction vector
    vec = (1, z) if chart == 1 else (z, 1)
    # parallel mod q^u <=> a*vec2 - b*vec1 == 0 mod q^u (both have a unit coordinate)
    return (a * vec[1] - b * vec[0]) % m == 0


def run(q, K, L, Wmax):
    recs = records(q, K, L)
    nd = q ** (2 * K) + q ** (2 * K - 1)
    # (a) uniqueness: count lifts of every record to mod q^{2K}; must sum to #directions and be disjoint
    tot = sum(q ** (2 * K - k) for (_, k, _) in recs)
    seen = {}
    dup = 0
    for (c, k, z) in recs:
        key = (c, k, z)
    # explicit disjointness: map each direction mod q^{2K} to its record
    okmap = True
    cnt = 0
    for c in (1, 2):
        rng = range(q ** (2 * K)) if c == 1 else range(0, q ** (2 * K), q)
        for z in rng:
            k = depth(z, q, K, L)
            # digits read must be < k
            k0 = K + 2 * (digit(z, L, q) % (K // 2))
            if not (L < k and k0 - 1 < k):
                okmap = False
            # reduction mod q^{k'} is a kept record iff k' == k
            kept = [kp for kp in range(K, 2 * K) if depth(z % q ** kp, q, K, L) == kp]
            if kept != [k]:
                okmap = False
            cnt += 1
    print(f"q={q} K={K} L={L}: records={len(recs)}  sum of lifts={tot}  #dirs mod q^2K={nd}  "
          f"exactly-one-record={'PASS' if (okmap and tot == nd and cnt == nd) else 'FAIL'}")
    # (b) per-q counting for primitive W
    fracK = ceil(q / (K // 2)) / q
    frac2 = ceil(q / 2) / q
    worst_small, worst_large, bad = 0.0, 0.0, 0
    for i in range(-Wmax, Wmax + 1):
        for j in range(-Wmax, Wmax + 1):
            if (i, j) == (0, 0) or gcd(i, j) != 1:
                continue
            P = (i, -j)
            for alpha in range(0, 2 * K):
                small_per_k = {}
                large = 0
                for (c, k, z) in recs:
                    u = k - alpha
                    if u < 0:
                        continue
                    if agrees(c, z, k, P, u, q):
                        if u <= L:
                            small_per_k[k] = small_per_k.get(k, 0) + 1
                        else:
                            large += 1
                for k, n in small_per_k.items():
                    u = k - alpha
                    bound = q ** alpha * (1 + (1 / q if u == 0 else 0)) * fracK * frac2
                    worst_small = max(worst_small, n / bound)
                    if n > bound + 1e-9:
                        bad += 1
                if large > 0:
                    worst_large = max(worst_large, large / (2 * q ** alpha))
                    if large > 2 * q ** alpha:
                        bad += 1
    print(f"   per-q counts: violations={bad}  max(count/bound) small-u={worst_small:.4f} large-u={worst_large:.4f}  "
          f"{'PASS' if bad == 0 else 'FAIL'}")
    return bad == 0 and okmap and tot == nd


allok = True
for (q, K, L, Wm) in [(3, 4, 1, 3), (5, 4, 1, 2), (3, 6, 2, 2), (7, 4, 1, 1), (3, 4, 2, 3)]:
    allok &= run(q, K, L, Wm)
print("ALL", "PASS" if allok else "FAIL")

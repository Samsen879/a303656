"""LAST §2 / REPORT §3.6 mechanism: bases (w^s, -w), w of order D squarefree, q = P^+(D);
s_+ = s_- mod D/q, s_+ != s_- mod q.

(1) For the ascending complete-prime-block order, the full table of conditional single-label
    counts {(step j, state, z) -> #completions hitting z} is identical in the two tables, for all
    four parities c and ALL targets z simultaneously.                              [(B15)]
(2) h, g, D and all N_p^c(z) agree (this is step j = 0).
(3) If the first-axis q-digit is revealed first, the conditional counts differ (order dependence).
(4) Joint statistics of two labels (|F1 ∩ F2| for fixed targets) can differ.
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from nt import primes_upto, element_of_order, factor, mult_order
from math import gcd


def outputs(p, D, s, c):
    w = element_of_order(D, p)
    b3, b5 = pow(w, s, p), (-w) % p
    X = np.array([pow(b3, 2 * a + c[0], p) for a in range(D)], dtype=np.int64)
    Y = np.array([pow(b5, 2 * b + c[1], p) for b in range(D)], dtype=np.int64)
    return (X[:, None] + Y[None, :]) % p, b3, b5


def trace_table(out, D, order, steps=None):
    """sorted array of (step, stateA, stateB, z, count) rows for the given prefixes of `order`
    (count = number of completions of the state that output z)"""
    a = np.arange(D)
    rows = []
    for j in (range(len(order) + 1) if steps is None else steps):
        kA = np.zeros(D, dtype=np.int64)
        kB = np.zeros(D, dtype=np.int64)
        mA, mB = 1, 1
        for (ax, l) in order[:j]:
            if ax == 0:
                kA = kA * l + (a % l); mA *= l
            else:
                kB = kB * l + (a % l); mB *= l
        key = ((kA[:, None] * mB + kB[None, :]) * (out.max() + 1) + out).ravel()
        vals, cnt = np.unique(key, return_counts=True)
        rows.append(np.stack([np.full(len(vals), j), vals, cnt], axis=1))
    return np.concatenate(rows)


ok = True
for D in (3 * 5 * 7, 3 * 7 * 11, 5 * 7 * 13):
    primes = sorted(factor(D))
    q = primes[-1]
    ps = [p for p in primes_upto(400000) if p % 4 == 3 and ((p - 1) // 2) % D == 0][:2]
    p = ps[0]
    units = [s for s in range(1, D) if gcd(s, D) == 1]
    s_m = units[0]
    s_p = next(s for s in units if s % (D // q) == s_m % (D // q) and s % q != s_m % q)
    asc = [(ax, l) for l in primes for ax in (0, 1)]
    # (X1)/schedule C reveal complete blocks: the admissible low states are those after 2j blocks,
    # j = 0..k-1 (all primes below q, both axes).  Partial states inside the last block are NOT
    # covered by (B15); they are tested separately as an order-dependence illustration.
    k = len(primes)
    low_steps = [2 * j for j in range(k)]                 # before the q-block
    half_q = [2 * k - 1]                                  # a mod q revealed, b mod q not yet
    qfirst = [(0, q)] + [blk for blk in asc if blk != (0, q)]
    same, differs, half_differs = True, False, False
    for c in itertools.product((0, 1), repeat=2):
        om, b3m, b5m = outputs(p, D, s_m, c)
        op, b3p, b5p = outputs(p, D, s_p, c)
        same &= (mult_order(b3m * b3m % p, p), mult_order(b5m * b5m % p, p)) == \
                (mult_order(b3p * b3p % p, p), mult_order(b5p * b5p % p, p))
        same &= np.array_equal(trace_table(om, D, asc, low_steps), trace_table(op, D, asc, low_steps))
        half_differs |= not np.array_equal(trace_table(om, D, asc, half_q), trace_table(op, D, asc, half_q))
        differs |= not np.array_equal(trace_table(om, D, qfirst, [1]), trace_table(op, D, qfirst, [1]))
    print(f"D={D} p={p} s-={s_m} s+={s_p}: complete-block ascending low-state traces (all c, z) identical: "
          f"{'PASS' if same else 'FAIL'}")
    print(f"   order dependence: half-revealed q-block distinguishes: {half_differs};  "
          f"first-axis q-digit read first distinguishes: {differs}")
    ok &= same
    # (4) joint statistics with a second, unchanged label
    c = (0, 1)
    o2, _, _ = outputs(ps[1], D, units[1], c)
    om, _, _ = outputs(p, D, s_m, c)
    op, _, _ = outputs(p, D, s_p, c)
    found = None
    z2s = [0] + np.unique(o2)[:60].tolist()
    z1s = [0] + np.unique(om)[:60].tolist()
    for z1 in z1s:
        for z2 in z2s:
            jm = int(((om == z1) & (o2 == z2)).sum()); jp = int(((op == z1) & (o2 == z2)).sum())
            if jm != jp:
                found = (z1, z2, jm, jp); break
        if found:
            break
    print(f"   joint |F1∩F2| differs for some fixed targets (z1,z2,minus,plus): {found}")
print("ALL", "PASS" if ok else "FAIL")

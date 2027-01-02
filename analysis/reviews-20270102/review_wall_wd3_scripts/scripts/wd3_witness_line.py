"""WD3 §2 (P-WD3-01) by direct enumeration.

For odd D, unit s mod D, inert prime l > 3:
  FULL(D,s,l):  every (a,b) in Z^2 with 2b+1 = 2sa (mod D) has 9^a + 5^{2b+1} = 0 (mod l)
  CRIT(D,s,l):  h_l = g_l = d | D,  5^d = -1,  25^s = 9   (mod l)
Checks FULL <=> CRIT (FULL is evaluated by enumerating the whole period lcm(D,h) x lcm(D,g) whenever
the two special points pass; otherwise one of the two special line points is already a non-hit);
the 'exists s' form (h=g=d|D and 5^d=-1, exactly phi(D)/phi(d) valid s), the QNR equivalence,
and the example l=7, D=3 (s=2 works, s=1 does not)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from math import gcd
from nt import primes_upto, mult_order, phi, lcm


def full_line(D, s, l, h, g):
    La, Lb = lcm(D, h), lcm(D, g)
    inv2 = pow(2, -1, D)
    for a in range(La):
        b0 = ((2 * s * a - 1) * inv2) % D
        bs = np.arange(b0, Lb, D)
        lhs = (pow(9, a, l) + 5 * np.array([pow(25, int(b), l) for b in bs], dtype=np.int64)) % l
        if (lhs != 0).any():
            return False
    return True


ok = True
n_pairs = n_hits = n_full_enum = 0
exists_ok = True
ls = [l for l in primes_upto(20000) if l > 3 and l % 4 == 3]
ORD = {l: (mult_order(9, l), mult_order(25, l)) for l in ls}
for D in range(3, 100, 2):
    units = [s for s in range(1, D) if gcd(s, D) == 1]
    for l in ls:
        h, g = ORD[l]
        valid = []
        for s in units:
            n_pairs += 1
            crit = (h == g and D % h == 0 and pow(5, h, l) == l - 1 and pow(25, s, l) == 9 % l)
            # two special points of the line
            p1 = (1 + pow(5, D, l)) % l == 0
            p2 = (9 + pow(5, 2 * s + D, l)) % l == 0
            if p1 and p2:
                n_full_enum += 1
                full = full_line(D, s, l, h, g)
            else:
                full = False
            if full != crit:
                ok = False
                print("MISMATCH", D, s, l, h, g, full, crit)
            if full:
                valid.append(s)
                n_hits += 1
        # exists-s form
        pred_exists = (h == g and D % h == 0 and pow(5, h, l) == l - 1)
        if bool(valid) != pred_exists:
            exists_ok = False; print("exists mismatch", D, l)
        if valid and len(valid) != phi(D) // phi(h):
            exists_ok = False; print("count mismatch", D, l, len(valid), phi(D) // phi(h))
        if pred_exists:
            qnr = pow(5, (l - 1) // 2, l) == l - 1
            if not qnr:
                exists_ok = False; print("QNR mismatch", D, l)
print(f"(D,s,l) triples: {n_pairs}, full-line witnesses: {n_hits}, fully enumerated lines: {n_full_enum}")
print("FULL <=> CRIT:", "PASS" if ok else "FAIL")
print("exists-s form, count phi(D)/phi(d), 5^d=-1 <=> 5 QNR:", "PASS" if exists_ok else "FAIL")
ex = [s for s in (1, 2) if full_line(3, s, 7, mult_order(9, 7), mult_order(25, 7))]
print("example l=7, D=3: valid s among {1,2} =", ex, "PASS" if ex == [2] else "FAIL")
print("ALL", "PASS" if (ok and exists_ok and ex == [2]) else "FAIL")

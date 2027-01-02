"""MOMENTS §3 (used in WD3 §4 and ARITHMETIC (7),(9)):  sum_{p : D_p <= t} log p <= 8 log(225) t^{3/2} <= 44 t^{3/2},
D_p = lcm(ord_p 9, ord_p 25), over all primes p != 3,5.
Exact for t <= 100: every such p divides some N_W = |9^{i+}25^{j+} - 9^{i-}25^{j-}| with 0 < ||W|| <= sqrt(t)
(box pigeonhole); we factor all N_W, and cross-check from the prime side for p <= 10^6."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import sympy
from nt import mult_order, primes_upto, lcm

JMAX = 10
vals = {}
for i in range(-JMAX, JMAX + 1):
    for j in range(-JMAX, JMAX + 1):
        if (i, j) == (0, 0):
            continue
        if (i, j) < (0, 0) and (-i, -j) in vals:
            continue
        num = 9 ** max(i, 0) * 25 ** max(j, 0)
        den = 9 ** max(-i, 0) * 25 ** max(-j, 0)
        N = abs(num - den)
        assert N != 0
        vals[(i, j)] = N
primes = set()
for W, N in vals.items():
    primes |= set(sympy.factorint(N))
primes -= {3, 5}
Dp = {p: (1 if p == 2 else lcm(mult_order(9, p), mult_order(25, p))) for p in primes}
ok = True
for t in [1, 2, 4, 9, 16, 25, 36, 49, 64, 81, 100]:
    J = math.isqrt(t)
    S = sum(math.log(p) for p in primes if Dp[p] <= t)
    # completeness from the prime side (p <= 1e6)
    miss = [p for p in primes_upto(10 ** 6) if p not in (3, 5) and p not in primes
            and (1 if p == 2 else lcm(mult_order(9, p), mult_order(25, p))) <= t]
    bound = 44 * t ** 1.5
    good = S <= 8 * math.log(225) * t ** 1.5 <= bound + 1e-9 and not miss
    ok &= good
    print(f"t={t:3d}: sum log p = {S:10.3f}   8log225 t^1.5 = {8 * math.log(225) * t ** 1.5:10.3f}   "
          f"44 t^1.5 = {bound:10.1f}   missing primes<=1e6: {len(miss)}  {'PASS' if good else 'FAIL'}")
print("ALL", "PASS" if ok else "FAIL")

#!/usr/bin/env python3
"""Regression tests for fibrekit against facts already recorded in the repo.

Run: python3 -I tools/test_fibrekit.py   (prints PASS lines, exits non-zero on failure)
Sources of the expected values:
  ACP packet (PR #50 head 4548059): beta-line covering, L4 maxima, Prop H horizon
  wave3 L1 / REF-N1a (wave3/integration b8c83cd): same-coset examples, p=19 control
  wave-4 planning census (data/round_mass): round-3 primes
"""
import decimal
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fibrekit as fk  # noqa: E402

FAIL = 0


def check(name, cond, detail=""):
    global FAIL
    print(("[PASS] " if cond else "[FAIL] ") + name + (f" :: {detail}" if detail and not cond else ""))
    if not cond:
        FAIL += 1


# 1. beta-line covering (ACP REPORT 3.5 / independent_checks.BETA_LINE)
BETA_LINE = [
    (7, 3, 0), (11, 5, 3), (19, 9, 7), (31, 3, 2), (43, 21, 7), (71, 5, 1),
    (127, 21, 4), (211, 35, 22), (379, 21, 19), (631, 35, 15), (883, 63, 31),
    (1171, 45, 34), (5167, 9, 1), (7603, 21, 16), (19531, 7, 6),
    (23311, 315, 274), (34651, 315, 314), (169831, 45, 20),
]
ok = all(fk.is_inert(p) and fk.periods(p)[1] == h for p, h, _ in BETA_LINE)
check("beta-line: 18 inert primes with the recorded h5", ok)
check("beta-line: residues cover Z/315",
      all(any(b % h == r for _, h, r in BETA_LINE) for b in range(315)))
# the same classes come from fibres of class (0,0) restricted to the row a = 0
ok = True
for p, h, r in BETA_LINE:
    z = (1 + pow(25, r, p)) % p
    row = sorted(b for a, b in fk.fibre(p, (0, 0), z) if a == 0)
    ok &= row == [r % h]
check("beta-line: row a=0 of F_p^(0,0)(1+25^r) is exactly {r mod h5}", ok)

# 2. Erdos covering control (moduli 2,3,4,8,12,24 <-> primes 3,7,5,17,13,241)
erdos = [(0, 2), (0, 3), (1, 4), (3, 8), (7, 12), (23, 24)]
check("Erdos 1950 covering of Z/24", all(any(k % m == r for r, m in erdos) for k in range(24)))
check("Erdos primes have ord_p 2 = 2,3,4,8,12,24",
      [fk.order(2, p) for p in (3, 7, 5, 17, 13, 241)] == [2, 3, 4, 8, 12, 24])

# 3. same-coset examples (wave3 L1 adverse controls): (M, p, u, z) -> solutions
def coset_solutions(M, p, u, z):
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fk.factorize(p - 1)))
    H = [pow(g, (p - 1) // M * k, p) for k in range(M)]
    C = [u * x % p for x in H]
    S = set(C)
    return sorted((x, (z - x) % p) for x in C if (z - x) % p in S)

check("SC equality example (5,11,1,2) has 3 = (M+1)/2 ordered solutions",
      coset_solutions(5, 11, 1, 2) == [(1, 1), (4, 9), (9, 4)])
check("SC example (7,43,22,1) has 3 ordered solutions",
      coset_solutions(7, 43, 22, 1) == [(2, 42), (22, 22), (42, 2)])

# 4. L4 maxima for M = 3, 5, 7 over p < 3000 (ACP table: same 2,3,3; different 1,2,3)
def l4_max(M, pmax):
    same = diff = 0
    for p in fk.primes_upto(pmax):
        if p <= M or p % M != 1:
            continue
        g = next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fk.factorize(p - 1)))
        mu = [pow(g, (p - 1) // M * k, p) for k in range(M)]
        reps, seen = [], set()
        for u in range(1, p):
            key = min(u * x % p for x in mu)
            if key not in seen:
                seen.add(key)
                reps.append(sorted(u * x % p for x in mu))
        for i, A in enumerate(reps):
            Aset = set(A)
            for B in reps[i:]:
                cnt = {}
                for x in A:
                    for y in B:
                        s = (x + y) % p
                        if s:
                            cnt[s] = cnt.get(s, 0) + 1
                m = max(cnt.values()) if cnt else 0
                if B == A:
                    same = max(same, m)
                else:
                    diff = max(diff, m)
    return same, diff

got = [l4_max(M, 3000) for M in (3, 5, 7)]
check("L4 maxima (same, different coset) for M=3,5,7, p<3000", got == [(2, 1), (3, 2), (3, 3)], str(got))

# 5. Proposition H horizon: 19,789 inert primes in [7, 473899], sum 1/p crosses 1 at the last one
ps = fk.inert_primes(7, 473899)
lo = decimal.Context(prec=50, rounding=decimal.ROUND_FLOOR)
hi = decimal.Context(prec=50, rounding=decimal.ROUND_CEILING)
s_lo = decimal.Decimal(0)
s_hi = decimal.Decimal(0)
for p in ps:
    s_lo = lo.add(s_lo, lo.divide(decimal.Decimal(1), decimal.Decimal(p)))
for p in ps[:-1]:
    s_hi = hi.add(s_hi, hi.divide(decimal.Decimal(1), decimal.Decimal(p)))
check("Prop H horizon", len(ps) == 19789 and ps[-1] == 473899 and s_lo >= 1 and s_hi < 1,
      f"{len(ps)} {ps[-1]} {s_lo} {s_hi}")

# 6. zero target gives a full line (REF-N1a): p=7, c=(0,1), z=0 is u = 1 + 2v (mod 3)
check("p=7, c=(0,1), z=0 is the line u = 1+2v mod 3",
      sorted(fk.fibre(7, (0, 1), 0)) == sorted(((1 + 2 * v) % 3, v) for v in range(3)))

# 7. p=19, c=(0,0), z=2 has 5 points on the 9x9 quotient (REF-N1a control)
check("p=19, c=(0,0), z=2 has 5 fibre points", len(fk.fibre(19, (0, 0), 2)) == 5)

# 8. weights of p = 7 (exact): class 00 is 2/9
check("w_7^(00) = 2/9", abs(fk.weight(7, (0, 0)) - 2 / 9) < 1e-12)

# 9. round-3 primes below 10^5 (supp(p) = {3}): 2*3^k+1 type
r3 = [p for p in fk.inert_primes(7, 100000) if fk.support(p) == (3,)]
check("round-3 primes below 1e5", r3 == [7, 19, 163, 487, 1459, 39367], str(r3))

# 10. slice trace sanity: for p = 31 (h3=15, h5=3) and ell = 3 the trace size is <= 3
n, e, f = fk.slice_count(31, (0, 0), 5, 3, 0, 0)
check("slice_count runs and respects the trivial bound", (e, f) == (1, 1) and 0 <= n <= 3, str((n, e, f)))

# 11. a tiny exact coverage check: the two primes 7 and 11 cannot cover class (0,0)
check("uncovered() > 0 for {7, 11}", fk.uncovered((0, 0), {7: 3, 11: 2}) > 0)

print("ALL PASS" if FAIL == 0 else f"{FAIL} FAILURES")
sys.exit(1 if FAIL else 0)

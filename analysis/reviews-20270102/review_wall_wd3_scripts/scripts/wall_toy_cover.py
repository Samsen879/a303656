"""Independent toy re-implementation of the MODEL §§3-4 covering logic with real F_p arithmetic.

Toy parameters (the asymptotic rules (M4),(M5) are replaced by the simplest rules that keep the
logical structure; (M4) itself is checked separately in wall_m4_partition.py):
  pool Q = {5,7}, r = 1 (|T| = 1), short vectors A = {(1,0),(0,1),(1,1)}, deletion depth Ld = 1,
  main record depth k = 1 + (d_0(z) mod 2)  (directions mod q^2 are split into depth-1/2 records),
  complement: for each T={q}, P in A, s mod q  ->  D = q, request the point s*P mod q.
Each label gets its own real prime p = 3 mod 4 with D | (p-1)/2; bases (M8):
  x = prod zeta_q^{v_q}, y = prod zeta_q^{u_q}, b3 = x, b5 = -y;  c = 01, output x^{2a} - y^{2b+1}.
Main labels: z_p = 0.  Complement labels: direction (1,t), z_p = x^{s a0} - y^{s b0} (may be 0).
(M3) needs p >> D^4 (true for p ~ X in MODEL); toy primes are small, so (M3) is imposed only where it is
used, on the complement labels (D = q).
Checks: full cover of the common torus, complement nonzero fibres <= 1 point, zero fibres are lines, h,g>1,
D | (p-1)/2, quadratic characters (+,-), each row <= one class, minimal subcover and both L3 counts.
Complement labels with equal D reuse slopes (distinct-direction requirement relaxed, as in the
author's cover.py); this only matters for (M1), not for covering.
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from math import gcd
from nt import primes_upto, element_of_order, factor, lcm, mult_order

POOL = [5, 7]
SHORT = [(1, 0), (0, 1), (1, 1)]
LD = 1


def depth(z, q):
    return 1 + (z % q) % 2


def main_records(q):
    recs = []
    for k in (1, 2):
        mod = q ** k
        for z in range(mod):
            if depth(z, q) == k:
                recs.append((k, (1, z)))          # chart (1,z): (u,v) = (1,z)
        for z in range(0, mod, q):
            if depth(z, q) == k:
                recs.append((k, (z, 1)))          # chart (z,1), q|z
    return recs


def agrees(uv, P, q, m):
    u, v = uv
    a, b = P
    return (a * v - b * u) % (q ** m) == 0


# ---- build the request table -------------------------------------------------
per_q = {q: main_records(q) for q in POOL}
labels = []          # each: dict(D=..., comps={q:(k,(u,v))}, kind=..., target=...)
ndel = 0
for combo in itertools.product(*[per_q[q] for q in POOL]):
    comps = dict(zip(POOL, combo))
    deleted = any(agrees(comps[q][1], P, q, LD) for q in POOL for P in SHORT)
    if deleted:
        ndel += 1
        continue
    D = 1
    for q in POOL:
        D *= q ** comps[q][0]
    labels.append(dict(kind='main', D=D, comps=comps))
nmain = len(labels)
for q in POOL:
    t_cycle = [t for t in range(1, q)]
    idx = 0
    for P in SHORT:
        for s in range(q):
            t = t_cycle[idx % len(t_cycle)]
            idx += 1
            labels.append(dict(kind='comp', D=q, comps={q: (1, (1, t))}, P=P, s=s))
print(f"main combos deleted={ndel}, main labels kept={nmain}, complement labels={len(labels) - nmain}")

# ---- assign real primes ------------------------------------------------------
PR = primes_upto(3_000_000)


def m3_ok(D, p, zeta):
    mu = np.array([pow(zeta, e, p) for e in range(D)], dtype=np.int64)
    d = (mu[:, None] - mu[None, :]) % p
    d = d[~np.eye(D, dtype=bool)]
    return len(np.unique(d)) == d.size


used = set()
cand = {}
for lab in labels:
    D = lab['D']
    if D not in cand:
        cand[D] = iter([p for p in PR if p % 4 == 3 and (p - 1) % (2 * D) == 0])
    while True:
        p = next(cand[D])
        if p in used:
            continue
        zeta = element_of_order(D, p)
        # (M3) needs p >> D^4; in MODEL p ~ X is astronomically large.  In the toy it is only
        # required where it is used: complement labels (nonzero targets, D = q small).
        if lab['kind'] == 'main' or m3_ok(D, p, zeta):
            break
    used.add(p)
    lab['p'] = p
    # zeta_q of order q^k for each component, via CRT-splitting of a D-th root
    x, y = 1, 1
    for q, (k, (u, v)) in lab['comps'].items():
        zq = pow(zeta, D // q ** k, p)          # order q^k
        x = x * pow(zq, v % q ** k, p) % p
        y = y * pow(zq, u % q ** k, p) % p
    lab['x'], lab['y'] = x, y
    b5 = (-y) % p
    lab['h'] = mult_order(x * x % p, p)
    lab['g'] = mult_order(b5 * b5 % p, p)
    if lab['kind'] == 'main':
        lab['z'] = 0
    else:
        a0, b0 = lab['P']
        s = lab['s']
        lab['z'] = (pow(x, s * a0, p) - pow(y, s * b0, p)) % p

# ---- structural checks -------------------------------------------------------
ok = True
for lab in labels:
    p, x, y, h, g, D = lab['p'], lab['x'], lab['y'], lab['h'], lab['g'], lab['D']
    if not (h > 1 and g > 1 and lcm(h, g) == D and ((p - 1) // 2) % D == 0):
        ok = False; print("order problem", lab)
    if pow(x, (p - 1) // 2, p) != 1 or pow((-y) % p, (p - 1) // 2, p) != p - 1:
        ok = False; print("quadratic character problem", lab)
print("orders h,g>1, lcm=D | (p-1)/2, characters (+,-):", "PASS" if ok else "FAIL")

N3 = 1
N5 = 1
for lab in labels:
    N3 = lcm(N3, lab['h']); N5 = lcm(N5, lab['g'])
print("common torus", N3, "x", N5, "=", N3 * N5, "points")

cover = np.zeros((N3, N5), dtype=np.int32)
fib_ok = True
rows_ok = True
masks = []
for lab in labels:
    p, x, y, h, g, z = lab['p'], lab['x'], lab['y'], lab['h'], lab['g'], lab['z']
    X2 = np.array([pow(x, 2 * a, p) for a in range(h)], dtype=np.int64)
    Yb = np.array([pow(y, 2 * b + 1, p) for b in range(g)], dtype=np.int64)
    out = (X2[:, None] - Yb[None, :]) % p
    F = (out == z)
    nF = int(F.sum())
    if z != 0 and nF > 1:
        fib_ok = False
    if (F.sum(axis=1) > 1).any():
        rows_ok = False
    # all nonzero targets of this class have <= 1 point?
    vals, cnts = np.unique(out, return_counts=True)
    if lab['kind'] == 'comp' and (cnts[vals != 0] > 1).any():
        fib_ok = False
    lab['max_nonzero_fibre'] = int(cnts[vals != 0].max()) if (vals != 0).any() else 0
    lab['F'] = F
    lift = F[np.arange(N3) % h][:, np.arange(N5) % g]
    masks.append(lift)
    cover += lift
print("complement labels: every nonzero-target fibre of c=01 has <= 1 point (all z):", "PASS" if fib_ok else "FAIL")
print("  (info) main labels, max nonzero fibre size over all z (toy primes too small for (M3)):",
      max(l['max_nonzero_fibre'] for l in labels if l['kind'] == 'main'))
print("  (info) complement labels whose fixed target happens to be 0 (a full line):",
      sum(1 for l in labels if l['kind'] == 'comp' and l['z'] == 0))
print("each row holds <= one class mod g:", "PASS" if rows_ok else "FAIL")
full = bool((cover > 0).all())
print(f"full cover of the common torus: {'PASS' if full else 'FAIL'}  (uncovered={(cover == 0).sum()}, min mult={cover.min()})")

# zero-target fibres are full lines: on (Z/D)^2 the zero set {v_q A = u_q B' mod q^k} is a line with
# D points (one coordinate is a unit at every q); it is a union of fibres of (Z/D)^2 -> Z/h x Z/g,
# each of size D^2/(hg), so on the label's own h x g torus it has exactly h*g/D points.
line_ok = True
for lab in labels:
    if lab['z'] == 0:
        if int(lab['F'].sum()) != lab['h'] * lab['g'] // lab['D']:
            line_ok = False
print("zero-target fibres (main labels and complement labels with z=0) are full lines (hg/D points):",
      "PASS" if line_ok else "FAIL")

# non-primitive inputs: points with A,B' both divisible by 5 or 7 are covered
A = (2 * np.arange(N3)) % N3
B = (2 * np.arange(N5) + 1) % N5
nonprim = ((A[:, None] % 5 == 0) & (B[None, :] % 5 == 0)) | ((A[:, None] % 7 == 0) & (B[None, :] % 7 == 0))
print("non-primitive inputs:", int(nonprim.sum()), "all covered:", "PASS" if bool((cover[nonprim] > 0).all()) else "FAIL")

# ---- minimal subcover and L3 ---------------------------------------------------
active = list(range(len(labels)))
cnt = cover.copy()
for i in sorted(active, key=lambda i: labels[i]['D']):
    m = masks[i]
    if (cnt[m] >= 2).all():
        cnt -= m
        active.remove(i)
assert (cnt > 0).all()
excl_ok = all(((cnt == 1) & masks[i]).any() for i in active)
print(f"minimal subcover: {len(active)} labels, each with an exclusive point: {'PASS' if excl_ok else 'FAIL'}")
L3ok = True
for ell in POOL:
    users = [i for i in active if (labels[i]['h'] * labels[i]['g']) % ell == 0]
    c1 = len(users) >= ell
    line = f"  L3 ell={ell}: active users={len(users)} (>= {ell}: {c1})"
    for ax in ('h', 'g'):
        vals = [0] * len(active)
        J = 0
        for i in active:
            n, e = labels[i][ax], 0
            while n % ell == 0:
                n //= ell; e += 1
            J = max(J, e)
        top = sum(1 for i in active if labels[i][ax] % ell ** J == 0) if J > 0 else None
        if J > 0:
            line += f"; axis {ax}: top level J={J}, labels at top={top} (>= {ell}: {top >= ell})"
            L3ok &= top >= ell
    L3ok &= c1
    print(line)
print("L3 both counts on the minimal cover:", "PASS" if L3ok else "FAIL")
print("ALL", "PASS" if (ok and fib_ok and rows_ok and full and line_ok and L3ok and excl_ok) else "FAIL")

# ---- negative controls -------------------------------------------------------
main_only = np.zeros_like(cover)
for lab, m in zip(labels, masks):
    if lab['kind'] == 'main':
        main_only += m
unc = int((main_only == 0).sum())
print(f"negative control: main table alone leaves {unc} points uncovered "
      f"({'as expected' if unc > 0 else 'UNEXPECTED'})")
# points left by the main table are exactly those whose local direction at some q agrees with a
# short vector mod q (or which are non-primitive there) -- i.e. what the complement must take
expl = np.zeros_like(cover, dtype=bool)
for q in POOL:
    Aq = A[:, None] % q
    Bq = B[None, :] % q
    for (a0, b0) in SHORT:
        expl |= ((a0 * Bq - b0 * Aq) % q == 0)
print("every point missed by the main table agrees mod q with a short vector at some q:",
      "PASS" if bool(expl[main_only == 0].all()) else "FAIL")

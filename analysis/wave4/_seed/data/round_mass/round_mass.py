#!/usr/bin/env python3
"""Heuristic round-mass census for the 2D distortion bet (wave-4 planning).

For every inert prime 7 <= p <= X (p = 3 mod 4) compute
  h3 = ord_p 9, h5 = ord_p 25 (both odd), H_p = max(h3, h5),
  top(p) = largest prime factor of h3*h5,
  w_p = 1/H_p   (upper bound for the largest fibre density, ACP 1.1),
  m_p = 1/p     (typical fibre density).
Round masses: M(l) = sum_{top(p)=l} w_p, and the same with m_p.
Reports head mass sum_{l<=L} M(l) and tail second moment sum_{l>L} M(l)^2.
This is a planning heuristic, not a certificate: X is finite and w_p is an
upper bound, not the exact max fibre density.
"""
import sys, math, json
import numpy as np

X = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000

# smallest-prime-factor sieve up to X//2
N = X // 2 + 1
spf = np.zeros(N + 1, dtype=np.int32)
spf[1] = 1
for i in range(2, int(N ** 0.5) + 1):
    if spf[i] == 0:
        spf[i] = i
        blk = spf[i * i::i]
        mask = blk == 0
        blk[mask] = i
        spf[i * i::i] = blk
idx = np.nonzero(spf == 0)[0]
spf[idx] = idx  # remaining are primes
spf_l = spf.tolist()

def factor(n):
    fs = []
    while n > 1:
        r = spf_l[n]
        fs.append(r)
        while n % r == 0:
            n //= r
    return fs

def order(b, p, m, fs):
    o = m
    for r in fs:
        while o % r == 0 and pow(b, o // r, p) == 1:
            o //= r
    return o

# primes up to X via simple sieve
is_p = np.ones(X + 1, dtype=bool)
is_p[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if is_p[i]:
        is_p[i * i::i] = False
primes = np.nonzero(is_p)[0]
inert = [int(p) for p in primes if p % 4 == 3 and p > 5]

Mw, Mm, cnt = {}, {}, {}
Hsmall = 0
rows = []
for p in inert:
    m = (p - 1) // 2
    fs = factor(m)
    h3 = order(9, p, m, fs)
    h5 = order(25, p, m, fs)
    H = max(h3, h5)
    top = max(factor(h3) + factor(h5))
    Mw[top] = Mw.get(top, 0.0) + 1.0 / H
    Mm[top] = Mm.get(top, 0.0) + 1.0 / p
    cnt[top] = cnt.get(top, 0) + 1
    if p < 400:
        rows.append((p, h3, h5, top))

ls = sorted(Mw)
def head(M, L):
    return sum(v for l, v in M.items() if l <= L)
def tail2(M, L):
    return sum(v * v for l, v in M.items() if l > L)

out = {"X": X, "n_inert": len(inert)}
for L in (3, 5, 7, 13, 31, 50, 100, 200, 500, 1000):
    out[f"L={L}"] = {
        "head_w": round(head(Mw, L), 4), "tail2_w": round(tail2(Mw, L), 6),
        "head_m": round(head(Mm, L), 4), "tail2_m": round(tail2(Mm, L), 6),
    }
# l * M(l) profile (should be roughly bounded if mass_l ~ C/l)
prof = []
for lo, hi in ((3, 10), (10, 100), (100, 1000), (1000, 10000), (10000, 100000)):
    sel = [l for l in ls if lo <= l < hi]
    if sel:
        prof.append({"range": [lo, hi], "n_rounds": len(sel),
                     "max_lM_w": round(max(l * Mw[l] for l in sel), 3),
                     "mean_lM_w": round(sum(l * Mw[l] for l in sel) / len(sel), 3),
                     "max_lM_m": round(max(l * Mm[l] for l in sel), 3)})
out["l_times_mass"] = prof
out["largest_rounds_w"] = sorted(((round(v, 4), l, cnt[l]) for l, v in Mw.items()), reverse=True)[:12]
out["total_w"] = round(sum(Mw.values()), 4)
out["total_m"] = round(sum(Mm.values()), 4)
out["small_primes"] = rows[:25]
print(json.dumps(out, indent=1))

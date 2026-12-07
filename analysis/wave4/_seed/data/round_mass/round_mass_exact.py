#!/usr/bin/env python3
"""Round-mass census with exact largest-fibre densities for small primes.

For inert p <= PEXACT the weight is the exact w_p^c = max_z |F_p^c(z)|/(h3*h5)
for each parity class c (ACP section 1.1), computed by a length-p cyclic
convolution. For PEXACT < p <= X the weight is the crude bound 1/H_p.
Rounds are indexed by top(p) = largest prime factor of h3*h5.
Planning heuristic only (finite X; crude tail weights).
"""
import sys, json
import numpy as np

X = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000
PEXACT = int(sys.argv[2]) if len(sys.argv) > 2 else 30_000

N = X // 2 + 1
spf = np.zeros(N + 1, dtype=np.int32)
for i in range(2, int(N ** 0.5) + 1):
    if spf[i] == 0:
        spf[i] = i
        blk = spf[i * i::i]
        blk[blk == 0] = i
        spf[i * i::i] = blk
z = np.nonzero(spf == 0)[0]
spf[z] = z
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

is_p = np.ones(X + 1, dtype=bool); is_p[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if is_p[i]:
        is_p[i * i::i] = False
inert = [int(p) for p in np.nonzero(is_p)[0] if p % 4 == 3 and p > 5]

def exact_weights(p, h3, h5):
    ws = []
    for c1 in (0, 1):
        for c2 in (0, 1):
            A = np.zeros(p); B = np.zeros(p)
            x = pow(3, c1, p)
            for _ in range(h3):
                A[x] = 1; x = x * 9 % p
            y = pow(5, c2, p)
            for _ in range(h5):
                B[y] = 1; y = y * 25 % p
            cnt = np.rint(np.fft.irfft(np.fft.rfft(A) * np.fft.rfft(B), p)).astype(np.int64)
            ws.append(cnt.max() / (h3 * h5))
    return ws  # classes 00, 01, 10, 11

Mw = [dict() for _ in range(4)]
for p in inert:
    m = (p - 1) // 2
    fs = factor(m)
    h3 = order(9, p, m, fs); h5 = order(25, p, m, fs)
    top = max(factor(h3) + factor(h5))
    ws = exact_weights(p, h3, h5) if p <= PEXACT else [1.0 / max(h3, h5)] * 4
    for c in range(4):
        Mw[c][top] = Mw[c].get(top, 0.0) + ws[c]

res = {"X": X, "PEXACT": PEXACT}
for c, name in enumerate(("00", "01", "10", "11")):
    M = Mw[c]
    row = {"total": round(sum(M.values()), 4), "sum_sq_all": round(sum(v * v for v in M.values()), 4)}
    for L in (5, 13, 31, 100):
        row[f"head<= {L}"] = round(sum(v for l, v in M.items() if l <= L), 4)
        row[f"tail_sq> {L}"] = round(sum(v * v for l, v in M.items() if l > L), 5)
    row["top6"] = sorted(((round(v, 4), l) for l, v in M.items()), reverse=True)[:6]
    res["class_" + name] = row
print(json.dumps(res, indent=1))

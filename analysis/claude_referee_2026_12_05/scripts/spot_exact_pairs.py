# Exact integer fibre maxima (chunked bincount, no floating point) for the (class, prime) pairs in a todo JSON.
# Used for the pairs whose producer bound is <= tau but whose trivial bound rho(g3,g5)/H is > tau
# (todo_pairs.json, written by spot_large3.py). spot_fft.py is a fast floating-point cross-check of the same pairs.
import json, sys, time
import numpy as np

def maxN_exact(p, h3, h5, c):
    A = np.array([pow(3, c[0] + 2 * i, p) for i in range(h3)], dtype=np.int64)
    B = np.array([pow(5, c[1] + 2 * j, p) for j in range(h5)], dtype=np.int64)
    cnt = np.zeros(p, dtype=np.int64)
    step = max(1, 20000000 // h5)
    for s in range(0, h3, step):
        cnt += np.bincount(((A[s:s + step, None] + B[None, :]) % p).ravel(), minlength=p)
    assert int(cnt.sum()) == h3 * h5
    return int(cnt.max())

todo = json.load(open(sys.argv[1]))
t0 = time.time(); bad = []; cells = 0
for cs, p, h3, h5, mN in todo:
    e = maxN_exact(p, h3, h5, (int(cs[0]), int(cs[1])))
    cells += h3 * h5
    if e != mN:
        bad.append((cs, p, h3, h5, mN, e))
print(sys.argv[1], 'pairs', len(todo), 'cells', cells, 'mismatches', bad, 'secs', round(time.time() - t0, 1))
raise SystemExit(1 if bad else 0)

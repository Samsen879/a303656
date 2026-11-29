from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, prod

import numpy as np

X, CORE, SLICE, S = 2**15, 1512, 216, 13
PS = (11, 1171, 79, 859, 23)
PHASES = tuple(product(range(6), range(18)))
ORD = ((5, 5), (39, 5), (13, 13), (143, 143), (11, 11))
SCALE = 10**18
STATES = S*75*1573
NATIVE = STATES*prod(PS)
DEN = CORE*len(PHASES)*NATIVE
assert STATES*prod(p+1 for p in PS) < 2**63


def orbit(a, q):
    x, seen, path = 1 % q, {}, []
    while x not in seen:
        seen[x] = len(path)
        path.append(x)
        x = a*x % q
    return path[seen[x]:]


def crt(a, p, b, q):
    return a+p*((b-a)*pow(p, -1, q) % q)


def rg(k):
    return np.arange(k, dtype=np.int64)


j, i5, i11 = rg(13), rg(5), rg(11)
a1171 = crt(j[:, None], 13, rg(3)[None, :], 3)
a859 = crt(j[:, None], 13, i11[None, :], 11)
axes = ((i5[:, None], i5[None, :]),
        (a1171[:, :, None], i5[None, None, :]),
        (j[:, None], j[None, :]),
        (a859[:, None, :, None], a859[None, :, None, :]),
        (i11[:, None], i11[None, :]))

tables, inverse = {}, []
assert [len(orbit(a, CORE)) for a in (3, 5)] == [6, 18]
for p, (da, db), (a, b) in zip(PS, ORD, axes):
    assert p % 4 == 3 and all(p % k for k in range(2, isqrt(p)+1))
    assert (len(orbit(3**6, p)), len(orbit(5**18, p))) == (da, db)
    aa = np.array([pow(3, 6*i, p) for i in range(da)], dtype=np.int64)[a]
    bb = np.array([pow(5, 18*i, p) for i in range(db)], dtype=np.int64)[b]
    tables[p] = [(pow(3, c, p)*aa+pow(5, d, p)*bb) % p
                 for c, d in PHASES]
for a in tables[859]:
    flat = a.ravel()
    order = np.argsort(flat)
    inverse.append((order, np.searchsorted(flat[order], rg(860))))

core_labels = [(pow(3, c+6, CORE)+pow(5, d, CORE)) % CORE
               for c, d in PHASES]
atoms = []
for q in (8, 27, 7):
    sq = [u*u % q for u in range(q)]
    atoms.append(Counter((u+v) % q for u in sq for v in sq))
W = [prod(a[n % q] for a, q in zip(atoms, (8, 27, 7)))
     for n in range(CORE)]
assert sum(W) == CORE**2


def weights(p, n, i):
    return p+1-p*(tables[p][i] == n % p).astype(np.int64)


@lru_cache(None)
def groups_for(left):
    indices = sorted(range(S), key=lambda j: (left[j], j))

    def score(k):
        return (F(sum(left[j] for j in indices[:k])**2, k)
                + F(sum(left[j] for j in indices[k:])**2, S-k))

    cut = max(range(1, S), key=score)
    return tuple(indices[:cut]), tuple(indices[cut:])


def phase_data(n, i):
    left = weights(1171, n, i).sum(axis=1) @ weights(11, n, i).sum(axis=0)
    a, b = weights(79, n, i), weights(23, n, i).ravel()
    baseline = 860*int(b.sum())*int(left @ a.sum(axis=1))
    ix, off = inverse[i]
    address = n % 859
    hits = ix[off[address]:off[address+1]]
    shared = hits//1573
    values = a[shared, hits//121 % 13]*b[hits % 121]
    return tuple(map(int, left)), baseline, shared, values


def compress(left, baseline, shared, values, cells=None):
    low = mid = high = F(0)
    sizes, masses = [], []
    if cells is None:
        cells = groups_for(left)
    for cell in cells:
        v = [left[j] for j in cell]
        mass = int(values[np.isin(shared, cell)].sum())
        low += mass*min(v)
        mid += mass*F(sum(v), len(v))
        high += mass*max(v)
        sizes.append(len(v))
        masses.append(mass)
    return (baseline-859*high, baseline-859*mid,
            baseline-859*low, sizes, masses)


def exact_phase(left, baseline, shared, values):
    return baseline-859*sum(left[int(j)]*int(v) for j, v in zip(shared, values))


def dense(n, i):
    c, d = PHASES[i]
    value = np.ones((2145, 715), dtype=np.int64)
    for p in PS:
        a = np.array([pow(3, c+6*u, p) for u in range(2145)], dtype=np.int64)
        b = np.array([pow(5, d+18*v, p) for v in range(715)], dtype=np.int64)
        value *= p+1-p*((a[:, None]+b[None, :]) % p == n % p)
    return int(value.sum())


witness = None


def profiles(n):
    global witness
    sums = [F(0)]*6
    for i, s in enumerate(core_labels):
        w = W[(n-s) % CORE]
        if w:
            data = phase_data(n, i)
            low, mid, high, sizes, masses = compress(*data)
            one_lo, _, one_hi, _, _ = compress(*data, cells=(tuple(range(S)),))
            truth = exact_phase(*data)
            assert one_lo <= low <= truth <= high <= one_hi
            if witness is None and truth != mid:
                witness = n, i, truth, mid, sizes, masses, data[0]
            entries = low, mid, high, truth, one_lo, one_hi
            for k, v in enumerate(entries):
                sums[k] += w*v
    return tuple(v/DEN for v in sums)


def powers(a):
    x = 1
    while x <= 2*X:
        yield x
        x *= a


def gaussian(ns):
    r = [0]*(2*X+1)
    for a in range(isqrt(2*X)+1):
        for b in range(isqrt(2*X-a*a)+1):
            r[a*a+b*b] += (1+(a != 0))*(1+(b != 0))
    labels = Counter(a+b for a in powers(3) for b in powers(5) if a+b <= 2*X)
    return [sum(w*r[n-s] for s, w in labels.items() if n >= s) for n in ns]


def logs(a):
    z = F(a-1, a+1)
    s = 2*sum(z**(2*j+1)/(2*j+1) for j in range(50))
    return s, s+2*z**101/(101*(1-z*z))


def atan_inverse(a):
    s = sum(F((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(40))
    return s, s+F(1, 81*a**81)


a, b = logs(2)
c, d = logs(3)
e, f = logs(5)
U0, U1 = c*e/(15*b)**2, d*f/(15*a)**2
a, b = atan_inverse(5)
c, d = atan_inverse(239)
P0, P1 = 16*a-4*d, 16*b-4*c


def out(lo, hi=None):
    if hi is None:
        hi = lo
    return (SCALE*lo).__floor__(), (SCALE*hi).__ceil__()


def error(g_values, lo, hi):
    a = b = F(0)
    for g, l, h in zip(g_values, lo, hi):
        assert 0 <= l <= h
        left, right = U0*g-P1*h, U1*g-P0*l
        a += 0 if left <= 0 <= right else min(left*left, right*right)
        b += max(left*left, right*right)
    return out(a/len(g_values), b/len(g_values))


ns = range(X+1+(11-X-1) % SLICE, 2*X+1, SLICE)
G = gaussian(ns)
low, mid, high, true, one_lo, one_hi = map(list, zip(*(profiles(n) for n in ns)))
n, i, truth, center, sizes, masses, left = witness
assert truth == dense(n, i)
assert F(truth-center, NATIVE) == F(-128, 185779165)
print("q and states per core phase:", CORE*prod(PS), STATES)
print("native witness n, phase, sizes, masses:", n, PHASES[i], sizes, masses)
print("left and exact loss for this conditional phase:", left, F(truth-center, NATIVE))

delta = [x-y for x, y in zip(true, mid)]
gx = sum(g*x for g, x in zip(G, delta))
hx = sum(h*x for h, x in zip(mid, delta))
xx = sum(x*x for x in delta)
assert gx == sum(g*x for g, x in zip(G, true))-sum(g*x for g, x in zip(G, mid))
assert sum(x*x-y*y for x, y in zip(true, mid)) == 2*hx+xx
print("window N, raw G2, changed profiles:",
      len(ns), sum(g*g for g in G), sum(bool(x) for x in delta))
print("empirical cross means x1e18:", *[out(x/len(ns)) for x in (gx, hx, xx)])
print("max profile bracket width x1e18:", out(max(b-a for a, b in zip(low, high))))
D, DP, DB = error(G, true, true), error(G, mid, mid), error(G, low, high)
rank1 = error(G, one_lo, one_hi)
assert DB[0] <= D[0] <= D[1] <= DB[1] and DP[1] < D[0]
assert rank1[0] <= DB[0] <= DB[1] <= rank1[1]
assert rank1[1]-rank1[0] > 900*(DB[1]-DB[0])
print("true, compressed center, certified D x1e18:", D, DP, DB)
print("rank-one certified D x1e18:", rank1)

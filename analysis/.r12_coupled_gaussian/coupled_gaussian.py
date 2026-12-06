from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

import numpy as np

X, CORE, R = 2**15, 1512, 216
PS = (11, 71, 43, 463, 23)
PHASES = tuple(product(range(6), range(18)))
SCALE = 10**15


def orbit(a, q):
    seen, path, x = {}, [], 1 % q
    while x not in seen:
        seen[x] = len(path)
        path.append(x)
        x = a*x % q
    return path[seen[x]:]


def crt(a, p, b, q):
    return a+p*((b-a)*pow(p, -1, q) % q)


def grid(p):
    i = np.arange(p*p, dtype=np.int64)
    return i//p, i % p


u5, v5 = grid(5)
u7, v7 = grid(7)
u11, v11 = grid(11)
a71 = crt(u5[None, :], 5, np.arange(7)[:, None], 7)
a463 = crt(u7[:, None], 7, u11[None, :], 11)
b463 = crt(v7[:, None], 7, v11[None, :], 11)
scopes = ((u5, v5), (a71, v5), (u7, v7), (a463, b463), (u11, v11))
orders = ((5, 5), (35, 5), (7, 7), (77, 77), (11, 11))

assert [len(orbit(a, CORE)) for a in (3, 5)] == [6, 18]
tables = {}
for p, (a, b), (da, db) in zip(PS, scopes, orders):
    assert p % 4 == 3 and all(p % k for k in range(2, isqrt(p)+1))
    assert (len(orbit(3**6, p)), len(orbit(5**18, p))) == (da, db)
    x = np.array([pow(3, 6*i, p) for i in range(da)], dtype=np.int64)[a]
    y = np.array([pow(5, 18*i, p) for i in range(db)], dtype=np.int64)[b]
    tables[p] = [(pow(3, c, p)*x+pow(5, d, p)*y) % p for c, d in PHASES]

core_labels = [(pow(3, c+6, CORE)+pow(5, d, CORE)) % CORE
               for c, d in PHASES]
norms = []
for q in (8, 27, 7):
    squares = [x*x % q for x in range(q)]
    norms.append(Counter((a+b) % q for a in squares for b in squares))
W = [prod(norm[n % q] for q, norm in zip((8, 27, 7), norms))
     for n in range(CORE)]
assert sum(W) == CORE**2

JOINT = 25*49*121
LOCAL_MASS = JOINT*prod(PS)
DEN = CORE*len(PHASES)*LOCAL_MASS
assert 7*JOINT*prod(p+1 for p in PS) < 2**63


def weights(p, n, i):
    return p+1-p*(tables[p][i] == n % p).astype(np.int64)


def messages(n, i):
    w11, w71, w43, w463, w23 = [weights(p, n, i) for p in PS]
    left = w71 @ w11
    right = (w43*(w463 @ w23)).reshape(7, 7).sum(axis=1)
    return left, right


def profile(n):
    exact = separate = 0
    for i, s in enumerate(core_labels):
        w = W[(n-s) % CORE]
        if w:
            left, right = messages(n, i)
            exact += w*int(left @ right)
            separate += w*int(left.sum())*int(right.sum())
    return F(exact, DEN), F(separate, 7*DEN)


def dense_control(n, i):
    c, d = PHASES[i]
    period = lcm(5, 7, 11)
    value = np.ones((period, period), dtype=np.int64)
    for p in PS:
        a = np.array([pow(3, c+6*u, p) for u in range(period)], dtype=np.int64)
        b = np.array([pow(5, d+18*v, p) for v in range(period)], dtype=np.int64)
        value *= p+1-p*((a[:, None]+b[None, :]) % p == n % p)
    left, right = messages(n, i)
    assert int(value.sum()) == int(left @ right)
    for j in range(7):
        assert int(value[j::7, :].sum()) == int(left[j])*int(right[j])
    return left, right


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


def log_bounds(a):
    z = F(a-1, a+1)
    s = 2*sum(z**(2*j+1)/(2*j+1) for j in range(50))
    return s, s+2*z**101/(101*(1-z*z))


def atan_bounds(a):
    s = sum(F((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(40))
    return s, s+F(1, 81*a**81)


a, b = log_bounds(2)
c, d = log_bounds(3)
e, f = log_bounds(5)
U0, U1 = c*e/(15*b)**2, d*f/(15*a)**2
a, b = atan_bounds(5)
c, d = atan_bounds(239)
P0, P1 = 16*a-4*d, 16*b-4*c


def out(lo, hi=None):
    if hi is None:
        hi = lo
    return (SCALE*lo).__floor__(), (SCALE*hi).__ceil__()


def moments(g, h):
    return (sum(x*x for x in g),
            sum(x*y for x, y in zip(g, h)),
            sum(y*y for y in h))


def msq(m, count):
    a, b, c = m
    return out((a*U0**2-2*b*U1*P1+c*P0**2)/count,
               (a*U1**2-2*b*U0*P0+c*P1**2)/count)


ns = range(X+1+(11-X-1) % R, 2*X+1, R)
n = 32843
assert n in ns
v11 = tables[11][0] == n % 11
v71 = tables[71][0] == n % 71
a, b, c = int(v11.sum()), int(v71.sum()), int((v71*v11).sum())
p1, p2, p12 = F(a, 25), F(b, 175), F(c, 175)
assert (p1, p2, p12) == (F(3, 25), F(4, 175), F(1, 175))
assert p12 != p1*p2

left, right = dense_control(n, 0)
cov = 7*int(left @ right)-int(left.sum())*int(right.sum())
right_grid = (weights(43, n, 0) *
              (weights(463, n, 0) @ weights(23, n, 0))).reshape(7, 7)
v0 = right_grid[:, 0]
v0_cov = 7*int(left @ v0)-int(left.sum())*int(v0.sum())
assert F(cov, 7*LOCAL_MASS) == F(2428, 205232335)
assert F(v0_cov, LOCAL_MASS) == F(-3552, 146594525)
print("q, dense states, phase table entries:",
      CORE*prod(PS), JOINT, sum(tables[p][0].size for p in PS))
print("native target, hits, product:", n, p1, p2, p12, p1*p2)
print("separator messages:", list(map(int, left)), list(map(int, right)))
print("core norm and covariance before separation:",
      F(W[(n-core_labels[0]) % CORE], CORE), F(cov, 7*LOCAL_MASS))
print("covariance fixing only V_7=0:", F(v0_cov, LOCAL_MASS))

g = gaussian(ns)
h, sep = map(list, zip(*(profile(n) for n in ns)))
delta = [a-b for a, b in zip(h, sep)]
true, wrong = moments(g, h), moments(g, sep)
g_delta = sum(a*b for a, b in zip(g, delta))
sep_delta = sum(a*b for a, b in zip(sep, delta))
delta2 = sum(a*a for a in delta)
assert true[1]-wrong[1] == g_delta
assert true[2]-wrong[2] == 2*sep_delta+delta2
count = len(ns)
exact, fake = msq(true, count), msq(wrong, count)
assert fake[1] < exact[0]
print("window N, raw G2, profiles different:",
      count, true[0], sum(x != 0 for x in delta))
print("empirical cross means x1e15:",
      *[out(x/count) for x in (g_delta, sep_delta, delta2)])
print("real and false D x1e15:", exact, fake)

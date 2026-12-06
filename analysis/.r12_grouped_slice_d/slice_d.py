from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, lcm
import sys

import numpy as np

X, R, Q = 2**22, 216, 16632
SCALE = 10**12


def powers(base, limit):
    a = 1
    while a <= limit:
        yield a
        a *= base


def gaussian():
    limit = 2*X
    s = Counter(a+b for a in powers(3, limit) for b in powers(5, limit)
                if a+b <= limit)
    assert 4*(isqrt(limit)+1) < 2**31
    r = np.zeros(limit+1, dtype=np.int32)
    squares = np.arange(isqrt(limit)+1, dtype=np.int64)**2
    signs = np.full(squares.size, 2, dtype=np.int32)
    signs[0] = 1
    for a, sign in zip(squares, signs):
        j = isqrt(limit-int(a))+1
        r[a+squares[:j]] += sign*signs[:j]
    assert X*(sum(s.values())*int(r.max()))**2 < 2**63
    g = np.zeros(X, dtype=np.int64)
    for a, multiplicity in s.items():
        i = max(0, a-X-1)
        g[i:] += multiplicity*r[X+1+i-a:limit-a+1].astype(np.int64)
    digest = sha256(g.astype("<i8", copy=False)).hexdigest()
    assert digest == "b78d16c8d1294e16829fa2bea673052cbc5403244dde9bf0c8fe9308138a810d"
    return g


def grouped(g, step):
    k = (len(g)//step)*step
    sums = g[:k].reshape(-1, step).sum(axis=0, dtype=np.int64)
    sums[:len(g)-k] += g[k:]
    return list(map(int, np.roll(sums, (X+1)%step)))


def fold(vector, d):
    assert len(vector) % d == 0
    return [sum(vector[a::d]) for a in range(d)]


def cycle(base, q):
    seen, trace = {}, []
    v = 1 % q
    while v not in seen:
        seen[v] = len(trace)
        trace.append(v)
        v = v*base % q
    j = seen[v]
    return j, trace[j:]


def labels(q):
    ja, a = cycle(3, q)
    jb, b = cycle(5, q)
    result = [0]*q
    for u in a:
        for v in b:
            result[(u+v)%q] += 1
    return (ja, len(a), jb, len(b)), result


def circular(a, b):
    q = len(a)
    assert len(b) == q and min(a) >= 0 and min(b) >= 0
    # Every unreduced convolution coefficient is below the packing base.
    width = max(1, (sum(a)*sum(b)).bit_length()//8+1)

    def pack(v):
        data = b"".join(x.to_bytes(width, "little") for x in v)
        return int.from_bytes(data, "little")

    product = (pack(a)*pack(b)).to_bytes(2*q*width, "little")
    coeff = [int.from_bytes(product[j*width:(j+1)*width], "little")
             for j in range(2*q)]
    return [coeff[j]+coeff[j+q] for j in range(q)]


def divisors(q):
    return sorted({d for j in range(1, isqrt(q)+1) if q%j == 0
                   for d in (j, q//j)})


def norm_counts(q):
    squares = [0]*q
    for u in range(q):
        squares[u*u%q] += 1
    return circular(squares, squares)


def profile(q):
    cycles, counts = labels(q)
    mass = sum(counts)
    norms = norm_counts(q)
    K = circular(counts, norms)
    den = q*mass
    assert sum(K) == q*den

    factors = (8, 27, 7) if q == 1512 else (8, 27, 7, 11)
    assert lcm(*factors) == q
    tables = {d: Counter((u*u+v*v)%d for u in range(d) for v in range(d))
              for d in factors}
    for a in range(q):
        x = 1
        for d in factors:
            x *= tables[d][a%d]
        assert x == norms[a]
    assert q*den < 2**63
    check = np.zeros(q, dtype=np.int64)
    norm_array = np.asarray(norms, dtype=np.int64)
    for j, m in enumerate(counts):
        if m:
            check += m*np.roll(norm_array, j)
    assert K == list(map(int, check))

    primitive = {}
    for d in divisors(q):
        reduced = fold(counts, d)
        _, native = labels(d)
        native_mass = sum(native)
        assert all(a*native_mass == b*mass for a, b in zip(reduced, native))
        primitive[d] = d*sum(a*a for a in reduced)-sum(
            v for e, v in primitive.items() if d%e == 0)
        assert primitive[d] >= 0
    energy = F(sum(a*a for a in K), q*den*den)
    assert energy == sum(F((1 if d%2 else (4 if d%4 == 0 else 0))*v,
                           d*d*mass*mass) for d, v in primitive.items())
    return cycles, K, den, energy


def logarithm(a, n=50):
    z = F(a-1, a+1)
    lo = 2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return lo, lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def atan_inverse(a, n=40):
    t = sum(F((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(n))
    return sorted((t, t+F((-1)**n, (2*n+1)*a**(2*n+1))))


def enclosure(lo, hi):
    assert lo <= hi
    return (lo*SCALE).__floor__(), (hi*SCALE).__ceil__()


a, b = logarithm(2)
c, d = logarithm(3)
e, f = logarithm(5)
u0, u1 = c*e/(22*b)**2, d*f/(22*a)**2
a, b = atan_inverse(5)
c, d = atan_inverse(239)
pi0, pi1 = 16*a-4*d, 16*b-4*c


def statistics(counts, sums, squares, K, r):
    cols = range(r, len(K), R)
    return (sum(counts[j] for j in cols), sum(squares[j] for j in cols),
            sum(sums[j]*K[j] for j in cols),
            sum(counts[j]*K[j]**2 for j in cols))


def mse(n, second, cross, norm, den):
    lo = (second*u0**2-2*F(cross, den)*u1*pi1+F(norm, den**2)*pi0**2)/n
    hi = (second*u1**2-2*F(cross, den)*u0*pi0+F(norm, den**2)*pi1**2)/n
    return enclosure(max(F(0), lo), hi)


def evaluate(q, K, den, N, S, T, g2slice, g):
    counts, sums, squares = [fold(v, q) for v in (N, S, T)]
    rows = []
    for r in range(R):
        data = statistics(counts, sums, squares, K, r)
        assert data[:2] == g2slice[r]
        left, right = mse(*data, den)
        assert 0 <= right-left <= 1
        rows.append((r, *data, left, right))

    for r in (0, 11, 215):
        offset = (r-X-1)%R
        h = g[offset::R]
        assert (len(h), int(h @ h)) == g2slice[r]
        cross = sum(int(v)*K[(X+1+offset+i*R)%q] for i, v in enumerate(h))
        assert cross == rows[r][3]

    payload = "".join(",".join(map(str, row))+"\n" for row in rows)
    print("q den rows_sha256", q, den, sha256(payload.encode("ascii")).hexdigest())
    print("q min and max (r,N,A,B,C,lo,hi)", q,
          min(rows, key=lambda x:x[-2]), max(rows, key=lambda x:x[-1]))
    print("q slice 11", q, rows[11])
    low = sum(row[1]*row[-2] for row in rows)
    high = sum(row[1]*row[-1] for row in rows)
    print("q overall x1e12 interval", q, low//X, -((-high)//X))
    if "--csv" in sys.argv:
        print("q,r,N,A,B,C,lo,hi")
        for line in payload.splitlines():
            print(q, line, sep=",")
    return rows


g = gaussian()
N = [(2*X-a)//Q-(X-a)//Q for a in range(Q)]
S = grouped(g, Q)
G2 = np.square(g)
T = grouped(G2, Q)
assert sum(N) == X and sum(T) == int(g @ g) == 1026104306002
g2slice = list(zip(fold(N, R), grouped(G2, R)))
print("raw moment and least/greatest slice sizes", sum(T),
      min(fold(N, R)), max(fold(N, R)))
print("actual normalized second moment x1e12",
      *enclosure(sum(T)*u0**2/X, sum(T)*u1**2/X))
p1, k1, d1, e1 = profile(1512)
p2, k2, d2, e2 = profile(Q)
assert all(a*d1 == b*d2*(Q//1512) for a, b in zip(fold(k2, 1512), k1))
print("cycles and Fourier energies", p1, p2, e1, e2, e2-e1)
first = evaluate(1512, k1, d1, N, S, T, g2slice, g)
second = evaluate(Q, k2, d2, N, S, T, g2slice, g)
down = sum(b[-1] < a[-2] for a, b in zip(first, second))
up = sum(a[-1] < b[-2] for a, b in zip(first, second))
print("strict decrease/increase/overlap", down, up, R-down-up)
assert (down, up) == (216, 0)

# Negative control using an incorrect independent product of label marginals.
marginals = [(d, labels(d)[1]) for d in (8, 27, 7, 11)]
wrong = []
for a in range(Q):
    weight = 1
    for d, v in marginals:
        weight *= v[a%d]
    wrong.append(weight)
bad = circular(wrong, norm_counts(Q))
bad_den = Q*sum(wrong)
assert sum(bad) == Q*bad_den
where = next(a for a in range(11, Q, R) if k2[a]*bad_den != bad[a]*d2)
fake = mse(*statistics(N, S, T, bad, 11), bad_den)
assert fake[0] > second[11][-1]
print("false independent CRT at target and actual/false profiles",
      where, F(k2[where], d2), F(bad[where], bad_den))
print("false independent CRT slice 11 MSE x1e12", *fake)

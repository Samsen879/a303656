from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm, prod

X, M0 = 2**17, 216
SMALL = (7, 11)
LARGE = (1019, 1187, 1283, 1307, 1319)
SCALE = 10**12


def orbit(a, q):
    v, seen, path = 1 % q, {}, []
    while v not in seen:
        seen[v] = len(path)
        path.append(v)
        v = a*v % q
    return path[seen[v]:]


def order(a, q):
    return len(orbit(a, q))


def label_counts(q):
    return Counter((a+b) % q for a in orbit(3, q) for b in orbit(5, q))


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


squares = [a*a % M0 for a in range(M0)]
core = Counter((a+b) % M0 for a in squares for b in squares)
labels = label_counts(M0)
H0 = [F(sum(w*core[(n-s) % M0] for s, w in labels.items()),
        M0*sum(labels.values())) for n in range(M0)]


def tail_bound(ps):
    P = prod(1+F(1, p) for p in ps)

    def k(p, other=None):
        sizes = []
        for a in (3, 5):
            base = order(a, M0)
            if other is not None:
                base = lcm(base, order(a, other))
            op = order(a, p)
            sizes.append(op//gcd(op, base))
        return max(sizes)

    delta, pairs = F(0), []
    for i, j in combinations(range(len(ps)), 2):
        p, s = ps[i], ps[j]
        after_p, after_s = k(s, p), k(p, s)
        coeff = P*F(p*s, (p+1)*(s+1))
        delta += coeff/max(k(p)*after_p, k(s)*after_s)
        pairs.append((i, j, after_p, after_s, coeff))
    return P, delta, pairs


def small_tables():
    singles = {}
    for p in SMALL:
        counts = label_counts(M0*p)
        by_target = [[(s % M0, w) for s, w in counts.items() if s % p == v]
                     for v in range(p)]
        den = M0*sum(counts.values())
        singles[p] = [
            F(sum(w*core[(n-s) % M0] for s, w in by_target[n % p]), den)
            for n in range(M0*p)]
    return singles, label_counts(M0*prod(SMALL))


def circular(a, b):
    q = len(a)
    width = (sum(a)*sum(b)).bit_length()//8+1

    def pack(v):
        data = b"".join(x.to_bytes(width, "little") for x in v)
        return int.from_bytes(data, "little")

    z = (pack(a)*pack(b)).to_bytes(2*q*width, "little")
    coeff = [int.from_bytes(z[j*width:(j+1)*width], "little")
             for j in range(2*q)]
    return [coeff[j]+coeff[q+j] for j in range(q)]


def large_tables():
    a, b = orbit(3, M0), orbit(5, M0)
    assert (len(a), len(b)) == (2, 18)
    ells = [(p-1)//2 for p in LARGE]
    assert len(set(ells)) == len(LARGE)
    assert gcd(lcm(len(a), len(b)), prod(ells)) == 1
    cores = []
    for e in (0, 1):
        shifts = [(x+y) % M0 for x in a for y in b[e::2]]
        cores.append([
            F(sum(core[(n-s) % M0] for s in shifts), M0*len(a)*len(b))
            for n in range(M0)])
    assert [a+b for a, b in zip(*cores)] == H0

    local = {}
    for p, ell in zip(LARGE, ells):
        assert p % 4 == 3 and prime(p) and prime(ell)
        xa, xb = orbit(3, p), orbit(25, p)
        assert len(xa) == len(xb) == ell
        xs = set(xa)
        v = [int(x in xs) for x in range(p)]
        local[p] = []
        for e in (0, 1):
            ys = {5**e*y % p for y in xb}
            table = circular(v, [int(x in ys) for x in range(p)])
            for n in (11, 57):
                assert table[n] == sum((n-a) % p in ys for a in xa)
            local[p].append([F(x, ell*ell) for x in table])
    return cores, local


def logarithm(a, n=50):
    z = F(a-1, a+1)
    b = 2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return b, b+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def atan_inverse(a, n=40):
    b = sum(F((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(n))
    return sorted((b, b+F((-1)**n, (2*n+1)*a**(2*n+1))))


a, b = logarithm(2)
c, d = logarithm(3)
e, f = logarithm(5)
U0, U1 = c*e/(17*b)**2, d*f/(17*a)**2
a, b = atan_inverse(5)
c, d = atan_inverse(239)
PI0, PI1 = 16*a-4*d, 16*b-4*c


def round_out(lo, hi):
    return (SCALE*lo).__floor__(), (SCALE*hi).__ceil__()


def error(g_values, lower, upper):
    lo = hi = F(0)
    for g, l, h in zip(g_values, lower, upper):
        products = (PI0*l, PI1*l, PI0*h, PI1*h)
        left, right = U0*g-max(products), U1*g-min(products)
        lo += 0 if left <= 0 <= right else min(left*left, right*right)
        hi += max(left*left, right*right)
    return round_out(lo/len(g_values), hi/len(g_values))


def powers(a):
    x = 1
    while x <= 2*X:
        yield x
        x *= a


reps = [0]*(2*X+1)
for a in range(isqrt(2*X)+1):
    for b in range(isqrt(2*X-a*a)+1):
        reps[a*a+b*b] += (1+(a > 0))*(1+(b > 0))
shifts = Counter(a+b for a in powers(3) for b in powers(5) if a+b <= 2*X)
windows = {}
for r in (11, 2):
    ns = range(X+1+(r-X-1) % M0, 2*X+1, M0)
    g = [sum(w*reps[n-s] for s, w in shifts.items() if n >= s) for n in ns]
    windows[r] = ns, g


def run(ps, small):
    P, delta, pairs = tail_bound(ps)
    q = M0*prod(ps)
    if small:
        singles, counts = small_tables()
        norm_den = q*sum(counts.values())
    else:
        cores, local = large_tables()

    def hit(p, n):
        if small:
            return singles[p][n % (M0*p)]
        return sum(cores[e][n % M0]*local[p][e][n % p] for e in (0, 1))

    print("q, delta x1e12:", q, round_out(delta, delta))
    for r, (ns, g) in windows.items():
        h0 = [H0[n % M0] for n in ns]
        hits = [[hit(p, n) for p in ps] for n in ns]
        truth = []
        for n in ns:
            if small:
                value = sum(w*core[(n-s) % M0] *
                            prod(1 if (n-s) % p == 0 else p+1 for p in ps)
                            for s, w in counts.items())
                truth.append(F(value, norm_den))
            else:
                truth.append(sum(cores[e][n % M0] *
                                 prod(1+F(1, p)-local[p][e][n % p] for p in ps)
                                 for e in (0, 1)))
        approx = [P*(base-sum(F(p, p+1)*v for p, v in zip(ps, row)))
                  for base, row in zip(h0, hits)]
        gaps = [sum(w*min(row[i]/k, row[j]/l) for i, j, k, l, w in pairs)
                for row in hits]
        assert all(0 <= a <= delta*b for a, b in zip(gaps, h0))
        upper = [a+b for a, b in zip(approx, gaps)]
        assert all(a <= b <= c for a, b, c in zip(approx, truth, upper))
        exact, bounded = error(g, truth, truth), error(g, approx, upper)
        assert bounded[0] <= exact[0] <= exact[1] <= bounded[1]
        gap = max((b-a)/h for a, b, h in zip(approx, truth, h0) if h)
        print("r, N, raw G2, true D, sparse D, max relative gap:",
              r, len(ns), sum(v*v for v in g), exact, bounded,
              round_out(gap, gap))

        if r == 11:
            p, s = ps[:2]
            cross = sum((row[0]-base/p)*(row[1]-base/s)
                        for row, base in zip(hits, h0))/len(ns)
            k0, k1 = (ns[0]-r)//M0, (ns[-1]-r)//M0
            grouped = F(0)
            for j in range(p*s):
                count = (k1-j)//(p*s)-(k0-1-j)//(p*s)
                if count:
                    n = r+M0*j
                    grouped += count*(hit(p, n)-H0[r]/p)*(hit(s, n)-H0[r]/s)
            assert cross == grouped/len(ns) != 0
            print("first centered cross moment x1e12:", round_out(cross, cross))


run(SMALL, True)
run(LARGE, False)

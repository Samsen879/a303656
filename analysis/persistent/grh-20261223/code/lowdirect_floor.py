# Replay from the GRH directory: bash code/lowdirect_floor.sh
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path
import sys

PR = [p for p in range(3, 242, 2) if all(p % t for t in range(3, isqrt(p)+1, 2))]
CUTS = [p for p in PR if 23 <= p <= 239]
Q = [p for p in PR if 37 <= p <= 241]
SMALL = [3, 5, 7, 11, 13]
MARK = [17, 19, 23]
GCD = [prod(p for j, p in enumerate(SMALL) if v >> j & 1) for v in range(32)]
ONE = 1 << 44
S = 1 << 80
N = 16*46
SCALE = 10**18


def length(p):
    return (p**16).bit_length()-1


def contents(filename):
    data = {}
    for row in Path(filename).read_text().splitlines():
        name, h, m, t, *rest = row.split()
        assert name == "profile" and len(rest) == 32
        key = int(t), int(h), int(m)
        a = list(map(int, rest))
        assert key not in data and min(a) >= 0
        assert all(a[j] >= a[i] for i in range(32) for j in range(32) if i & j == i)
        data[key] = a
    assert len(data) == len(CUTS)*7
    return data


def independently_check(data, h, m):
    # At gcd 15015 work only modulo the marker (or 1), using exact cycles.
    # For each residue class the coefficient denominator is shared.
    mod = m if m else 1
    choices = range(1, m) if m else (0,)
    top = {a: int((2*a+1) % mod == 0) for a in choices}
    den = 1
    checks = 0
    for p in PR:
        if p not in MARK[:h] and p != m:
            cyc = [p % mod]
            while cyc[-1] != 1 % mod:
                cyc.append(cyc[-1]*p % mod)
                assert len(cyc) < mod
            mult, div = (1, 1) if p in SMALL else (4, 3) if p <= 31 else (2, 1)
            D = p**len(cyc)-1
            updated = {}
            for a in choices:
                z = 0
                for v in cyc:
                    z = z*p + top[a*v % mod]
                updated[a] = top[a]*D*div + z*mult
            top = updated
            den *= D*div
        if p in CUTS:
            v = min(top.values())*ONE-data[p, h, m][-1]*den
            assert 0 <= v and v*(1 << 24) < ONE*den
            checks += 1
    return checks


def initial(data, h, t, z):
    m = MARK[h] if h < 3 else 0
    a = prod(1+F(4, 3*(p-1)) for p in MARK[:h])
    b = prod(1+F(1, p-1) for p in MARK[:h])
    profile = [0]*(N+1)
    for j, g in enumerate(GCD):
        mass = data[t, h if h < 4 else 0, 0][j]
        forced = data[t, h, m][j] if m else 0
        credit = F((a-b)*mass+b*forced, ONE) if h < 4 else F(mass, ONE)
        num = credit.numerator*S // credit.denominator
        tail = sum(length(p) for p in SMALL if g % p == 0)
        for i in range(N+1):
            c = num // (g*z[max(0, i-tail)])
            if c > profile[i]:
                profile[i] = c
    return profile


def step(u, p):
    # Lower sum for positive powers only. The input u is unchanged.
    b = length(p)
    h = [u[0]//(p-1)]
    for i in range(1, len(u)):
        j = max(0, i-b)
        h.append((u[j]+h[j])//p)
    return h


def evaluate(data):
    z = [1]
    for i in range(1, N+1):
        z.append(min(p*z[max(0, i-length(p))] for p in SMALL))
    best = {q: [[0]*(N+1) for _ in range(5)] for q in Q}
    for t in CUTS:
        for h in range(5):
            u = initial(data, h, t, z)
            for p in PR:
                if p <= t:
                    continue
                y = step(u, p)
                if p in best:
                    v = best[p][h]
                    for i in range(N+1):
                        if u[i]+y[i] > v[i]:
                            v[i] = u[i]+y[i]
                if p <= 31:
                    u = [a+4*b//3 for a, b in zip(u, y)]
                else:
                    u = [a+2*b for a, b in zip(u, y)]
    rows = {}
    lower = {}
    for q in Q:
        assert all(a >= b > 0 for r in best[q] for a, b in zip(r, r[1:]))
        s = [min(x)*SCALE//S for x in zip(*best[q][:4])]
        vals = s[0:16*42:16]
        assert len(vals) == 42 and vals[-1] > 0
        rows[q] = vals
        lower[q] = [max(a, x*SCALE//S) for a, x in zip(vals, best[q][4][0:16*42:16])]
    return rows, lower


def discount(rows, lower):
    # Lower bounds for the tails of the j(d) I(d)^2/d^2 mass.
    # Combine the two coefficients at a common grid before rounding.
    G = [S]+[0]*N
    for p in PR:
        b = length(p)
        if p in rows:
            a = c = li = ci = 0
            for i in range(N+1):
                k = max(0, 46-(b+i)//16)
                t = rows[p][k]
                x = lower[p][k]*t
                y = t*t
                assert x-li >= 0 and 2*(x-li) >= y-ci >= 0
                a += (x-li)*G[i]
                c += (y-ci)*G[i]
                li, ci = x, y
            den = p*p*S*SCALE*SCALE
            u = 10**24*a//den
            v = -(-10**24*c//den)
            assert 0 < v <= u
            yield p, u, v
        H = step(G, p)
        num, div = (4,3) if p<=31 else (2,1)
        l, r = num*(div*p-num), num*div*(p-1)
        den = div*div*p*p
        G = [g+(l*G[max(0, i-b)]+r*H[max(0, i-b)])//den for i, g in enumerate(G)]
        assert all(a >= b >= 0 for a, b in zip(G, G[1:]))


if __name__ == "__main__":
    assert __debug__
    data = contents(sys.argv[1])
    n = sum(independently_check(data, h, m)
            for h in range(4) for m in ((0, MARK[h]) if h < 3 else (0,)))
    print("profile_exact_checks", n, "scale", SCALE)
    rows, lower = evaluate(data)
    print("columns", *range(42))
    for q in Q:
        print("floor", q, *rows[q])
    print("range_columns", 0, 4, 8, 16, 24, 32, 41)
    for a, b in [(37, 97), (101, 149), (151, 199), (211, 241), (37, 241)]:
        block = [row for q, row in rows.items() if a <= q <= b]
        print("range", a, b, *(min(r[k] for r in block) for k in (0, 4, 8, 16, 24, 32, 41)))
    table = list(discount(rows, lower))
    print("discount_scale", 10**24)
    for p, a, b in table:
        print("discount", p, a, b)
    for lo, hi in ((37,97), (101,241), (37,241)):
        A = sum(a for p, a, b in table if lo<=p<=hi)
        B = sum(b for p, a, b in table if lo<=p<=hi)
        print("discount_range", lo, hi, A, B, 2*A-B)

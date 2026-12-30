# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftdir_audit.py
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftdir import S, N, R, primes, tick
from siftdir_var import EPS, EXTRA, low_f, low_d
from siftdir_real import Label, powers, divs, prime, I


def mobius():
    ps = primes(96)
    endpoints = sorted(set([1, 15, 21, 97]+ps))
    res = []
    for h in endpoints:
        x = F(1, h)
        terms = lambda n: max(0, F(1, n)-x)
        assert terms(3) >= terms(15)+terms(21)
        lower = 1-x-sum(terms(p) for p in ps)+terms(15)+terms(21)
        assert lower >= 0
        if h != 1:
            res.append((lower, h))
    a, h = min(res)
    print("mobius", len(endpoints), h, a)


def fixed_low():
    # Independent lower sums with exact lengths. Compare to all 32 classes.
    d, f, f0 = low_d(), low_f(), low_f('3')
    aa = {}
    for row in Path("code/receipts/siftdir.csv").read_text().splitlines():
        act, g, *r = map(int, row.split(','))
        aa[g if act else 0] = [x << 40 for x in r]
    base = []
    b = {p: tick(p) for p in primes(241)}
    ww = defaultdict(int)
    for m in range(1, 8193, 2):
        if any(p > 241 for p, e in powers(m)):
            continue
        l = min(N, sum(e*b[p] for p, e in powers(m)))
        base.append((m, l))
        ww[gcd(m, R), l] += int(I(m)*S/m)
    for (g, l), w in ww.items():
        assert w <= d[g][l]
    cnt = rows = 0
    for g in f:
        for a in [g%R, 19*g%R]:
            for tag, cols in f[g].items():
                w = [0]*(N+1)
                w0 = [0]*(N+1)
                for m, l in base:
                    if gcd(2*a*m+1, R) > 1:
                        continue
                    mag = I(m)/I(gcd(g, m))/m
                    if 0 <= tag <= 8:
                        t = isqrt(isqrt(isqrt(S**8//m**tag)))
                    else:
                        k = abs(tag) if abs(tag) in EPS else EXTRA[abs(tag)]**2
                        t = min(S*S*m, S*S*k//m)
                        t = isqrt(t) if tag > 0 else t//S
                    w[l] += int(mag*t)
                    if m%3:
                        w0[l] += int(mag*t)
                for i in range(N, -1, -1):
                    if i < N:
                        w[i] += w[i+1]
                        w0[i] += w0[i+1]
                    assert w[i] <= cols[i] and w0[i] <= f0[g][tag][i]
                    cnt += 2
            for mark in [True, False]:
                if not mark and g != 1:
                    continue
                cols = aa[g if mark else 0]
                w = [0]*len(cols)
                for m, l in base:
                    if gcd(2*a*m+1, R) == 1 and (mark == (a*m%3 == 0)):
                        w[min(l, len(cols)-1)] += int(I(m)*S/I(gcd(g, m))/m)
                for i in range(len(cols)-1, -1, -1):
                    if i+1 < len(cols):
                        w[i] += w[i+1]
                    assert w[i] <= cols[i]
                    rows += 1
    print("gridcheck", len(base), len(ww), cnt, rows)


def variation(x, m):
    f = x.M//(m*x.q)
    t = gcd(x.M//x.h, x.q*f)*gcd(x.M//x.g, x.q*f)
    return min(F(2001*x.L1*t, 1000*x.q*f), x.mu*t/(x.q*f)+F(x.L1, 2*m))


def conditioned():
    by_q = defaultdict(list)
    pts = moments = grids = pairs = n = 0
    for q in (251, 263, 271, 293, 313, 397):
        for v in range(5, 43, 2):
            M = q*v
            p = 2*M+1
            if not prime(p, {2: 1, q: 1, **dict(powers(v))}):
                continue
            x = Label(p)
            if x.q != q:
                continue
            n += 1
            x.M, x.v0 = M, v
            x.mu = x.C*x.m
            x.L1 = x.k*x.C**2
            a = {3*pow(9, i, p)%p: i for i in range(x.h)}
            b = {pow(25, i, p): i for i in range(x.g)}
            assert len(a) == x.h and len(b) == x.g
            x.fibres = {}
            for t in (1, 2, 5):
                F0 = [(i, b[(t-z)%p]) for z, i in a.items() if (t-z)%p in b]
                x.fibres[t] = F0
                pts += len(F0)
                mu = F(M*len(F0), x.h*x.g)
                assert mu <= x.mu
                for e in divs(v):
                    u, w = gcd(e, x.h), gcd(e, x.g)
                    r = Counter((i%u, j%w) for i, j in F0)
                    moment = F(M*M*u*w*sum(z*z for z in r.values()), (x.h*x.g)**2)
                    assert 0 <= moment-mu**2 <= e*variation(x, e)
                    moments += 1
                for e in divs(v):
                    step = variation(x, e)
                    assert step >= 0
                    for k in EPS:
                        for mode in range(3):
                            exception = int(x.L1%q == 0 and (mode == 0 or (mode == 1 and q > k)))
                            w2 = min(1, F(k*k, x.L1**2), F(min(k, x.L1), q**exception*x.L1))
                            fac = q if mode == 2 or (mode == 1 and q <= k) else 1
                            f = v//e
                            c = min(k, fac*f*f)
                            # Here M is small. Use its own exact root upper.
                            b0 = F(1, 2)+F(k*(isqrt(p)+1), M)
                            bound = min(F(2001*k*c, 1000*q*f), b0*c/(q*f)+F(k, 2*e))
                            assert w2*step <= bound
                            grids += 1
            by_q[q].append(x)
    for q, rows in by_q.items():
        for x, y in combinations(rows, 2):
            d = gcd(x.v0, y.v0)
            r = gcd(x.r, y.r)
            u, w = gcd(r, x.h, y.h), gcd(r, x.g, y.g)
            A = x.M*y.M
            base = x.mu*y.mu*A
            assert base.denominator == 1
            upper = variation(x, d)*variation(y, d)*(A*d)**2
            b = base+isqrt(upper.numerator//upper.denominator)
            for f in x.fibres.values():
                a = Counter((i%u, j%w) for i, j in f)
                for h in y.fibres.values():
                    z = u*w*sum(a[i%u, j%w] for i, j in h)
                    z = F(z*A*A, x.h*x.g*y.h*y.g)
                    assert z.denominator == 1 and z <= b
                    pairs += 1
    print("conditional", n, pts, moments, grids, pairs)


def adic():
    n = 0
    for q in (251, 257, 1009, 5003, 18013):
        for a in (1, 3, 5, 45, q, 3*q, q*q):
            for b in (1, 3, 25, q, 5*q, q*q):
                for f0 in (1, 3, 7, 9, 33, 49, 125, q, 3*q):
                    for f in (f0, f0*q):
                        L = a*b
                        if f%q and a%q == b%q == 0:
                            continue
                        m0 = gcd(a, q*f)*gcd(b, q*f)
                        for k in EPS:
                            for mode in range(3):
                                sharp = mode == 0 or (mode == 1 and q > k)
                                exceptional = sharp and f%q and L%q == 0
                                t = q if exceptional else 1
                                w2 = min(1, F(k*k, L*L), F(min(k, L), t*L))
                                c = min(k, (1 if sharp else q)*f*f)
                                assert w2*m0 <= c and w2*m0*L <= k*c
                                if mode and L <= k:
                                    assert w2 == 1
                                n += 1
    print("q_factor", n)


if __name__ == "__main__":
    mobius()
    conditioned()
    adic()
    fixed_low()

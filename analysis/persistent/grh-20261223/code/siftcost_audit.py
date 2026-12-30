# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftcost_audit.py
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftcost import R, S, PP, edge, printed, tick, up
from siftdir import groups
from siftdir_real import I, J, j, powers, divs

N = 4*427


def table():
    out = {}
    for line in Path('code/receipts/siftcost.csv').read_text().splitlines():
        g, *row = map(int, line.split(','))
        assert len(row) == N-tick(241)+1 and row == sorted(row, reverse=True)
        out[g] = [x << 40 for x in row]
    assert sorted(out) == [g for g in range(1, R+1) if R%g == 0]
    return out


def tails():
    # Direct finite lower sums in every low gcd class, including long powers.
    samples = []
    ps = 1 << 240
    for n in range(1, 8193, 2):
        if n%3 == 0 or any(p > 241 for p, a in powers(n)):
            continue
        k = sum(a*tick(p) for p, a in powers(n))
        for v in (*range(10), 21, 42, 63, 84, 105):
            f = n*3**v
            samples.append((f, I(f)/f, min(N-tick(241), k+v*tick(3))))
    count = large = 0
    for g, row in table().items():
        for a in (g, 19*g):
            assert gcd(a, R) == g
            sums = [0]*len(row)
            for f, v, i in samples:
                if gcd(2*a*f+1, R) == 1:
                    sums[i] += int(v*ps/I(gcd(f, g)))
            t = 0
            for i in range(len(row)-1, -1, -1):
                t += sums[i]
                assert t*S <= ps*row[i]
                large += int(i > 427 and t > 0)
                count += 1
    print('direct_low', len(samples), count, large, flush=True)


def finite():
    pairs = count = cols = 0
    for q in (251, 257, 263, 283, 313):
        den = q**3*3**6*lcm(*range(1, 258, 2))
        v = []
        for k in (1, 2, 3):
            for n in range(1, 258, 2):
                m = n*q**k
                if n >= q or gcd(2*m+1, R) > 1:
                    continue
                x = den*I(n)/m
                assert x.denominator == 1
                v.append((n, x.numerator, k >= 2 or n >= 19))
        count += len(v)
        for active in (False, True):
            z = [(n, x, b) for n, x, b in v if not active or n%3 == 0]
            h = defaultdict(int)
            f = defaultdict(int)
            a = c = 0
            for n, x, b in z:
                for e in divs(n):
                    h[e] += x
                    f[e] += b*x
                for n1, y, b1 in z:
                    w = x*y*J(gcd(n, n1))
                    a += w*(b and b1)
                    c += w*(b or b1)
                    pairs += 1
            cols += len(h)
            assert a == sum(j(e)*f[e]*f[e] for e in h)
            assert c == sum(j(e)*f[e]*(2*h[e]-f[e]) for e in h)
            if active:
                assert all(h[e] == h[3*e] and f[e] == f[3*e]
                           for e in list(h) if e%3)
                for x, y in ((a, f), (c, {e:2*h[e]-f[e] for e in h})):
                    assert x == sum(j(e)*f[e]*y[e]*(F(9, 5) if e%9 else 1)
                                    for e in h if e%3 == 0)
    print('finite', count, pairs, cols, flush=True)


def small(active):
    d = {1: [S]+[0]*N}
    for p in PP[1:]:
        b = tick(p)
        n, m = (4, 3) if p <= 31 else (2, 1)
        new = {}
        for g, x in d.items():
            y = [0]*b
            for i in range(b, N):
                y.append(up(x[i-b]+y[i-b], p))
            y.append(up(sum(x[N-b:])+sum(y[N-b:]), p-1))
            # Start at the geometric coefficient (p-1)*I(p)/p for
            # every power, then fix p^1, with the same given x throughout.
            c = n*m if active and p == 3 else n*(m-n)
            z = [0]*b
            for i in range(b, N):
                z.append(up(n*m*p*(p-1)*y[i]+c*x[i-b], (m*p)**2))
            z.append(up(n*m*p*(p-1)*y[N]+c*sum(x[N-b:]), (m*p)**2))
            if R%p == 0:
                if not active or p > 3:
                    new[g] = x
                new[g*p] = z
            else:
                new[g] = [a+t for a, t in zip(x, z)]
        d = new
    return d


def mass(x, b, s):
    y = [0]*b
    for i in range(b, N):
        y.append(up(s*(x[i-b]+y[i-b]), S))
    y.append(up(s*(sum(x[N-b:])+sum(y[N-b:])), S-s))
    return [a+v for a, v in zip(x, y)]


def check():
    old, z = edge(), table()
    totals = {r: [0]*4 for r in old}
    full, act = small(False), small(True)
    gc = groups()
    for b, (_, s, w, q) in gc.items():
        l = [427 if b >= t else min(a*(b-1)//4+1, up(h*427, 40))
             for a, h, t in old]
        for g, x in z.items():
            y = [up(S*x[0], S-s)]
            for i in range(1, N-b+1):
                y.append(x[i]+up(s*y[max(0, i-b)], S))
            z[g] = y
            full[g] = u = mass(full[g], b, s)
            v = None
            if g in act:
                act[g] = v = mass(act[g], b, s)
            q0 = [up(y[max(0, 427-2*b-i)], q) for i in range(N+1)]
            x0 = [y[max(0, 427-b-i)] for i in range(N+1)]
            by_l = {}
            for r, k in zip(old, l):
                if k not in by_l:
                    a0 = a1 = a2 = a3 = 0
                    for i, a in enumerate(x0):
                        c = min(a, y[max(0, k-b-i)]+q0[i])
                        d = c*c
                        e = a*a-(a-c)*(a-c)
                        a0 += u[i]*d
                        a1 += u[i]*e
                        if v:
                            a2 += v[i]*d
                            a3 += v[i]*e
                    by_l[k] = (a0, a1, a2, a3)
                for i, t in enumerate(by_l[k]):
                    totals[r][i] += w*t
    for r, vals in totals.items():
        new = [F(t, S**4) for t in vals]
        assert all(a <= b for a, b in zip(new, old[r]))
        print('fine', *r, *(printed(a) for a in new))
    print('rechecked', len(totals)*4, 'precision', S.bit_length()-1)


if __name__ == '__main__':
    tails()
    finite()
    check()

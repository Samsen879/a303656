# Replay: TMPDIR="$PWD/.work" python3 -I -B -S code/siftcross_audit.py
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement
from math import ceil, gcd, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftcost_real import make, TRIAL, I, J, j, powers, divs, common
from siftdir import primes, tick, up


@cache
def local(p, own, x, y, kind):
    c = I(p)
    d = F(1, p-1)
    exact = c**int(x+y > 0)/p**max(x, y)
    if p == 3:
        assert min(x, y) >= 1 and not own
        m, n, b = c*(x+d)/p**x, c*(y+d)/p**y, c
    else:
        b = 1+c*(3*p-1)*d*d
        m = c*(x+1+d)/p**x if x else 1+c*d
        n = c*(y+1+d)/p**y if y else 1+c*d
    if own:
        assert min(x, y) >= 1
        exact -= c*c/p**(x+y)
        m -= c*(1+c*d)/p**x
        n -= c*(1+c*d)/p**y
        b -= (1+c*d)**2
        assert m == c*(x-(c-1)*d)/p**x and b == c*(p+1-c)*d*d
    if kind == 'V':
        exact = m*int(x == y)
    a = m*n/b
    return a, exact-a


def coeff(powers_a, powers_b, ell, cut, kind):
    row = {(0, 0): F(1)}
    for p in primes(ell):
        x, y = powers_a.get(p, 0), powers_b.get(p, 0)
        k = kind if kind != 'A' else 'E' if p <= cut else 'V'
        m, a = local(p, p == ell, x, y, k)
        nxt = defaultdict(F)
        for (u, v), z in row.items():
            nxt[u, v] += z*m
            nxt[u+int(p <= cut), v+int(p > cut)] += z*a
        row = nxt
    for x in (powers_a, powers_b):
        r = prod(p**j for p, j in x.items() if p > ell)
        for key in row:
            row[key] *= I(r)/r
    return row


def line(x, q):
    # Direct enumeration of the two charts of the top line.
    a, b = pow(9, x.D//q, x.p), pow(25, x.D//q, x.p)
    assert a != 1 or b != 1
    if b == 1:
        return 0, 1
    t = 1
    for j in range(q):
        if a == t:
            return 1, j
        t = t*b%x.p
    raise AssertionError


def exact(x, y):
    m = gcd(x.r, y.r)
    c = common(x, y, m, 256)
    d = z = F(0)
    base = F(1) if x.line(3) == y.line(3) else F(3, 4)
    extra = F(1) if base == 1 else F(1, 3)
    for h in divs(m):
        if h == 1:
            continue
        p = powers(h)[-1][0]
        if x.line(p) == y.line(p):
            z += extra*j(h)
            if h > 55:
                d += extra*j(h)
    assert c/I(m) <= base+z
    psi = max(0, 97*c/I(m)-96*sum(j(u) for u in divs(m) if u <= 55)-J(m))
    assert psi <= 96*d


def audit(q, ell, cut, l, u, data):
    same = match = off = qq = 0
    m = F(1, 2*(ell+1))
    records = [(x, dict(powers(x.r)), x.line(ell), x.line(3), line(x, q)) for x in data]
    totals = {k: defaultdict(F) for k in ('E', 'V', 'A', 'top')}
    e0 = v0 = a0 = t0 = F(0)
    for (x, dx, ax, bx, tx), (y, dy, ay, by, ty) in combinations_with_replacement(records, 2):
        exact(x, y)
        c = gcd(x.r, y.r)
        h = sum(j(v) for v in divs(c) if v > 1 and powers(v)[-1][0] == ell)
        raw = h*I(x.r)*I(y.r)/(x.M*y.M)
        rho = F(int(ax == ay)*(1+2*int(bx == by)), 3)
        e = coeff(dx, dy, ell, cut, 'E')
        v = coeff(dx, dy, ell, cut, 'V')
        a = coeff(dx, dy, ell, cut, 'A')
        assert sum(e.values()) == raw*q*q
        w = F(1 if x == y else 2, q*q)
        for key in e:
            totals['E'][key] += w*e[key]*(rho-m)
            totals['V'][key] += w*v[key]*(rho-m)
            totals['A'][key] += w*a[key]*(rho-m)
            totals['top'][key] += w*e[key]*rho*(tx == ty)
        e0 += w*sum(e.values())*(rho-m)
        v0 += w*sum(v.values())
        a0 += w*sum(a.values())
        t0 += w*sum(e.values())*rho*(tx == ty)
        if x != y:
            same += tx == ty
            match += ax == ay
            off += bx != by
            qq += 1
    assert e0 == sum(totals['E'].values())
    assert t0 == sum(totals['top'].values())
    c1, c2 = F(1, 2**l), F(250, 499) if u == 1 else F(1, 2**u)
    paid = left = top = tail = F(0)
    for (x, y) in totals['E']:
        e, v, a, t = (totals[k][x, y] for k in ('E', 'V', 'A', 'top'))
        assert 0 <= e <= a <= v and t >= 0
        if x+y >= l or y >= u:
            assert e <= c1*v+(c2-c1)*a
            tail += e
        else:
            paid += e-c1*v-(c2-c1)*a
            top += t
        left += c1*v+(c2-c1)*a
    assert 0 <= tail and e0 <= left+paid <= c1*v0+(c2-c1)*a0+paid
    assert 0 <= top <= t0
    print('gram', q, ell, len(data), qq, same, match, off,
          *(ceil(z*10**30) for z in (e0, tail, left, paid, t0, top)), flush=True)


def reserve():
    rlist = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    scale = 1 << 48
    labels = [(tick(p), p, up(2*scale, p)) for p in primes(1021) if p > 241]
    pivots = sorted({j for j, p, w in labels})
    gates = {}
    # Uniform lower guarantee, before the positive terminal letter.
    for i, r in enumerate(rlist):
        prev = 0
        for b in reversed(pivots):
            vals = []
            for a in range(1, r):
                sel = [(p, w) for c, p, w in labels if c >= b and p%r == a]
                v = sum(w for p, w in sel)
                for s in rlist[:i]:
                    v -= max(sum(w for p, w in sel if p%s == c) for c in range(1, s))
                vals.append(v)
            prev = gates[r, b] = max(prev, min(vals))
    count = positive = 0
    words = labels.copy()
    words = [(b, p, w*scale) for b, p, w in words]
    words += [(a+b, p*t, v*w) for a, p, v in labels for b, t, w in labels if a <= b]
    for u in range(1, 129):
        direct = defaultdict(int)
        for b, p, w in words:
            for r in rlist:
                if (2*u*p+1)%r == 0:
                    direct[r, b] += w
                    break
        for k in (0, 86, 93, 102, 171, 189, 205):
            for r in rlist:
                if u%r == 0:
                    continue
                lower = max((gates[r, b] for b in pivots if b >= k), default=0)*scale
                lower += sum(w*max((gates[r, b] for b in pivots if b >= max(a, k-a)), default=0)
                             for a, p, w in labels)
                assert lower <= sum(w for (s, b), w in direct.items() if s == r and b >= k)
                count += 1
                positive += lower > 0
    print('reserve', len(labels), len(words), count, positive, flush=True)


def main():
    reserve()
    first = make(*TRIAL[0])
    audit(251, 17, 7, 4, 3, first)
    second = make(1009, 3*251*5**3)
    audit(1009, 251, 241, 5, 1, second[:12])


if __name__ == '__main__':
    main()

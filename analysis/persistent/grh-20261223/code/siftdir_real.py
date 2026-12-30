# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftdir_real.py
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import ceil, gcd, isqrt, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bridgegram import Label, fk, table

Y = 1 << 96
S = 10**36
B, H = 55, 11
TRIAL = [(251, 1276275), (1009, 255255), (10007, 26565),
         (50021, 5565), (1000003, 291), (10000019, 33)]


@cache
def powers(n):
    u = []
    ell = 2
    while ell*ell <= n:
        if n%ell == 0:
            k = 0
            while n%ell == 0:
                n //= ell
                k += 1
            u.append((ell, k))
        ell += 1 if ell == 2 else 2
    if n > 1:
        u.append((n, 1))
    return tuple(u)


@cache
def divs(n):
    v = [1]
    for p, a in powers(n):
        v = [d*p**j for d in v for j in range(a+1)]
    return tuple(sorted(v))


@cache
def mu(n):
    if any(a >= 2 for p, a in powers(n)):
        return 0
    return (-1)**len(powers(n))


def prime(n, ps):
    # Reject by an explicit Fermat witness or certify n-1 | phi(n).
    assert prod(p**e for p, e in ps.items()) == n-1
    miss = set(ps)
    for a in range(2, 256):
        if pow(a, n-1, n) != 1:
            return False
        miss = {p for p in miss if pow(a, (n-1)//p, n) == 1}
        if not miss:
            return True
    raise ValueError(n)


@cache
def I(n):
    return prod((F(4, 3) if p <= 31 else F(2) for p, a in powers(n)), start=F(1))


@cache
def J(n):
    return n/I(n)


@cache
def j(n):
    return prod((J(p**a)-J(p**(a-1)) for p, a in powers(n)), start=F(1))


@cache
def low(d):
    return sum(j(e) for e in divs(d) if e <= B)


@cache
def psi(d, c):
    u = max(F(0), c/I(d)-((H-1)*low(d)+J(d))/H)
    if u:
        assert c > B and d < H*c
        assert u <= (1-F(1, H))*(J(c)-low(c))
    return u


@cache
def transform(d, e):
    a = sum(mu(e//f)*psi(d, f) for f in divs(e) if f > B and d < H*f)
    assert a >= 0
    return a


def cost(x):
    return ceil(x*S/Y**2)


class Item(Label):
    def __init__(self, p, q, f):
        super().__init__(p)
        self.M = m = (p-1)//2
        for order, a in [(self.h, 9), (self.g, 25)]:
            assert m%order == 0 and pow(a, order, p) == 1
            assert all(pow(a, order//l, p) != 1 for l in f if order%l == 0)
        self.v0 = m//q
        assert self.v0%q != 0
        self.Y = ceil(I(self.v0)*Y/m)
        self.index = self.C**2*self.k
        assert self.active(2) == (m%3 == 0)
        assert p > 1 << 41 and p < 3 << 40
        if self.q == q:
            assert self.r == self.v0//self.C and self.Q == q
            assert I(self.v0) <= self.C*I(self.r)

    @cache
    def line(self, e):
        assert e <= 256 and self.r%e == 0
        a, b = pow(9, self.D//e, self.p), pow(25, self.D//e, self.p)
        for u, v in [(1, 0), (0, 1)]:
            x, y = (a, b) if u else (b, a)
            z = 1
            for k in range(e):
                if x == z:
                    pt = (1, k) if u else (k, 1)
                    if e <= 64:
                        v0, v1 = self.direction(e)
                        assert (v0*pt[1]-v1*pt[0])%e == 0
                    return pt
                z = z*y%self.p
        raise ValueError(e, self.p)

    def sig(self, e, cap):
        return tuple(self.line(t) for t in tested(e, cap))


@cache
def tested(e, cap):
    return tuple(p**b for p, a in powers(e) for b in range(1, a+1) if p**b <= cap)


def common(x, y, d, cap):
    c = d
    for p, a in powers(d):
        for k in range(1, a+1):
            if p**k > cap:
                break
            if x.line(p**k) != y.line(p**k):
                c //= p**(a-k+1)
                break
    assert d%c == 0 and x.sig(c, cap) == y.sig(c, cap)
    return c


def make(q, r):
    assert powers(q) == ((q, 1),) and r%3 == 0 and r%9
    sample, drop, tests = [], 0, 0
    for active, a in [(True, r), (False, r//3*5)]:
        l, h = (1 << 40)//(a*q), (3 << 39)//(a*q)
        for t in range((l+1)|1, h+1, 2):
            n = t*a
            if (n%3 == 0) != active:
                continue
            f = dict(powers(n))
            if max(f) >= q:
                continue
            p = 2*q*n+1
            tests += 1
            ok = prime(p, {2: 1, q: 1, **f})
            assert ok == fk.is_inert(p)
            if not ok:
                continue
            x = Item(p, q, {q: 1, **f})
            if x.q < q:
                drop += 1
            else:
                assert x.q == q
                sample.append(x)
    assert len({x.p for x in sample}) == len(sample)
    print('table', q, r, tests, len(sample), drop, sum(x.active(2) for x in sample),
          sum(x.C > 1 for x in sample), sum(x.index > 97 for x in sample),
          sum(x.index%q == 0 for x in sample), sum(x.index > 4096 for x in sample))
    return sample


def direct(v, q):
    diag = sum(x.Y**2*J(x.v0) for x in v)
    raw = no = old = new = F(0)
    hits = {64: 0, 256: 0}
    paid = {64: F(0), 256: F(0)}
    for x, y in combinations(v, 2):
        d = gcd(x.r, y.r)
        c = common(x, y, d, 64)
        c1 = common(x, y, d, 256)
        assert c%c1 == 0
        w = 2*x.Y*y.Y
        raw += w*J(gcd(x.v0, y.v0))
        no += w*J(d)
        old += w*c/I(d)
        new += w*c1/I(d)
        for cap, b in [(64, c), (256, c1)]:
            a = psi(d, b)
            paid[cap] += w*a
            hits[cap] += int(a > 0)
    print("pairs", q, len(v)*(len(v)-1)//2, *(cost(a) for a in (diag, raw, no, old, new)),
          hits[64], hits[256], cost(paid[64]), cost(paid[256]), flush=True)
    return paid


def sparse(v, q, cap, target):
    by_mult = defaultdict(list)
    for x in v:
        for a in divs(x.r):
            if a > B:
                by_mult[a].append(x)
    z = defaultdict(int)
    count = 0
    for a, xs in by_mult.items():
        if len(xs) < 2:
            continue
        # Each sum over (a,e) is computed by classes only.
        for e in divs(a):
            if e <= B:
                continue
            lines = defaultdict(int)
            p = 0
            for x in xs:
                key = x.sig(e, cap)
                p += 2*x.Y*lines[key]
                lines[key] += x.Y
            count += 1
            if not p:
                continue
            for h in range(1, H, 2):
                d = e*h
                if a%d == 0:
                    z[d, e] += mu(a//d)*p
    assert all(n >= 0 for n in z.values())
    got = defaultdict(F)
    for (d, e), n in z.items():
        if n:
            got[e] += transform(d, e)*n
    assert sum(got.values(), F(0)) == target
    print("sparse", q, cap, count, sum(n > 0 for n in z.values()), len(got),
          cost(sum(got.values(), F(0))))


def variations(rows, q):
    count = bigger = centred = 0
    for x, y in combinations(rows[:24], 2):
        m = gcd(x.v0, y.v0)
        def one(x):
            f = x.M//(q*m)
            a, b = x.M//x.h, x.M//x.g
            t = gcd(a, q*f)*gcd(b, q*f)
            assert gcd(m, x.h)*gcd(m, x.g)*x.index == t*m*m
            mu = x.C*x.m
            return min(F(2001*x.index*t, 1000*q*f), mu*t/(q*f)+F(x.index, 2*m))
        r = one(x)*one(y)
        A = x.M*y.M
        base = x.C*x.m*y.C*y.m*A
        assert base.denominator == 1
        f = isqrt(r.numerator*(A*m)**2//r.denominator)
        assert f*f <= r*(A*m)**2 < (f+1)**2
        z = I(lcm(x.r, y.r))*(base+f)/(A*A)
        _, prices = table(x, y)
        w = min(z, prices[3])
        assert 0 <= w <= prices[3]
        bigger += int(w < prices[3])
        centred += int(w > 0 and not (x.active(2) and y.active(2)))
        count += 1
    print("center", q, count, bigger, centred)


def main():
    for q, r in TRIAL:
        a = make(q, r)
        v = [x for x in a if x.active(2)]
        target = direct(v, q)
        if q >= 1000003:
            for cap in (64, 256):
                sparse(v, q, cap, target[cap])
        variations(sorted(a, key=lambda x: x.p), q)


if __name__ == "__main__":
    main()

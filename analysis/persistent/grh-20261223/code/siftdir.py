# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftdir.py
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path


def up(a, b):
    assert b > 0 and a >= 0
    return (a+b-1)//b


def printed(a):
    return up(10**18*a.numerator, a.denominator)


def primes(n):
    a = bytearray([1])*(n+1)
    for p in range(2, isqrt(n)+1):
        if a[p]:
            a[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(3, n+1, 2) if a[p]]


R = 15015
S = 1 << 90
N = 427


def tick(p):
    assert p > 1 and p&1
    return up((p**N).bit_length(), 40)


def groups():
    out, b, to = {}, 0, 0
    for p in primes((1 << 24)-1):
        if p <= 241:
            continue
        if p > to:
            b = tick(p)
            l, r = p, 1 << 25
            while r-l > 1:
                m = (l+r)//2
                if m**N <= 1 << (40*b):
                    l = m
                else:
                    r = m
            assert l**N <= 1 << (40*b) < r**N
            to = l
            out[b] = [0, 0, 0, p]
        a = out[b]
        a[0] += 1
        a[1] += up(2*S, p)
        a[2] += up(S, p*p)
    return out


def grid(gc=None):
    rows = {}
    for row in Path("code/receipts/siftdir.csv").read_text().splitlines():
        active, g, *z = map(int, row.split(','))
        assert len(z) == N-tick(241)+1
        rows[g if active else 0] = [x << 40 for x in z]
    assert sorted(rows) == [0]+[g for g in range(1, R+1) if R%g == 0]
    out = {}
    gc = groups() if gc is None else gc
    print("grid", "low", len(rows), "high", len(gc), "primes", sum(x[0] for x in gc.values()))
    for b, (_, s, w, p) in gc.items():
        assert 0 < s < S
        nxt = {}
        for g, x in rows.items():
            y = [up(S*x[0], S-s)]
            for i in range(1, N-b+1):
                y.append(x[i]+up(s*y[max(0, i-b)], S))
            nxt[g] = y
        rows = nxt
        out[b] = (w, rows)
    return out


def active(grid, levels, nu):
    ps = primes(max(levels))
    bs = {p: tick(p) for p in ps}
    diag = 0
    mu = 0
    for b, (w, rows) in grid.items():
        x, y = rows[1][-1], rows[0][-1]
        diag += w*x
        mu += w*(nu.denominator*x+nu.numerator*y)**2
    diag = F(diag, S**2)
    mu = F(mu, S**3*nu.denominator**2)
    print("diag_mu", printed(diag), printed(mu))
    for k, e in ((256, 35), (1024, 139), (4096, 553), (16384, 2211)):
        b0 = F(50000+e, 100000)
        cc = nn = 0
        for w, rows in grid.values():
            x, y = rows[1][-1], rows[0][-1]
            cc += w*(2*b0*x*y+b0*b0*y*y)
            nn += w*b0*b0*(x+y)**2
        print('mean', k, printed(cc/S**3), printed(nn/S**3))
    total = 0
    result = {}
    for e in range(1, max(levels)+1, 2):
        n, z, l, m = e, F(1), 0, 0
        for p in ps:
            if p*p > n:
                break
            if n%p:
                continue
            a = 0
            while n%p == 0:
                n //= p
                a += 1
            i = F(4, 3) if p <= 31 else F(2)
            z *= i*(1-(i if a == 1 else F(1))/p)/p**a
            l += a*bs[p]
            m = bs[p]
        if n > 1:
            p = n
            i = F(4, 3) if p <= 31 else F(2)
            z *= i*(1-i/p)/p
            l += bs[p]
            m = bs[p]
        g = gcd(e, R)
        col = sum(w*rows[g][max(0, N-b-l)]**2 for b, (w, rows) in grid.items() if b >= m)
        total += up(col*z.numerator, z.denominator)
        if e in levels:
            result[e] = F(total, S**3)
            print("J", e, printed(result[e]))
    return diag, mu, result


if __name__ == "__main__":
    diag, mu, bounds = active(grid(), [1, 3, 5, 9, 15, 25, 31, 55, 63, 97, 127, 191, 241, 255, 383, 511, 767, 895, 1023, 2047, 3071, 4095, 8191, 16383, 32767], F('.5004'))

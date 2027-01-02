# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftcost.py
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftdir import N, R, S, grid, primes, printed, tick, up

A = F(74415236937793817, 10**18)
B2 = F('.101611277229')**2
PP = [1]+primes(241)
T = 10**18


def hist(d, p):
    """Add all powers of p, separating gcd classes. Scale S."""
    b = tick(p)
    n, m = (4, 3) if p <= 31 else (2, 1)
    new = {}
    for g, x in d.items():
        y = [0]*b
        for k in range(N-b):
            y.append(up(x[k]+y[k], p))
        y.append(up(sum(x[N-b:])+sum(y[N-b:]), p-1))
        assert len(y) == N+1
        z = [0]*(N+1)
        for k, (a, c) in enumerate(zip(x, y)):
            z[min(k+b, N)] += up(n*((p*m-n)*a+m*(p-1)*c), (p*m)**2)
        if R%p == 0:
            assert g%p and g*p not in new
            new[g], new[g*p] = x, z
        else:
            new[g] = [a+c for a, c in zip(x, z)]
    return new


def kernel(gq):
    z = {}
    for g in range(1, R+1):
        if R%g:
            continue
        v = [0]*(N+1)
        for b, (w, rows) in gq.items():
            row = [w*t*t for t in rows[g]]
            assert len(row) == N-b+1
            for i in range(N+1):
                v[i] += row[max(0, N-b-i)]
        z[g] = v
    return z


def literal(e):
    n, p0, z, k = e, 1, F(1), 0
    for p in PP[1:]:
        if n%p:
            continue
        a = 0
        while n%p == 0:
            n //= p
            a += 1
        i = F(4, 3) if p <= 31 else F(2)
        z *= i*(1-(i if a == 1 else F(1))/p)/p**a
        p0 = p
        k += tick(p)*a
    assert n == 1
    return p0, gcd(e, R), min(k, N), z


def costs(z, cutoff=55):
    d = {1: [S]+[0]*N}
    low = [literal(e) for e in range(1, cutoff+1, 2)]
    vals, tails = {}, {}
    for p in PP:
        if p > 1:
            d = hist(d, p)
        a = sum(sum(x*y for x, y in zip(h, z[g])) for g, h in d.items())
        b = sum(t*z[g][j] for r, g, j, t in low if r <= p)
        vals[p] = F(a, S**4)
        tails[p] = vals[p]-b/S**3
        assert 0 <= tails[p] <= vals[p]
        print('smooth', p, printed(vals[p]), printed(tails[p]))
    return vals, tails


def price(vals, y, alpha=0, floor=0):
    paid = vals[y]
    prev = y
    for p in PP+[251]:
        if p <= y:
            continue
        rho = min(F(1), max(F(floor), F(alpha, p-1)))
        paid += rho*((vals[p] if p < 251 else A)-vals[prev])
        prev = p
    return paid


def constants():
    c, v, eps = {}, {}, {}
    for line in Path("code/receipts/siftdir.txt").read_text().splitlines():
        t = line.split()
        if t[0] == 'mean':
            c[int(t[1])] = F(int(t[2]), T)
        if t[0] == 'diag_mu':
            d = F(int(t[1]), T)
        if t[:2] == ['J', '55']:
            gb = F(int(t[2]), T)
    for line in Path("code/receipts/siftdir_var.txt").read_text().splitlines():
        t = line.split()
        if t[0] == 'upper':
            k = int(t[1])
            eps[k], v[k] = F(int(t[2]), 10**5), F(int(t[5]), T)
        if t[0] == 'mixed_per_K':
            ma, mo = (F(int(x), T) for x in t[1:])
    k, b = 4096, F(1, 97)
    assert eps[k] <= b and k*ma >= k*mo
    p = c[k]+v[k]+k*mo+(1-b)*(gb+d)+b*A
    p0 = {k: c[k]+v[k]+k*ma+d for k in c}
    assert printed(p) == 5583176943226228
    print('base', printed(p), *(printed(p0[k]) for k in sorted(c)))
    return p, p0, {k: c[k]+v[k]+k*mo for k in c}, d, eps


def edge():
    out = {}
    for line in Path("code/receipts/siftcost_edge.txt").read_text().splitlines():
        if line.startswith("row "):
            a, h, t, *v = map(int, line.split()[1:])
            assert len(v) == 4 and v[0] <= v[1] and v[2] <= v[3]
            out[a, h, t] = tuple(F(i, T) for i in v)
    assert len(out) == 13
    return out


def main():
    vals, tails = costs(kernel(grid()))
    p, p0, one, diag, eps = constants()
    ed = edge()
    b = F(96, 97)
    for a, h, t, i in [(27, 96, 235, 0), (33, 120, 235, 1),
                        (120, 88, 300, 0), (120, 111, 300, 1)]:
        used = ed[a, h, t][i]
        assert used < B2
        print("absolute", a, h, t, i, printed(used), int((B2-used)*T))
    # original D in (4946), then the full outer table of type Gamma=C=1
    checks = [
        (0, 0, 0, 43, 0, 0),
        (0, 0, 0, 31, 3, 0),
        (0, 0, 0, 7, 7, 32),
        (32, 160, 300, 11, 0, 0),
        (36, 140, 235, 13, 2, 0),
        (36, 160, 235, 13, 3, 0),
        (36, 160, 300, 11, 5, 0),
        (40, 160, 235, 19, 3, 0),
        (40, 160, 300, 31, 2, 0),
    ]
    full = [
        (36, 160, 300, 13, 3, 0),
        (36, 160, 235, 11, 1, 0),
        (40, 160, 235, 7, 3, 0),
        (40, 160, 300, 19, 4, 0),
    ]
    for name, rows in [('D', checks), ('full', full)]:
        for a, h, t, y, alpha, inv in rows:
            high = ed[a, h, t][3 if name == 'D' else 1] if a else F(0)
            v = price(tails, y, alpha, F(1, inv) if inv else 0)
            d = b*v+(b if name == 'D' else 1)*high
            used = p+d
            print(name, a, h, t, y, alpha, inv, printed(v), printed(d),
                  printed(used), int((B2-used)*T), flush=True)
            assert used < B2
    for k, a, h, t, y, alpha, inv in [
        (4096, 0, 0, 0, 47, 0, 0),
        (4096, 0, 0, 0, 31, 3, 32),
        (4096, 36, 160, 235, 19, 3, 0),
        (4096, 36, 160, 300, 7, 7, 0),
        (1024, 36, 160, 235, 31, 4, 0),
        (256, 36, 160, 235, 31, 5, 0),
    ]:
        high = ed[a, h, t][3] if a else F(0)
        v = price(vals, y, alpha, F(1, inv) if inv else 0)
        used = p0[k]+high+v
        print('plain', k, a, h, t, y, alpha, inv, printed(v),
              printed(used), int((B2-used)*T), flush=True)
        assert used < B2

    # For H = first prime above y, every high first-layer mismatch is paid.
    for name, k, a, h, t, y, H in [
        ('agree', 4096, 0, 0, 0, 23, 29),
        ('agree', 4096, 40, 160, 300, 23, 29),
        ('agree', 1024, 36, 140, 235, 23, 29),
        ('agree', 1024, 36, 160, 235, 13, 17),
        ('entire', 4096, 40, 160, 300, 23, 29),
        ('entire', 1024, 36, 160, 300, 23, 29),
    ]:
        assert min(p for p in PP if p > y) == H
        b = F(1, H)
        assert b >= eps[k]
        base = one[k]+(1-b)*(vals[y]+diag)+b*A
        hi = ((1-b)*ed[a, h, t][3] if name == 'agree' else ed[a, h, t][1]) if a else F(0)
        used = base+hi
        print(name, k, a, h, t, y, H, printed(base), printed(hi),
              printed(used), int((B2-used)*T), flush=True)
        assert used < B2


if __name__ == "__main__":
    main()

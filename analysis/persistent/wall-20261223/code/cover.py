#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/cover.py"""
from array import array
from collections import Counter
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def points(p, c, z, bases):
    """Exactly fk.fibre with the two input bases made explicit."""
    x, y = bases
    h, g = (fk.order(t*t % p, p) for t in bases)
    pos = {bval: b for b, bval in
           enumerate(fk._coset(pow(y, c[1], p), y*y % p, g, p))}
    pts = []
    for a, aval in enumerate(fk._coset(pow(x, c[0], p), x*x % p, h, p)):
        b = pos.get((z - aval) % p)
        if b is not None:
            pts.append((a, b))
    assert len(pts) == len({a for a, b in pts}) == len({b for a, b in pts})
    return h, g, pts


def reference():
    checks = 0
    for p in fk.inert_primes(7, 99):
        for c in fk.CLASSES:
            for z in range(p):
                h, g, pts = points(p, c, z, (3, 5))
                assert (h, g) == fk.periods(p)
                assert pts == fk.fibre(p, c, z)
                checks += 1
    print("fibrekit native checks", checks, flush=True)


def pool(x, n, a):
    y = max(i for i in range(12000) if i**1000 <= x**453)
    for p in range(x + 1 + (-x) % n, 2*x + 1, n):
        if p % 20 != a or (n == 77 and p % 3 != 2) or not fk.is_inert(p):
            continue
        if any(q**j > y for q, j in fk.factorize(p - 1).items()):
            continue
        if min(fk.periods(p))**100 > p**49:
            yield p


def primary3():
    # k from two digits, k0-1 is the last digit of the shorter choice.
    for k in range(4, 8):
        d = 3**k
        for z in range(d):
            k0 = 4 + 2 * ((z//3 % 3) % 2)
            if z % 27 and k == k0 + (z // 3**(k0-1) % 3) % 2:
                yield d, 1, z, None
                if z % 3 == 0:
                    yield d, z, 1, None
    # Each depth has two axes; exactly phi(d) slots, all different slopes.
    for k in (1, 2, 3):
        d = 3**k
        dots = [(u, 0) if axis == 0 else (0, u) for axis in (0, 1)
                for u in range(d) if u % 3 == k % 3]
        slopes = [s for s in range(d) if s % 3]
        assert len(dots) == len(slopes)
        for s, dot in zip(slopes, dots):
            yield d, 1, s, dot


def grid77():
    for s in range(77):
        if gcd(s, 77) == 1:
            yield 77, 1, s, None
    for q in (7, 11):
        # No distinct-slope restriction in this second toy.
        for u in range(q):
            yield q, 1, u % (q-1) + 1, (u, 0)
            yield q, 1, (u+1) % (q-1) + 1, (0, u)


def root(p, d):
    for t in range(2, p):
        w = pow(t, (p-1)//d, p)
        if fk.order(w, p) == d:
            return w
    raise AssertionError("no generator")


def lifts(n, h, g, pts):
    for a, b in pts:
        for i in range(a, n, h):
            for j in range(b, n, g):
                yield i*n+j


def run(n, c, candidates, records, rows):
    active = []
    count = array("H", [0]) * (n*n)
    ds = Counter()
    seen_dir = set()
    seen_p = set()
    traces = zero = 0
    for d, u, v, dot in records:
        assert gcd(gcd(u, v), d) == 1 and n % d == 0
        if n == 2187:
            assert (d, u, v) not in seen_dir
            assert u == 1 or (v == 1 and u % 3 == 0)
        seen_dir.add((d, u, v))
        p = next(candidates)
        assert p not in seen_p and (p-1) % (2*n) == 0
        seen_p.add(p)
        w = root(p, d)
        X, Y = pow(w, v, p), pow(w, u, p)
        bases = ((-1)**c[0]*X % p, (-1)**c[1]*Y % p)
        for original, new in zip((3, 5), bases):
            assert pow(original, (p-1)//2, p) == pow(new, (p-1)//2, p)
        z = 0
        if dot is not None:
            A, B = dot
            z = ((-1)**c[0]*pow(X, A, p) + (-1)**c[1]*pow(Y, B, p)) % p
        h, g, pts = points(p, c, z, bases)
        assert (h, g) == (d//gcd(v, d), d//gcd(u, d))
        assert min(h, g) > 1 and lcm(h, g) == d
        if z == 0:
            zero += 1
            assert len(pts)*d == h*g
            for a, b in pts:
                assert (v*(2*a+c[0])-u*(2*b+c[1])) % d == 0
        else:
            assert len(pts) == 1
        if dot is not None:
            a = (A-c[0])*pow(2, -1, h) % h
            b = (B-c[1])*pow(2, -1, g) % g
            assert (a, b) in pts
        for q in fk.factorize(d):
            # Check every terminal q-by-q block (or one-axis q-block).
            h0 = h // gcd(q, h)
            g0 = g // gcd(q, g)
            sizes = Counter((a % h0, b % g0) for a, b in pts)
            full = h % q == 0 and g % q == 0
            assert all(t == (q if z == 0 and full else 1) for t in sizes.values())
            traces += h0*g0
        cells = array("I", lifts(n, h, g, pts))
        assert len(cells) == len(pts) * (n//h) * (n//g)
        for cell in cells:
            count[cell] += 1
        ds[d] += 1
        row = [n, p, *c, d, u, v, *(dot or ("", "")), *bases, h, g, z,
               len(pts), len(cells)]
        active.append((row, cells))
    print("grid", n, c, len(seen_p), min(seen_p), max(seen_p),
          "zero", zero, "D counts", sorted(ds.items()), "terminal blocks", traces)
    print("before", sorted(Counter(count).items()), "covered", n*n-count.count(0))
    assert min(count) >= 1
    keep = []
    for row, cells in active:
        if any(count[t] == 1 for t in cells):
            keep.append((row, cells))
            row.append(1)
        else:
            for t in cells:
                count[t] -= 1
            row.append(0)
        rows.append(",".join(map(str, row)))
    assert min(count) and all(any(count[t] == 1 for t in cells) for _, cells in keep)
    print("minimal by deletion", len(keep), "after", sorted(Counter(count).items()))
    for q in fk.factorize(n):
        for axis in (11, 12):
            exps = [fk.factorize(row[axis]).get(q, 0) for row, _ in keep]
            assert not max(exps) or exps.count(max(exps)) >= q
            print("L3", q, axis - 11, max(exps), exps.count(max(exps)), flush=True)


if __name__ == "__main__":
    reference()
    lines = ["N,p,c1,c2,D,u,v,point_A,point_B,base3,base5,h,g,z,points,lifts,kept"]
    run(77, (0, 1), pool(10**7, 77, 7), grid77(), lines)
    run(2187, (1, 0), pool(10**9, 2187, 19), primary3(), lines)
    data = ("\n".join(lines)+"\n").encode()
    path = Path(__file__).with_name("receipts") / "cover.csv"
    if sys.argv[1:] == ["--write"]:
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(data)
    assert path.read_bytes() == data
    print("cover.csv", len(lines)-1, sha256(data).hexdigest(), "PASS")

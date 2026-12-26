#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/moments.py (g++ C++17)."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import os
import subprocess
import sys

src = Path(__file__).resolve().parent
sys.path.insert(0, str(src))
from targets import fk, iroot, all_counts


def rows():
    todo = {p for p in fk.inert_primes(7, 1300)}
    panels = {}
    for x in (1000, 10000, 100000, 1000000):
        inert = fk.inert_primes(x+1, 2*x)
        for beta in (453, 399):
            y = iroot(x**beta, 1000)
            P = [p for p in inert if max(q**k for q, k in fk.factorize(p-1).items()) <= y]
            todo.update(P)
            panels[x, beta] = P
    payload = "".join(f"{p} {fk.periods(p)[0]} {fk.periods(p)[1]}\n" for p in sorted(todo))
    work = src.parent / ".work.tmp"
    work.mkdir(exist_ok=True)
    exe = work / "orbits"
    subprocess.run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-o", str(exe),
                    str(src / "orbits.cpp")], check=True, env={**os.environ, "TMPDIR": str(work)})
    result = subprocess.run([str(exe)], input=payload.encode(), stdout=subprocess.PIPE,
                            check=True, timeout=7100).stdout
    path = src / "receipts" / "orbits.txt"
    if sys.argv[1:] == ["--write"]:
        path.write_bytes(result)
    assert path.read_bytes() == result
    print(path.name, len(todo), sha256(result).hexdigest(), flush=True)
    # Test both signs against the original 3,5 implementation, on all classes.
    table = {}
    cross = 0
    for line in result.splitlines():
        p, h, g, e3, e5, plus, zp, minus, zm = map(int, line.split())
        assert p not in table and (h, g) == fk.periods(p)
        assert pow(3, h, p) == e3 % p and pow(5, g, p) == e5 % p
        assert max(plus, minus) <= min(h, g)
        if h*g >= 300**3:
            assert (20*max(0, p*max(plus, minus)-4*h*g))**3 <= (41*p)**3*h*g
        assert max(0, p*max(plus, minus)-h*g)**2 <= p**3
        tabs = {}
        for c1, c2 in fk.CLASSES:
            u, v = e3**c1, e5**c2
            count, z = (plus, zp) if u == v else (minus, zm)
            zero = 0 if u == v else gcd(h, g)
            if p <= 1300:
                A = fk.fibre_counts(p, (c1, c2))
                assert A[0] == zero and max(A[1:]) == count and A[u*z % p] == count
                cross += 1
            tabs[c1, c2] = max(count, zero), count, zero
        table[p] = tabs
    assert table.keys() == todo
    print("fibrekit comparisons", cross)
    big = sorted(p for p in table if p > 1300)[::280]
    for p in big:
        for c, zero, mx, _ in all_counts(p, False):
            assert table[p][c] == (max(zero, mx), mx, zero)
    print("larger orbits cross-check", len(big), "sample primes", flush=True)
    return panels, table


def grid():
    for beta in (453, 399):
        v = F(beta, 1000)
        for j in range(2, 9):
            A = 1-v+v/j
            assert (A > F(2,3)) == (j <= (6 if beta == 399 else 3))
            assert (A*3/4 > F(1,2)) == (A > F(2,3))
            assert (1-A)*j == v*(j-1)
            print("price", beta, j, A, 3*A/4, (A+F(1,2))/2)
        assert 3*(3-2*v)/10 == (F(6606,10000) if beta == 399 else F(6282,10000))
        assert 1-2*v/3 == (F(734,1000) if beta == 399 else F(698,1000))
        assert 1-v == (F(601,1000) if beta == 399 else F(547,1000))


def panels_test(panels, table):
    print("X beta used S3 Hlow Dlow nonzeroHigh allHigh zeroStrict #q Jtests")
    for (x, beta), panel in panels.items():
        threshold = 2000-beta
        counts = Counter()
        prices = defaultdict(Counter)
        for p in panel:
            h, g = fk.periods(p)
            D = lcm(h, g)
            counts["sub3"] += p % 3 == 1
            counts["Hlow"] += max(h, g)**2000 <= p**threshold
            counts["Dlow"] += D**2000 <= p**threshold
            for c, (mx, pos, zero) in table[p].items():
                counts["nonzero"] += p**threshold*pos**2000 > (h*g)**2000
                counts["all"] += p**threshold*mx**2000 > (h*g)**2000
                counts["zero"] += zero > pos
                prices[c][fk.top_prime(p)] += F(mx, h*g)
                assert F(mx, h*g) <= F(1, max(h, g))
                if p % 3 == 1 and c == (1, 0):
                    assert F(zero, h*g) == F(1, D)
        tests = 0
        for c, by_q in prices.items():
            W = sum(by_q.values())
            R = len(by_q)
            for j in range(2, 9):
                assert sum(v**j for v in by_q.values())*R**(j-1) >= W**j
                tests += 1
        print(x, beta, len(panel), *(counts[k] for k in
              ("sub3","Hlow","Dlow","nonzero","all","zero")), len(prices[0,0]), tests, flush=True)


if __name__ == "__main__":
    grid()
    panels_test(*rows())
    print("PASS")

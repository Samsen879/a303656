#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/global_pair.py"""
import csv
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, points


def CRT(conditions, modulus):
    z = 0
    for p, residue in conditions:
        d = modulus//p
        z += d * ((pow(d, -1, p)*residue) % p)
    return z % modulus


def verify():
    path = Path(__file__).with_name("receipts")/"cover.csv"
    m = 30
    with path.open() as fp:
        rows = [r for r in csv.DictReader(fp) if r["N"] == "77" and r["kept"] == "1"]
    primes = [int(r["p"]) for r in rows]
    assert len(set(primes)) == len(primes) == 68
    assert min(primes) > 10**7
    P = prod(primes)
    old = fk.inert_primes(7, 10**7)
    assert len(old) == 332397
    # C=30*product(old), M=C*P. Only the residue C mod P is needed.
    Cmod = 30
    bound = 5+P.bit_length()
    for q in old:
        Cmod = Cmod*q % P
        bound += q.bit_length()
    assert gcd(Cmod, P) == 1
    Mmod = Cmod*P % P
    rc, rd = [], []
    for p, row in zip(primes, rows):
        assert fk.is_inert(p) and p % 60 == 47 and p % 77 == 1
        assert all((q**j)**1000 <= 10**(7*453) for q, j in fk.factorize(p-1).items())
        for origin, tar, pairs in ((3, "base3", rc), (5, "base5", rd)):
            ratio = int(row[tar])*pow(origin, -1, p) % p
            n = (p-1)//2
            assert gcd(2*m, n) == 1 and pow(ratio, n, p) == 1
            pairs.append((p, pow(ratio, pow(2*m, -1, n), p)))
    i = ((CRT(rc, P)-1)*pow(Cmod, -1, P)) % P
    s = (1+Cmod*i) % P
    u = (s*s+Mmod*Mmod) % P
    assert gcd(u, P) == 1
    j = ((CRT(rd, P)-1)*pow(Cmod*u, -1, P)) % P
    t = (1+Cmod*u*j) % P
    v = (t*t+(Mmod*u)**2) % P
    A, B = 3*pow(u, m, P) % P, 5*pow(v, m, P) % P
    assert gcd(A*B, P) == 1
    visits = [0]*(77*77)
    hitsets = []
    for p, row in zip(primes, rows):
        assert A % p == int(row["base3"]) and B % p == int(row["base5"])
        h, g, pts = points(p, (0, 1), int(row["z"]), (A % p, B % p))
        assert (h, g) == (int(row["h"]), int(row["g"]))
        cells = [x*77+y for a, b in pts for x in range(a,77,h) for y in range(b,77,g)]
        for n in cells:
            visits[n] += 1
        hitsets.append(cells)
    assert min(visits) >= 1
    assert all(any(visits[n] == 1 for n in cells) for cells in hitsets)
    digest = sha256(f"{P},{Cmod},{i},{j}".encode()).hexdigest()
    print("P bits", P.bit_length(), "log2 M <", bound, "log2 B <", 3+m*(3+6*bound))
    print("sha256(P,C mod P,i,j)", digest)
    print("range", min(primes), max(primes), "prefix", len(old),
          "changed constraints", len(primes), "covered", len(visits), "PASS")


if __name__ == "__main__":
    verify()

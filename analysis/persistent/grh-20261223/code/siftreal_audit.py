# Replay here: TMPDIR="$PWD/.work" bash code/siftreal_audit.sh
from fractions import Fraction as F
from math import gcd, isqrt, prod
from functools import lru_cache
from pathlib import Path
import subprocess
import sys

U = 427
H = 2**17
TOP = (17*U+39)//40+24
CAP = 1 << 21


def sieve(n):
    data = bytearray([1])*(n+1)
    data[:2] = b'\0\0'
    for i in range(2, isqrt(n)+1):
        if data[i]:
            data[i*i::i] = bytes((n-i*i)//i+1)
    return data


prime = sieve(2*CAP+1)
primes = [t for t in range(3, 10000) if prime[t]]
small = (3, 5, 7, 11)


@lru_cache(None)
def factor(n):
    d = {}
    for p in primes:
        if p*p > n:
            break
        if n%p:
            continue
        e = 0
        while n%p == 0:
            n //= p
            e += 1
        d[p] = e
    if n > 1:
        d[n] = 1
    return d


@lru_cache(None)
def divs(n):
    out = [1]
    for p, k in factor(n).items():
        out = [x*p**j for x in out for j in range(k+1)]
    return out


@lru_cache(None)
def L(n):
    return sum(((p**U).bit_length()+39)//40*k for p, k in factor(n).items())


@lru_cache(None)
def I(n):
    return prod((F(4, 3) if p <= 31 else F(2) for p in factor(n)), start=F(1))


@lru_cache(None)
def je(e):
    return prod((F(p)/I(p)-1 if k == 1 else F((p-1)*p**(k-1))/I(p))
                for p, k in factor(e).items())


def key(e):
    return sum(1 << k for k, p in enumerate(small) if e%p == 0)


def run(path, lo, hi):
    marks = {}
    witnesses = {}
    for line in subprocess.check_output([path, str(lo), str(hi)], text=True).splitlines():
        kind, *values = line.split(',')
        if kind == "profile":
            a, h, c = map(int, values)
            marks[a, h] = c
        elif kind == "probe":
            q, M, c, z, r = map(int, values)
            n = 2*M+1
            assert r == pow(2, 64, n)
            assert z == pow(2, M+64, n)
            assert (q, M) not in witnesses
            witnesses[q, M] = c
        elif kind == "group":
            x, y, cut, factors, labels, tests, kept, price = map(int, values)
            assert (x, y, cut) == (lo, hi, TOP)

    Q = [q for q in primes if lo < q <= hi]
    t = min(503, max(43, 6*len(Q)+11))
    wheel = prod(p for p in primes if 5 <= p <= t)
    # Enumerate M without recursion or a bit mask, including repeated top.
    cands = keep = powers = real = hard = 0
    total = 0
    estimate = F(0)
    visited = set()
    for q in Q:
        overall = {}
        lower = {}
        for v in range(3, CAP//q+1, 6):
            M = q*v
            if M < H or max(factor(v)) > q:
                continue
            n = 2*M+1
            high = L(M) >= TOP
            if not high:
                cands += 1
                visited.add(v)
                powers += (v%q == 0)
                if gcd(wheel, n) == 1:
                    c = witnesses.pop((q, M))
                    exact = I(v)*sum(je(e)*I(e)*marks[key(e), L(e)]/e for e in divs(v))
                    assert c >= exact
                    if pow(2, M, n) in (1, n-1):
                        keep += 1
                        total += ((c << 60)+(M*q)-1)//(M*q)
            if not prime[n]:
                continue
            u = v
            while u%q == 0:
                u //= q
            for e in divs(u):
                cost = F(I(u), M)
                overall[e] = overall.get(e, 0)+cost
                if not high:
                    lower[e] = lower.get(e, 0)+cost
            real += not high
        # Exact true low-low + twice low-high charge through CAP.
        for e, m in lower.items():
            pair = 2*overall[e]-m
            upper = F(I(e), e*q)*marks[key(e), L(e)]/(1 << 30)
            assert pair <= upper
            estimate += je(e)*m*pair
            hard += 1
    assert not witnesses
    assert cands == labels and len(visited) == factors
    assert keep == kept and total == price and real <= kept
    assert estimate*(1 << 90) <= price
    print(lo, hi, "labels", labels, "repeated_top", powers, "probes", tests,
          "pass", kept, "true", real, "divisor_rows", hard,
          "observed_floor_2^90", estimate*(1 << 90)//1, "upper_2^90", price)


for lo, hi in [(241, 251), (251, 313), (1583, 1999)]:
    run(str(Path(sys.argv[1]).resolve()), lo, hi)


def order(a, p):
    x = (p-1)//2
    for l in factor(x):
        while x%l == 0 and pow(a, x//l, p) == 1:
            x //= l
    assert pow(a, x, p) == 1
    return x


def mixed_pairs():
    # Small true shifts for the algebraic extension (4627)-(4630).
    # Restrict Q to the ten odd primes through 31, so w_Q=1/3 for Q>q works.
    rows = {}
    x = {}
    labels = mismatch = distinct = 0
    # Add a fixed set of shifts with true top drops, individually verified.
    extra = [809089399, 3115228411, 3034213183, 19136251, 116093251, 1191295351,
             802859851, 342897787, 455159251, 2845257031, 24063751, 590539951,
             2577093751, 103925251, 10720711, 5550427, 130302859]
    for p in extra:
        assert p > 2*H and p%12 == 7
        assert all(p%l for l in range(3, isqrt(p)+1, 2))
    samples = [2*M+1 for M in range(9, H, 6) if prime[2*M+1]]+extra
    for p in samples:
        M = (p-1)//2
        Q = max(factor(M))
        if Q > 31:
            continue
        v = M
        while v%Q == 0:
            v //= Q
        h, g = order(9, p), order(25, p)
        D = h*g//gcd(h, g)
        assert D > 1 and M%D == 0
        q = max(factor(D))
        assert q <= Q
        labels += 1
        mismatch += q != Q
        y = I(v)/M
        rows.setdefault(q, []).append((Q, v, y))
        for e in divs(v):
            z = x.setdefault((q, e), {})
            z[Q] = z.get(Q, 0)+y
    identity = mixed = F(0)
    for q, terms in rows.items():
        for Q, v, y in terms:
            for R, w, t in terms:
                d = gcd(v, w)
                fee = y*t*d/I(d)
                if Q == R:
                    identity += fee
                if Q == R == q:
                    mixed += fee
                elif q < min(Q, R):
                    mixed += fee/9
                    distinct += Q != R
    ID = MIX = F(0)
    allrows = {}
    for (q, e), z in x.items():
        ID += je(e)*sum(t*t for t in z.values())
        MIX += je(e)*(z.get(q, 0)**2+sum((t for Q, t in z.items() if Q > q), F(0))**2/9)
        for Q, t in z.items():
            allrows[Q, e] = allrows.get((Q, e), 0)+t
    ALL = sum(je(e)*z*z for (Q, e), z in allrows.items())
    assert all(isinstance(z, F) for z in [ID, MIX, identity, mixed, ALL])
    assert ID == identity and MIX == mixed
    assert 0 < MIX <= ID <= ALL and distinct > 0
    print("mixed", labels, "lower_top", mismatch, "cross_top_pairs", distinct,
          "rows", len(x), "ok")


mixed_pairs()

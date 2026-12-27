#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/select_cover.py"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import comb, gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, root, run

N = 7*11*13
X = 10**9


def pool():
    # CRT 1 mod 1001, 47 mod 60.
    start = X+1 + (-X) % N
    while start % 60 != 47:
        start += N
    for p in range(start, 2*X+1, N*60):
        if not fk.is_inert(p):
            continue
        if any((q**k)**1000 > X**453 for q,k in fk.factorize(p-1).items()):
            continue
        if min(fk.periods(p))**100 <= p**49:
            continue
        w = root(p,N)
        # Nonzero differences for a fixed ratio form exactly one mu_N coset.
        if len({pow(pow(w,j,p)-1,N,p) for j in range(1,N)}) != N-1:
            continue
        yield p


def rows():
    for z in range(1,7):
        q = [11,13][z % 2]
        for s in range(z,7*q,7):
            if s % q:
                yield 7*q,1,s,None
    for q in (7,11,13):
        for i in range(q):
            for axis in (0,1):
                # Here the lower-dimensional toy repeats patch slopes.
                s = 1+(i+axis) % (q-1)
                yield q,1,s,(i,0) if not axis else (0,i)


def directions(q):
    return [(1,i) for i in range(q)]+[(0,1)]


def crt(d, mods):
    return sum((d//q)*pow(d//q,-1,q)*t for q,t in mods) % d


def key_check():
    # Undeleted main table. For a fixed W and e compare the actual count
    # with the free-key bound. Also test arbitrary projection n modulo N.
    sets = [(11,), (13,)]
    full = []
    for j,u in enumerate(directions(7)):
        q = sets[j % 2][0]
        for v in directions(q):
            full.append({7:u,q:v})
    checks = aggregates = 0
    for b,c in product(range(-15,16), repeat=2):
        if gcd(b,c) != 1:
            continue
        counts = {}
        for row in full:
            e = prod(q for q,(a,t) in row.items() if (b*t-c*a)%q)
            counts[e] = counts.get(e,0)+1
        for e,k in counts.items():
            if e % 7 == 0:
                n = sum((11 if e % 11 == 0 else 13 if e % 13 == 0 else q) == q
                        for q in (11,13))
                assert k <= (7//2+1)*n*(e//7)
            else:
                assert k <= e
            checks += 1
    for n in range(1,N+1):
        if N % n:
            continue
        for q in (11,13):
            d = 7*q
            g = gcd(n,d)
            mult = {}
            for rec in full:
                if q not in rec:
                    continue
                key = tuple((i,w) for i,w in rec.items() if n%i)
                mult[key] = mult.get(key,0)+1
            size = sum(mult.values())
            assert max(mult.values()) <= 2*g
            assert sum(t*t for t in mult.values()) <= 2*g*size
            aggregates += 1
    print("key W,e checks",checks,"projected D,n aggregates",aggregates)


def patch_check():
    # Enumerate every T, pivot class and output support for scaled parameters.
    count = 0
    for n,t,s in ((8,6,4),(9,6,4),(10,8,6),(12,8,5),(13,8,5)):
        qs = [q for q in fk.primes_upto(251) if q > 100][:n]
        for T in combinations(qs,t):
            num = comb(t-1,s-1)
            assert num < T[0]
            choices = list(combinations(T[1:],s-1))
            bins = [0]*num
            for j in range(T[0]):
                k = j % num
                assert T[0] not in choices[k]
                bins[k] += 1
            assert max(bins) <= 2*F(T[0],num)
            count += 1
        assert F(comb(n-s,t-s),comb(t-1,s-1)) == F(t,s)*F(comb(n,t),comb(n,s))
    print("patch splits",count)


def constants():
    # Exponent comparisons use integer powers at the smallest r, no float.
    r = 2**128
    assert F(8,5)**3 > 4
    assert F(65,64)**(5*200) > 2**16
    assert F(1,24)-F(2,512) > F(1,32)
    assert F(1,512) > F(1,1024)
    assert F(1,2**10) > F(1,4096)
    assert F(60,1000)*F(5,8) == F(375,10000)
    assert 10+16*128 < r//4096
    assert F(1,32)-F(14,1000) > F(1,64)
    assert 2**14 > 3*3*1000
    assert 2*(F(1,100000)+F(13,100)*F(1,10000)) < F(6,100000)
    assert F(1,1000)*F(6,100) == F(6,100000)
    print("large parameter comparisons PASS")


def check_rows(lines):
    for line in lines[1:]:
        fields = line.split(",")
        p,d,h,g = (int(fields[i]) for i in (1,4,11,12))
        assert min(h,g)**1000 > p**37
        assert d in (7,11,13,77,91)
        assert h == g == d
        assert p % N == 1 and p % 60 == 47
    for i in range(1, N):
        for j in range(1, N):
            # The scalar-table check below also includes both zero directions.
            if gcd(i*j,7) != 1:
                continue
            z = j*pow(i,-1,7) % 7
            q = (11,13)[z % 2]
            if not i % q or not j % q:
                continue
            s = crt(q*7,[(7,z),(q,j*pow(i,-1,q)%q)])
            assert gcd(s,q*7) == 1 and (i*s-j)%(7*q) == 0


if __name__ == "__main__":
    constants()
    key_check()
    patch_check()
    lines = ["N,p,c1,c2,D,u,v,point_A,point_B,base3,base5,h,g,z,points,lifts,kept"]
    run(N,(0,1),pool(),rows(),lines)
    check_rows(lines)
    data = ("\n".join(lines)+"\n").encode()
    path = Path(__file__).with_name("receipts") / "select.csv"
    if sys.argv[1:] == ["--write"]:
        path.write_bytes(data)
    assert path.read_bytes() == data
    print("select.csv",len(lines)-1,sha256(data).hexdigest(),"PASS")

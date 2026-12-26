#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/high_order.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, root, points

P, X, D, q = 358667, 2**18, 1309, 17
small, mark = (7,11,17), 2
cut = 24


def exponents():
    # All exponents below have common denominator 1000.
    assert 2*190+13 < 500
    assert 1000-460-501 == 1000-350-110-501 == 39
    assert 1000-350+488-1002 > 39
    assert 39 > 30 > 14 > 13
    assert 501+3*155 < 2*500
    assert 655-500 == 155
    assert 540-500 < 45 < 55-4
    assert 155 < 165 < 180-4
    assert 155+13 < 175 < 190-4
    assert 2*(50+7) < 115
    assert 120+155 < 500-115-4
    assert 651 < 700-4
    assert 3*651 < 2000 and 2*(651-500) < 303
    assert 2*651-1000 < 304
    # K16: geometric sum of counts and of insertion norm bounds.
    assert 4**651 > 2**1000
    assert F(9761,10000)+F(2,10**5) < F(977,1000)
    assert F(977,1000)**2 < F(955,1000)
    assert F(955,1000)/F(99,100)+2*500**6*F(1,10**5)**7 < F(965,1000)
    print("powers and norm budgets OK")


def prim(B):
    return [(i,j) for i,j in product(range(-B,B+1), repeat=2)
            if gcd(i,j)==1]


def order_of(s,i,j):
    return D//gcd(D,s*i+j)


def verify_probabilities(unit):
    all_w = prim(cut)
    c = Counter()
    marker = [s for s in unit if s%q==mark]
    for i,j in all_w:
        for a,domain in [(1,unit),(q,marker)]:
            hist = Counter(order_of(s,i,j) for s in domain)
            for e,n in hist.items():
                assert n*D <= len(domain)*2*a*e
                c[a] += n
                c["bounds"] += 1
    print("K10", len(all_w), len(unit), len(marker), dict(c))


def profiles():
    assert P%60 == 47 and fk.is_prime(P) and X < P < 2*X
    ff = fk.factorize(P-1)
    assert max(ff.values())==1 and max(ff)**5 <= X**2
    assert P < D*D and (P-1)%(2*D)==0 and prod(small)==D
    assert min(fk.periods(P))**100>P**49
    w = root(P,D)
    unit = [s for s in range(D) if gcd(D,s)==1]
    verify_probabilities(unit)
    short = prim(1)
    admissible = [s for s in unit if all(order_of(s,i,j)==D for i,j in short)]
    ws = prim(cut-1)
    witness = {}
    for s in admissible:
        for i,j in ws:
            e = order_of(s,i,j)
            if max(abs(i),abs(j))*e < cut:
                witness[s] = (e,i,j)
                break
    safe = [s for s in admissible if s not in witness]
    positive = [s for s in safe if s%q==mark]
    assert safe and positive and witness
    print("slopes", len(admissible), len(safe), len(positive), "reject",len(witness))
    # The first repair uses all local defects, independently of the prime supply test.
    defect = {}
    for l in small:
        for i,j in short:
            pairs = [(a,b) for a,b in product(range(l), repeat=2) if (i*b+j*a)%l==0]
            assert len(pairs)==l
            for a,b in pairs:
                defect[l,a,b]=(i,j)
    inv = {s:pow(s,-1,D) for s in unit}
    cats = Counter()
    repair2 = Counter()
    samples = {}
    for a in range(D):
        for b in range(D):
            L = prod(l for l in small if (l,a%l,b%l) in defect)
            if L>1:
                for l in small:
                    if L%l==0:
                        i,j = defect[l,a%l,b%l]
                        assert (i*b+j*a)%l==0
                cat = ("repair1",L)
            else:
                s = b*inv[a]%D
                if s in witness:
                    e,i,j = witness[s]
                    assert (i*b+j*a)%(D//e)==0
                    assert max(abs(i),abs(j))*e < cut
                    cat = ("repair2",e)
                    repair2[(e,i,j)]+=1
                else:
                    assert s in admissible and (s*a-b)%D==0
                    cat = ("line",1)
            cats[cat]+=1
            if a and b:
                samples.setdefault(cat,(a,b))
    assert sum(cats.values())==D*D
    assert cats["line",1]==len(unit)*len(safe)
    for (e,i,j) in repair2:
        # Over an arbitrary modulus m=D/e, a primitive relation has m solutions.
        m = D//e
        g = gcd(i,m)
        assert g*sum((j*a)%g==0 for a in range(m))==m
        assert m*e*e==D*e
    print("locations", D*D, sorted(cats.items()))
    # Turn the designated points into a single fixed target on their own label.
    count = 0
    for (mode,index),(a,b) in sorted(samples.items()):
        s = b*inv[a]%D if mode=="line" else safe[0]
        z = (pow(w,s*a,P)-pow(w,b,P))%P
        r = positive[0]
        def cells(s,c):
            h,g,pts = points(P,c,z,(pow(w,s,P),P-w))
            assert h == g == D
            return {((2*i+c[0])%D,(2*j+c[1])%D) for i,j in pts}
        assert (a,b) in cells(s,(0,1))
        for c in fk.CLASSES:
            x = cells(s,c)
            y = cells(r,c)
            assert {(a*s*inv[r]%D,b) for a,b in x} == y
            if c[1]==1 and z==0:
                assert len(y)==D and all((mark*a-b)%q==0 for a,b in y)
            count += 1
    print("full fibres for two slopes",count)


if __name__ == "__main__":
    exponents()
    profiles()

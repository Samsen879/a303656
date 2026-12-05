#!/usr/bin/env python3
"""Frozen W3-N2a R1–R6 controls. Python 3.9+, standard library, no network.

Usage: python3 n2a_replay.py [all|r1|r2|r3|r4|r5]
Periodic residue counts are exact. No discovery search or top-prime construction.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, lcm, prod

EIGHTEEN = (
    (7,3,3,0),(11,5,5,3),(19,9,9,7),(31,15,3,2),
    (43,21,21,7),(71,35,5,1),(127,63,21,4),(211,105,35,22),
    (379,189,21,19),(631,315,35,15),(883,63,63,31),(1171,117,45,34),
    (5167,369,9,1),(7603,3801,21,16),(19531,3255,7,6),
    (23311,11655,315,274),(34651,693,315,314),(169831,9435,45,20))
NINE = ((11,5,5,0),(71,35,5,1),(7,3,3,0),(19,9,9,1),(5167,369,9,4),
        (163,81,27,7),(271,15,27,16),(1171,117,45,7),(169831,9435,45,43))
TEN = NINE + ((487,243,27,25),)


def value(p, a, b, c=(0, 0)):
    return (3**c[0] * pow(9, a, p) + 5**c[1] * pow(25, b, p)) % p


def check_orders(data):
    for p, h3, h5, *_ in data:
        assert p % 4 == 3 and p > 3
        assert all(p % d for d in range(2, int(p**0.5) + 1))
        for base, order in ((9, h3), (25, h5)):
            assert pow(base, order, p) == 1
            for d in range(2, order + 1):
                if order % d == 0:
                    assert pow(base, order // d, p) != 1


def rows_for(data, a, targets):
    period = lcm(*(h5 for _, _, h5, _ in data))
    return [b for b in range(period)
            if all(value(p, a, b) != targets[p] for p, *_ in data)]


def fixed_targets(data):
    return {p: value(p, 0, r) for p, _, _, r in data}


def r1():
    points19 = {(a,b) for a,b in product(range(9),repeat=2) if value(19,a,b)==2}
    assert len(points19) == 5
    assert len({(a%3,b%3) for a,b in points19}) == 4
    assert len(points19.intersection(product((0,7,8),(0,4,2)))) == 3
    assert sum(a%3==2 and b%3==2 for a,b in points19) == 2
    proj = {(a % 3, b) for a in range(15) for b in range(3)
            if value(31, a, b) == 2}
    assert proj == {(0,0),(0,1),(2,2)}
    assert {value(7, a, b) for a,b in proj} == {2,5,6}
    assert all(len({value(19, a+3*t, b) for t in range(3)}) == 3 for a,b in proj)
    top = dict(zip((11,31,71,211,331),(2,9,55,72,324)))
    for da, db, na, nb, low, signature in (
        (231,385,5,3,{7:5,43:7},lambda x,y: y == 0),
        (77,1155,15,1,{7:5,43:37},lambda x,y: x % 3 == 0)):
        for x, y in product(range(na),range(nb)):
            lo = any(value(p,da*x,db*y) == z for p,z in low.items())
            hi = sum(value(p,da*x,db*y) == z for p,z in top.items())
            assert (not lo) == signature(x,y)
            assert lo or hi == 1
        assert all(value(p,1,0) != z for p,z in {**top,**low}.items())
    print("R1: projected 31 gate",sorted(proj),"; both subgrids tile, native (1,0) escapes")


def r2():
    p, M = 31051, 23
    check_orders(((p,5175,27),(19,9,9),(151,25,75),(271,15,27)))
    g = pow(9,225,p)
    for step in (225,450):
        v = pow(25,step,p)
        factors = [(pow((1+v)*pow(g,j,p)-v,M,p)-1) % p for j in range(1,M)]
        assert prod(factors) % p == 8943
        print("R2: v, obstruction product",v,8943)
    def intercepts(b):
        return [j for j in range(M) if value(p,225*j,b) == 2]
    assert [intercepts(b) for b in (0,225,450)] == [[0],[],[]]
    assert all(intercepts(b) == [0] for b in (0,675,1350))
    assert all(value(q,0,0) != 10 for q in (19,151,271))
    print("R2: lower periods 225/225 and 225/675; fixed state check passed")


def r3():
    check_orders(EIGHTEEN)
    A, B = (lcm(*(row[i] for row in EIGHTEEN)) for i in (1,2))
    tail = sum((F(1,max(u,v)) for p,u,v,_ in EIGHTEEN if p not in (7,19,43,11)),F())
    sigma = (1-F(569,1323))*F(22,25)-tail
    assert (A,B) == (19554315445665,315)
    assert sigma == F(26090215879394,76044560066475) and sigma > F(1,3)
    z = fixed_targets(EIGHTEEN)
    assert rows_for(EIGHTEEN,0,z) == []
    z[23311] = 10
    assert rows_for(EIGHTEEN,0,z) == [274]
    assert rows_for(EIGHTEEN,1,z) == [b for b in range(315) if b%9]
    print("R3: periods",A,B,"tail",tail,"survivor fraction >=",sigma)
    print("R3: existential row counts >=",ceil(sigma*B),ceil(sigma*A),
          "; adverse rows at a=0,1 have 1 and 280 survivors")


def profiles(c):
    groups = []
    for p, period in ((7,3),(19,9),(43,21)):
        table = [[0]*9 for _ in range(p)]
        for a,b in product(range(period),repeat=2):
            table[value(p,a,b,c)][3*(a%3)+b%3] += 1
        by_profile = defaultdict(list)
        for z, counts in enumerate(table):
            by_profile[tuple(counts)].append(z)
        groups.append(by_profile)
    return groups


def core_counts(c):
    groups = profiles(c)
    lower = defaultdict(list)
    for small, middle, large in product(*groups):
        w = tuple((1-i)*(9-j)*(49-k) for i,j,k in zip(small,middle,large))
        lower[w].append((groups[0][small],groups[1][middle],groups[2][large]))
    triple_max = 3969 - min(map(sum,lower))
    if triple_max == 1701:
        best_triples = [z for w,blocks in lower.items() if sum(w)==3969-triple_max
                        for block in blocks for z in product(*block)]
        assert c == (1,0) and best_triples == [(0,0,0)]
    rows11 = [set() for _ in range(11)]
    for a,b in product(range(5),repeat=2):
        rows11[value(11,a,b,c)].add(a)
    gates31 = [{} for _ in range(31)]
    for a,b in product(range(15),range(3)):
        gate = gates31[value(31,a,b,c)]
        key = 3*(a%3)+b
        assert key not in gate
        gate[key] = a%5
    upper = defaultdict(list)
    for i,row in enumerate(rows11):
        for j,gate in enumerate(gates31):
            v = tuple(25-len(row)-(5-int(gate[k] in row) if k in gate else 0)
                      for k in range(9))
            upper[v].append((i,j))
    best = 99226
    winners = []
    for w in lower:
        for v in upper:
            uncovered = sum(a*b for a,b in zip(w,v))
            if uncovered < best:
                best, winners = uncovered, [(w,v)]
            elif uncovered == best:
                winners.append((w,v))
    labels = []
    if c == (1,0):
        for w,v in winners:
            for block in lower[w]:
                for (z7,z19,z43),(z11,z31) in product(product(*block),upper[v]):
                    labels.append((z7,z11,z19,z31,z43))
        assert labels == [(0,6,0,23,0)]
    return triple_max, 99225-best, labels


def r4():
    assert 3**6-1 == 2**3*7*13 and 5**6-1 == 2**3*3**2*7*31
    expected = ((1205,43790),(1673,52878),(1701,53739),(1398,48657))
    for c,scores in zip(product(range(2),repeat=2),expected):
        triple, five, labels = core_counts(c)
        assert (triple,five) == scores
        print("R4: class",c,"union numerators /3969 and /99225:",triple,five,labels)


def r5():
    check_orders(TEN)
    z = fixed_targets(TEN)
    assert z[487] == 61
    nine = rows_for(NINE,0,z)
    assert len(nine) == 28 and [b for b in nine if b%3 != 2] == [79]
    sharp = dict(z)
    sharp[1171], sharp[169831] = value(1171,0,2),value(169831,0,38)
    assert len(rows_for(NINE,0,sharp)) == 24
    B9 = lcm(*(h3 for _,h3,_,_ in NINE))
    B10 = lcm(*(h3 for _,h3,_,_ in TEN))
    D = B10//123
    assert (B9,B10,D) == (950453595,2851360785,23181795)
    assert [j for j in range(123) if value(5167,D*j,4)==z[5167]] == [0,41,82]
    assert [j for j in range(123) if value(487,D*j,25)==z[487]] == list(range(0,123,3))
    failed = []
    for j in range(123):
        survivors = rows_for(TEN,D*j,z)
        if len({b%3 for b in survivors}) < 2:
            failed.append(j)
    assert failed == [0]
    confined = rows_for(TEN,0,z)
    assert len(confined) == 27 and all(b%3==2 for b in confined)
    print("R5: nine counts 28 and 24; tenth leaves 27 in digit 2 on row 0")
    print("R5: all 123 rows for a*=0; failed j",failed,"; periods",B9,B10,"stride",D)


if __name__ == "__main__":
    tasks = {"r1":r1,"r2":r2,"r3":r3,"r4":r4,"r5":r5}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("round",nargs="?",default="all",choices=["all",*tasks])
    which = parser.parse_args().round
    for task in (tasks.values() if which == "all" else [tasks[which]]):
        task()

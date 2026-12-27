#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/information.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from trees import N, PRIMES, SIZES, SUP, examples, fk, raw


def gibbs():
    p, q, c = 23, 67, (0, 1)
    pts = list(product(range(11), repeat=2))
    lookup = {}
    for s in (p, q):
        lookup[s] = {v: z for z in range(s) for v in fk.fibre(s, c, z)}
        assert len(lookup[s]) == len(pts)
    A = Counter((lookup[p][x], lookup[q][x]) for x in pts)
    free = min(sum(n for (i, j), n in A.items() if i != z and j != w)
               for z in range(p) for w in range(q))
    mass = {(i, j): n*F(3, 4)**((i == 0)+(j == 0)) for (i, j), n in A.items()}
    Z = sum(mass.values()) / 121
    assert Z == F(1849,1936) and F(free, 121) <= Z
    for idx, s in enumerate((p, q)):
        vals = [sum(v for key, v in mass.items() if key[idx] == z)/(121*Z) for z in range(s)]
        assert vals[0] == max(vals) == F(3,43)
    print("Gibbs", Z, "largest marginal", F(3,43), "free", F(free,121), flush=True)


@lru_cache(None)
def packing(mask, hi):
    parts = [s & hi for j, s in enumerate(SUP) if (mask >> j & 1) and s & hi]
    pairs = 2*sum(bool(u & v) for u, v in combinations(parts, 2))
    poss = {0: 0}
    for s in parts:
        for used, k in list(poss.items()):
            if used & s == 0:
                poss[used | s] = max(poss.get(used | s, 0), k+1)
    return len(parts), pairs, max(poss.values())


@lru_cache(None)
def exp_upper(x):
    # With terms through x^24/24!, the omitted ratios after the next term
    # are bounded by x/26. All arithmetic is rational, 0 <= x <= 3.
    assert 0 <= x <= 3
    v = total = F(1)
    for j in range(1, 25):
        v = v*x/j
        total += v
    return total+v*x/25/(1-x/26)


def disjoint(masks):
    checks = 0
    for hi in range(1, 8):
        cells = defaultdict(Counter)
        for x, mask in masks.items():
            low = tuple(v for j, v in enumerate(x) if not (hi >> j & 1))
            cells[low][packing(mask, hi)] += 1
        k = max((s & hi).bit_count() for s in SUP)
        for hist in cells.values():
            checks += 1
            n = sum(hist.values())
            hits, pairs, matching = (F(sum(val*key[j] for key, val in hist.items()), n)
                                      for j in range(3))
            nothing = F(sum(val for key, val in hist.items() if key[2] == 0), n)
            tilt = sum(F(val, 2**key[2]) for key, val in hist.items())/n
            assert hits**2 <= matching*(hits+pairs)
            assert nothing*exp_upper(matching/k) <= 1
            assert tilt*exp_upper((1-F(1, 2**k))*matching/k) <= 1
    return checks


def batch(state, policy):
    remain = [i for i, d in enumerate(state) if d < 0]
    if len(remain) == 1:
        return remain
    if len(remain) == 3:
        return [[2], [1, 2], [0]][policy]
    if policy == 2 and state[0] % 3 == 0:
        return remain
    return [remain[sum(v for v in state if v >= 0) % 2]]


def tree(masks, policy, delta):
    @lru_cache(None)
    def node(state):
        K = batch(state, policy)
        prior = sum(1 << i for i, v in enumerate(state) if v >= 0)
        new = sum(1 << i for i in K)
        labs = sum(1 << j for j, s in enumerate(SUP)
                   if s & new and s & ~(prior | new) == 0)
        kids = []
        for val in product(*(range(SIZES[i]) for i in K)):
            arr = list(state)
            for i, v in zip(K, val):
                arr[i] = v
            kids.append(tuple(arr))
        fails = [bool(masks[tuple(max(0, t) for t in y)] & labs) for y in kids]
        alpha = F(sum(fails), len(kids))
        beta = max(F(0), (alpha-delta)/(1-delta))
        cost = alpha**2/(4*delta*(1-delta))
        values = [beta/alpha if f else (1-beta)/(1-alpha) for f in fails]
        assert beta <= cost and sum(values) == len(kids) and max(values) <= 2
        return new, labs, list(zip(kids, values)), cost, beta

    checks = 0
    for E in (1, 2, 3, 5, 6, 7):
        pick = sum(1 << j for j, s in enumerate(SUP) if s & ~E == 0)
        dim = prod(SIZES[i] for i in range(3) if E >> i & 1)
        def view(y, mask):
            return tuple(v for j, v in enumerate(y) if mask >> j & 1)
        C = F(sum((m & pick) == 0 for m in masks.values()), N*N)
        law = Counter()
        touched = s = bad = F(0)
        def walk(x, px, gx, ratio):
            nonlocal touched, s, bad
            assert px == gx*ratio
            if -1 not in x:
                law[view(x, E)] += gx
                if masks[x] & pick == 0:
                    s += px
                return
            new, labs, kids, cost, beta = node(x)
            if new & E:
                touched += px*cost
            if labs & pick:
                bad += px*beta
            m = len(kids)
            groups = Counter()
            count = Counter()
            for y, r in kids:
                key = view(y, new & E)
                groups[key] += r
                count[key] += 1
            for y, r in kids:
                key = view(y, new & E)
                a = groups[key]/count[key]
                g = r/a if a else F(1)
                assert a <= 2 and (a == 1 or new & E)
                walk(y, px*r/m, gx*g/m, ratio*a)
        walk((-1,)*3, F(1), F(1), F(1))
        assert len(law) == dim and set(law.values()) == {F(1, dim)}
        R = E.bit_count()
        assert s >= 1-bad and C*2**R >= s > 0
        # Round square root upwards, conservatively rounding the lower bound down.
        v = touched/(s*R)
        ceil = F(isqrt((v.numerator << 80)//v.denominator)+1, 2**40)
        assert ceil**2 >= v
        assert C >= s*(1-min(ceil, F(1,2)))**R
        checks += 1
    return checks


if __name__ == "__main__":
    gibbs()
    count = projections = 0
    for c, z in examples():
        masks, _, _ = raw(c, z)
        count += disjoint(masks)
        for policy in range(3):
            for delta in (F(1,4), F(1,2)):
                projections += tree(masks, policy, delta)
        print("done", c, count, projections, flush=True)
    print("packing tests", count, "projected laws", projections, "PASS")

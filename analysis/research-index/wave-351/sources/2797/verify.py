"""Independent finite controls for the compressed rank-two chart."""

from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import permutations,product
from math import gcd,isqrt

from quadratic_chart import (
    companion, det, dot, norm_cut_bands, pivot_points, progression_hits,
    quadratic_progressions,
)


def shift(label):
    c,d = label
    return 3**c+5**d


def roots_test():
    polynomials = ((1,0,-1),(2,0,-6),(12,18,-30),(5,10,-1),(5,-2,-8),
                   (1,2,1),(1,0,-49),(1,0,-25),(1,1,2),(3,2,-8),(7,-4,-8))
    moduli = (*range(1,151),2**12,3**6,5**5,7**4,13**3,17**2,41**2)
    for a,b,c in polynomials:
        for m in moduli:
            direct = [x for x in range(m) if (a*x*x+b*x+c) % m == 0]
            progressions = quadratic_progressions(a,b,c,m)
            assert all(m % stride == 0 for _,stride in progressions)
            assert sorted(progression_hits(((0,m-1),),progressions)) == direct
    print("Disjoint compressed roots match full residue counts for content, linear, "
          "ramified square and dyadic controls.")


def exact_norms(hi):
    table = defaultdict(list)
    for y in range(isqrt(hi)+1):
        for x in range(y+1):
            n = x*x+y*y
            if n <= hi:
                table[n].append((x,y))
    return table


def direct_points(labels,lo,hi):
    shifts = tuple(map(shift,labels))
    max_shift,min_shift = max(shifts),min(shifts)
    bound = hi.__floor__()-min_shift
    if bound < 0:
        return set()
    table = exact_norms(bound)
    return {(n,witnesses) for n in range(max(max_shift,lo.__floor__()+1),hi.__floor__()+1)
            for witnesses in product(*(table[n-s] for s in shifts))}


def absolute_differences(v,p,q):
    return (p[0]-v[0],p[1]-v[1]),(q[0]-v[0],q[1]-v[1])


def extract(direct,labels):
    ordered = sorted(labels,key=shift,reverse=True)
    indices = tuple(labels.index(label) for label in ordered)
    groups = defaultdict(set)
    for n, points in direct:
        v,p,q = (points[j] for j in indices)
        d1,d2 = absolute_differences(v,p,q)
        if det(d1,d2):
            g = gcd(*d1)
            w = d1[0]//g,d1[1]//g
            b = det(w,d2)
            groups[w,g].add((n,v,p,q,b))
    return groups


def native_cut_tests():
    X = F(107,4)
    cases = (((0,0),(0,1),(1,1)),((0,0),(1,1),(2,0)),
             ((1,1),(0,2),(1,2)),((1,1),(0,2),(3,0)))
    for labels in cases:
        shifts = tuple(sorted(map(shift,labels)))
        s,u,t = shifts
        windows = [(F(0),X),(X,2*X),(F(t-1),F(t)),(F(t),F(t))]
        for lo,hi in windows:
            direct = direct_points(labels,lo,hi)
            grouped = extract(direct,labels)
            actual = set()
            if hi.__floor__() >= t:
                T = isqrt(hi.__floor__()-s)
                for x,y in product(range(-T,T+1),repeat=2):
                    if gcd(x,y) != 1:
                        continue
                    w = (x,y)
                    for g in range(1,min(T//max(abs(x),abs(y)),t-u)+1):
                        if (t-u) % g:
                            continue
                        B = T*(abs(x)+abs(y))
                        points = set(pivot_points(shifts,lo,hi,w,g,range(-B,0)))
                        points.update(pivot_points(shifts,lo,hi,w,g,range(1,B+1)))
                        assert points == grouped.get((w,g),set())
                        actual.update(points)
            assert actual == set().union(*grouped.values())
            for ordered in permutations(labels):
                remapped = {(n,tuple(dict(zip(sorted(labels,key=shift,reverse=True),(v,p,q)))[lab]
                                       for lab in ordered)) for n,v,p,q,_ in actual}
                independent = set().union(*extract(direct_points(ordered,lo,hi),ordered).values())
                assert actual == independent
                assert remapped <= direct_points(ordered,lo,hi)
            print(f"Native shifts {shifts}, cut ({lo},{hi}], rank-two triples {len(actual)}.")


def benchmark():
    shifts = (2,26,28)
    labels = ((0,0),(0,2),(1,2))
    lo,hi = F(20001,4),F(20001,2)
    w,g = (-1,1),1
    bs = tuple(b for b in range(-100,101) if 16 <= abs(b) <= 100)
    stats = Counter()
    found = set(pivot_points(shifts,lo,hi,w,g,bs,stats))
    groups = extract(direct_points(labels,lo,hi),labels)
    expected = {v for v in groups[w,g] if v[-1] in bs}
    assert found == expected and found
    assert stats["root candidates"]*8 < stats["band integers"]
    print(f"Native fixed pivot {w}, g={g}, 16<=|b|<=100, cut ({lo},{hi}]:")
    print(f"{stats['band integers']} band integers, {stats['root candidates']} "
          f"modular candidates, {len(found)} canonical triples.")
    A,u,h2 = 2,0,26
    C = dot(w,companion(w))
    for b in bs:
        bands = norm_cut_bands(A,C,u,h2,b,max(0,lo.__floor__()-28+1),hi.__floor__()-28)
        roots = quadratic_progressions(A,0,-h2,abs(b))
        if bands and roots and not list(progression_hits(bands,roots)):
            print(f"Native full-period root obstruction at b={b}: intervals {bands}, "
                  f"root progressions {roots}, zero hits.")
            break
    else:
        raise AssertionError("missing translated-interval obstruction")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact controls execute.")
    roots_test()
    native_cut_tests()
    benchmark()

"""Exact brute controls for clipped shell unions and signed block projection."""
from collections import Counter
from random import Random
from replay import restricted, union_sources

rng = Random(303656)
tallies = Counter()
for i in range(640):
    lo = -rng.randrange(1, 35)
    hi = rng.randrange(0, 40)
    ds = [(0, 3, 0, 6), (0, 5, 0, 15), (0, 2, 2, 6)] if i < 64 else []
    for j in range(rng.randrange(2, 9)):
        m = rng.randrange(1, 12)
        a = rng.randrange(m)
        child = m*rng.randrange(2, 6)
        ds.append((a, m, a+m*rng.randrange(child//m), child))
    sources = [(j, 3, [(a,m,1),(b,n,-1)])
               for j,(a,m,b,n) in enumerate(ds)]
    raw, _, _ = union_sources(sources, lo, hi)
    filter_specs = [(8, 4), (9, 3), (5,5)]
    filters = []
    sets = []
    for n,m in filter_specs:
        a = rng.randrange(m)
        b = a+m*rng.randrange(n//m) if n>m else None
        atoms = [(a,m,1)] + ([(b,n,-1)] if b is not None else [])
        filters.append((n,1,atoms,None))
        sets.append((a,m,b,n))
    brute = 0
    for k in range(lo,hi+1):
        s = sum(k%m==a and k%n!=b for a,m,b,n in ds)
        assert sum(c for (a,m),c in raw.items() if k%m==a) == int(s!=0)
        brute += bool(s) and all(k%m!=a or (b is not None and k%n==b)
                                 for a,m,b,n in sets)
        if s >= 3: tallies['triple_overlap_points'] += 1
        if s and k in (lo,hi): tallies['covered_endpoints'] += 1
    actual,_ = restricted(filters,lo,hi,raw)
    assert actual == brute
    tallies['cases'] += 1
assert tallies['triple_overlap_points'] and tallies['covered_endpoints']
print(dict(sorted(tallies.items())))

#!/usr/bin/env python3
from heapq import heapify, heappop, heappush
from math import prod

def boundary_changes(rows, shared, L, U, sign, span):
    den = prod(p+1 for p in rows)
    origins = (L-1, U) if sign == 1 else (L, U+1)
    data = [(p, T, A, set(J) if p in shared else None)
            for p, (T, A, J) in rows.items()]
    heap = []
    for side, origin in enumerate(origins):
        for i, (_, T, A, _) in enumerate(data):
            for a in A:
                distance = 1 + (sign*(a-origin)-1) % T
                if distance <= span:
                    heap.append((distance, side, i))
    heapify(heap)

    while heap:
        distance = heap[0][0]
        num = [den, den]
        while heap and heap[0][0] == distance:
            _, side, i = heappop(heap)
            p, T, _, lifts = data[i]
            k = origins[side] + sign*distance
            factor = 1 if lifts is None else p*(k % (p*T) in lifts)
            num[side] = num[side]//(p+1)*factor
            if distance+T <= span:
                heappush(heap, (distance+T, side, i))
        yield sign*distance, sign*(num[1]-num[0])

# Accumulate the yielded integers from zero in each direction.
# With delta the scaled prefix sum, G(h) = G(0) + Fraction(delta, den).

from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from runpy import run_path

def main():
    p = ArgumentParser()
    p.add_argument("source1434", type=Path)
    p.add_argument("source3074", type=Path)
    p.add_argument("--verify-crt", action="store_true")
    a = p.parse_args()
    assert sha256(a.source3074.read_bytes()).hexdigest() == "f605a9efebfbeb784f54cfe3014c35cdfb21bc86fb1ca04282e95f7d1e692f41"
    prior = run_path(str(a.source3074))
    blocks, density, factors = prior["read_components"](a.source1434.resolve())
    full = prior["window_mean"]
    L,U = -332904757,333015868
    width = U-L+1
    central = full(blocks,L,U)
    assert sha256(str(central).encode()).hexdigest() == prior["EXPECTED"]
    g0 = width * (central-density)
    shared = {839, 25799}
    rows = {}
    for p, table in factors.items():
        minus = [(r,m) for r,m,c in table if c < 0]
        T = minus[0][1]
        A = [r for r,m in minus]
        lifts = [r for r,m,c in table if c > 0 and m != 1]
        assert all(m == T for r,m in minus) and len(A)==len(set(A))
        assert (len(lifts) == len(A) if p in shared else not lifts)
        if p in shared:
            assert set(t%T for t in lifts) == set(A)
        rows[p] = T,A,lifts
    assert len(rows) == 103 and sum(len(r[1]) for r in rows.values()) == 221
    den = prod(p+1 for p in rows)
    targets = {-2269919,-2269918,-2269917,3309353,10000000}
    got = {}
    lo,hi = 0,0
    locations = [0,0]
    counts = {}
    for sign,span in [(-1,2269919),(1,10000000)]:
        y,prev,n = 0,0,0
        for h,c in boundary_changes(rows,shared,L,U,sign,span):
            n += 1
            for b in targets:
                if prev < b*sign < h*sign:
                    got[b] = y
            y += c
            if h in targets:
                got[h] = y
            if h != -2269919:
                if y < lo:
                    lo, locations[0] = y,h
                if y > hi:
                    hi, locations[1] = y,h
            prev = h*sign
        for b in targets:
            if prev < b*sign <= span:
                got[b] = y
        counts[sign] = n
    assert counts == {-1:511632,1:2253430}, counts
    assert lo == got[3309353] and hi == got[-2269918] == got[-2269917]
    assert locations[0]==3309353
    exact = {h:g0+Fraction(delta,den) for h,delta in got.items()}
    assert g0+Fraction(hi,den) < 0 < exact[-2269919]
    bounds = {-2269919:912148020791942,-2269918:-87785929009907,3309353:-240935120817935219,10000000:-163954823555492030}
    for h,q in bounds.items():
        g = exact[h]
        assert g.numerator*10**15//g.denominator == q
        if a.verify_crt:
            assert width * (full(blocks,L+h,U+h)-density)==g
        print(h,L+h,U+h,q)
    assert exact[-2269919]-exact[-2269918]==Fraction(15139,15140)
    def row_at(k):
        return [(p,sum(c for r,m,c in f if k%m==r)) for p,f in factors.items()
                if sum(c for r,m,c in f if k%m==r)!=1]
    assert row_at(-335174676)==[]
    assert row_at(330745950)==[(15139,Fraction(1,15140))]
    print("All signed shift extrema and exact left reversal verified.")
    if a.verify_crt:
        print("Four independent direct CRT window checks passed.")

if __name__ == "__main__":
    main()

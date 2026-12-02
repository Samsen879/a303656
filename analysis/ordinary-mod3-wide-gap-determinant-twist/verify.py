#!/usr/bin/env python3
"""Exact finite controls for the wide-gap mod-3 determinant reduction."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor, gcd, isqrt


P = 3


def shift(label):
    c, d = label
    return 3**c + 5**d


def points(bound, canonical):
    radius = isqrt(bound)
    by_norm = [[] for _ in range(bound+1)]
    if canonical:
        candidates = ((a,b) for b in range(radius+1) for a in range(b+1))
    else:
        candidates = product(range(-radius,radius+1),repeat=2)
    for a,b in candidates:
        n = a*a+b*b
        if n <= bound:
            by_norm[n].append((a,b))
    return by_norm


def matrix_of(left,right):
    x,y = left
    u,v = right
    dx,dy = x-u,y-v
    sx,sy = x+u,y+v
    assert all(z % 2 for z in (dx,dy,sx,sy))
    return (dx+dy)//2,(dx-dy)//2,(sy-sx)//2,(sx+sy)//2


def matrix_norm(matrix):
    return sum(v*v for v in matrix)


def brute_matrices(bound,half_gap):
    radius = isqrt(bound)
    values = range(-radius,radius+1)
    for a,b,c in product(values,repeat=3):
        numerator = half_gap+b*c
        if a:
            d,remainder = divmod(numerator,a)
            candidates = (d,) if not remainder else ()
        else:
            candidates = values if not numerator else ()
        for d in candidates:
            M = a,b,c,d
            if matrix_norm(M) <= bound and tuple(z%2 for z in M) in (
                (1,0,0,1),(0,1,1,0),
            ):
                yield M


def lifted_pivots(bound,half_gap,local):
    a0,b0,c0,d0 = local
    assert (a0*d0-b0*c0-half_gap)%P == 0
    first = 1+(a0-1)%P
    for a in range(first,isqrt(bound)+1,P):
        for g in range(1,half_gap+1):
            if a%g or half_gap%g:
                continue
            A,h = a//g,half_gap//g
            if A == 1:
                # Then b=0 and d=h, with a,d odd and c even.
                if h < a:
                    for c in range(1-a,a,2):
                        M = a,0,c,h
                        if tuple(z%P for z in M)==local and matrix_norm(M)<=bound:
                            yield M,(g,False)
                continue
            step = 2 if A%2 else 1
            q = A if A%2 else 2*A
            r0 = b0*pow(g*step,-1,P)%P
            s0 = c0*pow(step,-1,P)%P

            # If P divides A, the new modulus enforces the fourth entry.
            Q = q if A%P else P*q
            target = -h
            if A%P == 0:
                parity_adjusted = d0 if A%2 or d0%2==0 else d0+P
                target = A*parity_adjusted-h
            multiplier = target*pow(step**2,-1,Q)%Q

            r_cap,s_cap = (A-1)//step,(a-1)//step
            for r in range(-r_cap+(r0+r_cap)%P,r_cap+1,P):
                if gcd(r,Q)!=1:
                    continue
                residue = multiplier*pow(r,-1,Q)%Q
                stride = Q
                if A%P:
                    residue = s0+P*((residue-s0)*pow(P,-1,Q)%Q)
                    stride *= P
                else:
                    assert residue%P == s0
                for w in range(-s_cap+(residue+s_cap)%stride,s_cap+1,stride):
                    b,c = g*step*r,step*w
                    d,remainder = divmod(half_gap+b*c,a)
                    M = a,b,c,d
                    assert not remainder and gcd(a,b)==g
                    assert tuple(z%P for z in M)==local
                    if abs(d)<a and matrix_norm(M)<=bound:
                        yield M,(g,A%P==0)


def local_density(half_gap,s):
    counts = [0]*P
    for M in product(range(P),repeat=4):
        a,b,c,d = M
        if (a*d-b*c-half_gap)%P == 0:
            residue = (s+half_gap+pow(2,-1,P)*matrix_norm(M))%P
            counts[residue] += 1
    norm_counts = Counter((x*x+y*y)%P for x,y in product(range(P),repeat=2))
    assert counts == [norm_counts[(j-s)%P]*norm_counts[(j-s-2*half_gap)%P] for j in range(P)]
    return counts


def compare(x,left_label,right_label):
    s,t = shift(left_label),shift(right_label)
    H,remainder = divmod(t-s,2)
    assert x>=t and not remainder and H%2 and H%P
    upper = floor(x)
    bound = floor(2*(x-s-H))
    signed = points(upper-s,False)
    canonical = points(upper-s,True)
    canon_counts = [0]*P
    signed_counts = [0]*P
    from_vectors = set()
    for n in range(t,upper+1):
        canon_counts[n%P] += len(canonical[n-s])*len(canonical[n-t])
        for u,v in product(signed[n-s],signed[n-t]):
            M = matrix_of(u,v)
            assert matrix_norm(M) == 2*(n-s-H)
            from_vectors.add(M)
            signed_counts[n%P] += 1
    assert len(from_vectors) == sum(signed_counts)
    matrices = set(brute_matrices(bound,H))
    assert from_vectors == matrices

    normalized = {M for M in matrices if M[0]>0 and max(map(abs,M[1:]))<M[0]}
    tied = {M for M in matrices if list(map(abs,M)).count(max(map(abs,M)))>1}
    replay = set()
    branch = set()
    for local in product(range(P),repeat=4):
        a,b,c,d = local
        if (a*d-b*c-H)%P==0:
            for M,tag in lifted_pivots(bound,H,local):
                assert M not in replay
                replay.add(M)
                branch.add(tag)
    assert replay == normalized
    for j in range(P):
        level = 2*(j-s-H)%P
        exceptional = sum(matrix_norm(M)%P==level for M in tied)
        pivot_count = sum(matrix_norm(M)%P==level for M in normalized)
        assert signed_counts[j] == 8*pivot_count+exceptional

    density = local_density(H,s)
    assert sum(density)==24 and sorted(density)==[4,4,16]
    print(f"X={x} labels={left_label},{right_label} shifts={s},{t} "
          f"canonical={canon_counts} signed={signed_counts} local={density} ties={len(tied)}")
    return canon_counts,branch


def physical_control():
    x = F(123,4)
    s,t,H = 26,28,1
    lo,hi = floor(x),floor(2*x)
    signed = points(hi-s,False)
    r = [len(bucket) for bucket in points(hi-s,True)]
    direct = [0]*P
    canonical = [0]*P
    for n in range(lo+1,hi+1):
        direct[n%P] += len(signed[n-s])*len(signed[n-t])
        canonical[n%P] += r[n-s]*r[n-t]
    by_matrices = [0]*P
    lower_norm = floor(2*(x-s-H))
    for M in brute_matrices(floor(2*(2*x-s-H)),H):
        z = matrix_norm(M)
        assert z%2 == 0
        if z > lower_norm:
            by_matrices[(s+H+z//2)%P] += 1
    assert by_matrices == direct
    labels = [(c,d) for c,d in product(range(4),range(3)) if shift((c,d)) == t]
    assert labels == [(1,2),(3,0)]
    repeated = [sum(r[n-s]*sum(r[n-shift(label)] for label in labels)
                    for n in range(lo+1,hi+1) if n%P == j) for j in range(P)]
    assert repeated == [2*n for n in canonical]
    print(f"physical window=({lo},{hi}] signed={direct} two-copy canonical={repeated}")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute")
    assert compare(F(4),(0,0),(1,0))[0] == [0,1,0]
    first = compare(F(100),(0,0),(1,0))[0]
    translated = compare(F(102),(1,0),(0,1))[0]
    assert translated == [first[(j-2)%P] for j in range(P)]
    assert {(1,False),(1,True),(5,False),(5,True)} <= compare(F(500),(1,0),(2,1))[1]

    # Both original labels at shift 28 remain separate ordered pairs.
    t1,t2 = (1,2),(3,0)
    assert t1 != t2 and shift(t1) == shift(t2) == 28
    first = compare(F(170,4),(0,2),t1)[0]
    second = compare(F(170,4),(0,2),t2)[0]
    assert first == second and sum(first) > 0
    print(f"two-copy canonical counts={[a+b for a,b in zip(first,second)]}")

    physical_control()

    # The former a>H cutoff would discard every matrix in this native example.
    assert shift((2,3))-shift((1,0))==130 and isqrt(2*(160-4-65))<65
    assert sum(compare(F(160),(1,0),(2,3))[0])>0

    # A tie can occur above sqrt(H), and a>=sqrt(H) need not make d smaller.
    tie = (7,6,6,7)
    assert shift(t1)-shift((0,0))==26
    assert tie in set(brute_matrices(170,13)) and 7*7>13
    assert (13,False) in compare(F(180),(0,0),t1)[1]  # Here g=13 forces A=1.
    overlarge_d = (7,6,6,11)
    assert shift((4,1))-shift((1,0))==82
    assert overlarge_d in set(brute_matrices(242,41))
    a,b,c,d = overlarge_d
    x,y,z = F(b,a),F(c,a),F(41,a*a)
    assert a*a>41 and abs(b)<a and abs(c)<a and d>a and x*y+z>1
    assert a*a*(1+x*x+y*y+(x*y+z)**2)==matrix_norm(overlarge_d)
    print("PASS wide-gap, diagonal tie, overlarge fourth entry, both lifted branches, endpoints and labels")


if __name__ == "__main__":
    main()

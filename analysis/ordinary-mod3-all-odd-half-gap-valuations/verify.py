#!/usr/bin/env python3
"""Exact finite controls for the odd-H mod-3 determinant case v3(H)>=2."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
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
    assert (a0*d0-b0*c0)%P == 0
    for a in range(1+(a0-1)%P,isqrt(bound)+1,P):
        for g in range(1,half_gap+1):
            if a%g or half_gap%g:
                continue
            A,h = a//g,half_gap//g
            if A == 1:
                # b=0, a=g and d=h, with a,d odd and c even.
                if h < a:
                    for c in range(1-a,a,2):
                        M = a,0,c,h
                        if tuple(z%P for z in M)==local and matrix_norm(M)<=bound:
                            yield M,(g,"A=1",not any(local))
                continue
            step = 2 if A%2 else 1
            q = A if A%2 else 2*A
            Q = q if A%P else P*q
            target = -h
            if A%P == 0:
                parity_adjusted = d0 if A%2 or d0%2==0 else d0+P
                target = A*parity_adjusted-h
            multiplier = target*pow(step**2,-1,Q)%Q
            assert gcd(multiplier,Q) <= P*gcd(A,h)
            r_cap,s_cap = (A-1)//step,(a-1)//step
            s0 = c0*pow(step,-1,P)%P
            for B0 in range(P):
                if (g*B0-b0)%P or (A*d0-B0*c0-h)%P or not (A%P or B0):
                    continue
                r0 = B0*pow(step,-1,P)%P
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
                        assert (multiplier%P==0) == (h%P==0)
                    for w in range(-s_cap+(residue+s_cap)%stride,s_cap+1,stride):
                        b,c = g*step*r,step*w
                        d,remainder = divmod(half_gap+b*c,a)
                        M = a,b,c,d
                        assert not remainder and gcd(a,b)==g
                        assert tuple(z%P for z in M)==local
                        if abs(d)<a and matrix_norm(M)<=bound:
                            yield M,(g,"3|A" if A%P==0 else "3∤A",not any(local))


def valuation3(n):
    assert n>0
    e=0
    while n%3==0:
        n//=3
        e+=1
    return e,n


def sigma_reciprocal(n):
    return sum(F(1,g) for g in range(1,n+1) if n%g==0)


@lru_cache(maxsize=None)
def local_density(half_gap,s):
    exponent,unit = valuation3(half_gap)
    assert exponent>=2
    modulus = P**(exponent+1)
    lower = modulus//P
    counts = Counter()

    # An independent exact lift count via the affine determinant equation.
    # For prescribed c,d mod 3, the reduced linear map in their lifts has
    # image the multiples of gcd(a,b,lower), with fibers of size lower*gcd.
    for a,b in product(range(modulus),repeat=2):
        divisor = gcd(a,b,lower)
        for c,d in product(range(P),repeat=2):
            numerator = half_gap-a*d+b*c
            if numerator%(P*divisor)==0:
                counts[a%P,b%P,c,d] += lower*divisor

    assert len(counts)==33
    zero = counts[0,0,0,0]
    assert set(count for M,count in counts.items() if any(M)) == {P**(3*exponent)}
    assert all((a*d-b*c)%P==0 for a,b,c,d in counts)
    by_class = [0]*P
    for M,n in counts.items():
        j = (s+half_gap+pow(2,-1,P)*matrix_norm(M))%P
        by_class[j] += n
    assert by_class[s%P]==zero
    assert all(by_class[j]==16*P**(3*exponent) for j in range(P) if j!=s%P)

    total = sum(by_class)
    total_coefficient = sigma_reciprocal(half_gap)/16
    common_coefficient = sigma_reciprocal(half_gap//9)/144
    survivor_coefficient = sigma_reciprocal(unit)/24
    assert common_coefficient + 2*survivor_coefficient == total_coefficient
    assert [F(n,total) for n in by_class] == [
        (common_coefficient if j==s%P else survivor_coefficient)/total_coefficient
        for j in range(P)
    ]
    # Verify the individual class weights from the three gcd strata.
    middle = sum(F(1,P**i) for i in range(1,exponent))
    assert (P-1)*middle + P*F(1,P**exponent) == 1
    assert sigma_reciprocal(unit)*middle/P == sigma_reciprocal(half_gap//9)/9
    return tuple(by_class)


def compare(x,left_label,right_label):
    s,t = shift(left_label),shift(right_label)
    H,remainder = divmod(t-s,2)
    assert x>=t and not remainder and H%2 and H%9==0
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
    scaled = sum(len(canonical[k+(t-s)//9])*len(canonical[k])
                 for k in range((upper-t)//9+1))
    assert canon_counts[s%P]==scaled
    print(f"X={x} labels={left_label},{right_label} shifts={s},{t} "
          f"canonical={canon_counts} signed={signed_counts} local={density} ties={len(tied)}")
    return canon_counts,branch


def physical_control(x,left,right):
    lo,hi = floor(x),floor(2*x)
    left_shifts = [shift(label) for label in left]
    right_shifts = [shift(label) for label in right]
    s,t = left_shifts[0],right_shifts[0]
    H = (t-s)//2
    assert set(left_shifts)=={s} and set(right_shifts)=={t} and H%9==0
    assert H in (9,27) and sorted((left,right),key=len)[1]==[(1,2),(3,0)]
    bound = hi-s
    canonical = points(bound,True)
    signed = points(bound,False)

    def r(k):
        return len(canonical[k]) if k>=0 else 0

    assert all(r(9*k)==r(k) for k in range(bound//9+1))
    count = [0]*P
    signed_count = [0]*P
    for n in range(max(t,lo+1),hi+1):
        count[n%P] += sum(r(n-a)*r(n-b) for a,b in product(left_shifts,right_shifts))
        signed_count[n%P] += len(signed[n-s])*len(signed[n-t])

    lower = floor((x-t)/9)
    upper = floor((2*x-t)/9)
    inert = sum(r(k)*r(k+(t-s)//9) for k in range(lower+1,upper+1))
    mult = len(left)*len(right)
    assert count[s%P]==mult*inert
    by_matrix = [0]*P
    lower_norm = floor(2*(x-s-H))
    for M in brute_matrices(floor(2*(2*x-s-H)),H):
        q = matrix_norm(M)
        assert q%2 == 0
        if q > lower_norm:
            by_matrix[(s+H+q//2)%P] += 1
    assert by_matrix==signed_count
    print(f"H={H} integer window=({lo},{hi}] reduced k-window=({lower},{upper}] "
          f"signed={signed_count} two-copy canonical={count} common={mult*inert}")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute")
    both = [(1,2),(3,0)]
    assert all(shift(label)==28 for label in both)
    counts9 = local_density(9,10)
    counts27 = local_density(27,28)
    assert counts9==(11664,1944,11664)
    assert counts27==(314928,69984,314928)
    assert F(counts9[1],sum(counts9))==F(1,13)
    assert F(counts27[1],sum(counts27))==F(1,10)
    print(f"H=9 modulus 27 exact matrix counts={counts9}")
    print(f"H=27 modulus 81 exact matrix counts={counts27}")

    assert compare(F(28),(2,0),both[0])[0]==[0,1,0]
    assert compare(F(82),both[0],(4,0))[0]==[0,0,0]
    a,branches9=compare(F(160),(2,0),both[0])
    b,_=compare(F(160),(2,0),both[1])
    assert a==b and a[1]>0
    assert {(3,"3|A",True),(3,"3∤A",True),(9,"A=1",False)} <= branches9
    a,branches27=compare(F(500),both[0],(4,0))
    b,_=compare(F(500),both[1],(4,0))
    assert a==b and a[1]>0
    assert {(3,"3|A",True),(9,"A=1",True),(27,"A=1",False)} <= branches27

    physical_control(F(107,4),[(2,0)],both)
    physical_control(F(341,4),both,[(4,0)])
    print("PASS intermediate zero pivots, terminal rank-one pivots, inert scaling, endpoints and labels")


if __name__ == "__main__":
    main()

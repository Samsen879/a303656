"""Finite independent checks for the common-base rank-two projection."""

from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import permutations,product
from math import gcd,isqrt

from base_projection import (
    companion, det, dot, large_sector, norm_row, norm_rows, pivot_points,
    projection_ordinates, unproject,
)


def shift(label):
    c,d = label
    return 3**c+5**d


def independent_rows(bound):
    out = defaultdict(list)
    r = isqrt(bound)
    for x,y in product(range(r+1),repeat=2):
        if x<=y and x*x+y*y<=bound:
            out[x*x+y*y].append((x,y))
    return out


def direct(labels,L,U):
    values = tuple(map(shift,labels))
    s,t = min(values),max(values)
    bound = U.__floor__()-s
    if bound < 0:
        return set()
    rows = independent_rows(bound)
    return {(n,points) for n in range(max(t,L.__floor__()+1),U.__floor__()+1)
            for points in product(*(rows[n-v] for v in values))}


def extract(direct_set,labels,min_A=1,min_b=1):
    ordered = sorted(labels,key=shift,reverse=True)
    idx = tuple(labels.index(label) for label in ordered)
    out = set()
    for n,points in direct_set:
        V,U1,U2 = (points[j] for j in idx)
        d1 = U1[0]-V[0],U1[1]-V[1]
        d2 = U2[0]-V[0],U2[1]-V[1]
        g = gcd(*d1)
        assert g
        w = d1[0]//g,d1[1]//g
        b = det(w,d2)
        if dot(w,w)>=min_A and abs(b)>=min_b:
            out.add((n,V,U1,U2,w,g,b))
    return out


def congruence_controls():
    for w in ((1,0),(0,-1),(5,3),(-3,5),(1,8),(-4,7)):
        A = dot(w,w)
        first_q = companion(w)
        for j in (-3,0,2):
            q = first_q[0]+j*w[0],first_q[1]+j*w[1]
            C = dot(w,q)
            assert (C*C+1)%A==0
            for x,y in product(range(-20,21),repeat=2):
                candidate = unproject(w,q,x,y)
                assert (candidate is not None) == ((x-C*y)%A==0)
                if candidate is not None:
                    assert (dot(w,candidate),det(w,candidate))==(x,y)
            for u in range(-7,8):
                low,high = 2,12
                found = list(projection_ordinates(A,C,u,low,high))
                brute = [y for y in range(-isqrt(A*high),isqrt(A*high)+1)
                         if (y+C*u)%A==0 and A*low<=u*u+y*y<=A*high]
                assert found == brute
    for low,high in ((0,0),(2,26),(101,130),(80,79)):
        rows = norm_rows(low,high)
        expected = {k:set(v) for k,v in independent_rows(high).items() if low<=k<=high}
        assert {low+j:set(row) for j,row in enumerate(rows) if row} == expected
        assert all(set(norm_row(k))==expected.get(k,set()) for k in range(low,high+1))
    print("Projection congruences, companion changes, and exact norm interval tables matched.")


def native_windows():
    cases = ((((0,0),(0,1),(1,1)),F(107,4)),
             (((1,1),(0,2),(1,2)),F(107,4)),
             (((1,1),(0,2),(3,0)),F(107,4)),
             (((0,0),(1,2),(4,1)),F(409,4)),
             (((0,0),(3,0),(4,1)),F(409,4)))
    for labels,X in cases:
        shifts = tuple(sorted(map(shift,labels)))
        s,u,t = shifts
        for lo,hi in ((F(0),X),(X,2*X),(F(t-1),F(t)),(F(t),F(t))):
            # The fractions restrict to a genuine large-pivot and large-b sector.
            # At the endpoint the additional full-sector check also keeps small atoms.
            T2 = max(1,hi.__floor__()-s)
            bounds = (max(1,(T2+3)//4),max(1,(T2+15)//16))
            actual = set(large_sector(shifts,lo,hi,*bounds))
            full = set(large_sector(shifts,lo,hi,1,1))
            for ordered in permutations(labels):
                exact = direct(ordered,lo,hi)
                assert actual==extract(exact,ordered,*bounds)
                assert full==extract(exact,ordered)
                by_label = sorted(labels,key=shift,reverse=True)
                for n,V,U1,U2,_,_,_ in actual:
                    mapping = dict(zip(by_label,(V,U1,U2)))
                    assert (n,tuple(mapping[x] for x in ordered)) in exact
            print(f"{labels}, cut ({lo},{hi}]: large sector {len(actual)}, rank two {len(full)}.")


def projected_circle_control():
    # Both original labels of 28 supply the same numerical pivot, separately.
    shifts = (2,28,86)
    lo,hi = F(101),F(102)
    w,g,q = (5,3),1,(3,2)
    target = (102,(0,4),(5,7),(0,10),30)
    counts = Counter()
    result = set(pivot_points(shifts,lo,hi,w,g,q=q,stats=counts))
    assert target in result
    assert result==set(pivot_points(shifts,lo,hi,w,g,q=(q[0]-3*w[0],q[1]-3*w[1])))
    assert counts["base ordinates"]==1 and counts["third norm candidates"]==2

    A,C,N = 34,21,3400
    r = isqrt(N)
    circle = [(x,y) for x,y in product(range(-r,r+1),repeat=2) if x*x+y*y==N]
    lattice = [(x,y) for x,y in circle if (x-C*y)%A==0]
    assert len(circle)==24 and len(lattice)==12
    assert (30,50) in lattice and (30,-50) in circle and (30,-50) not in lattice
    assert unproject(w,q,30,50)==(0,10) and unproject(w,q,30,-50) is None
    rho,u,b,a = 20,12,30,-18
    eta = A*a+b*C
    assert (eta+u,b+rho)==(30,50)
    assert eta*eta+b*b==A*dot((0,6),(0,6))
    assert 84-dot((0,6),(0,6))-2*a*u==2*b*dot((0,4),q)
    print("Native shifts 2,28,86 at n=102: one base ordinate, two third-norm candidates.")
    print("Projected norm 3400: 24 signed circle points, 12 in the pivot lattice; "
          "(30,-50) fails the fixed congruence.")
    print(f"Explicit large pivot A={A}, rho={rho}, b={b}, T^2=100.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    congruence_controls()
    native_windows()
    projected_circle_control()

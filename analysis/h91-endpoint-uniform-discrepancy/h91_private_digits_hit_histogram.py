#!/usr/bin/env python3
"""Private-digit projection and exact hit histograms for the same six H91 rows.

The input is a finite family of signed congruence rows, each a pass
indicator. Factor the complete period M into prime-power coordinates.
For a prime l let A>=B be its two largest reader exponents, counting
ties and padding with 0. Keep only l^B shared digits. If A>B, exactly
one row reads above B; assign it the l^(A-B) high-digit completions.
At fixed shared residues, all private blocks of different rows are
disjoint integration variables. A term c*[t=a mod m] restricts the
shared part mod l^min(v_l(m),B). If this row owns the high digits it
also gains the factor l^(A-max(v_l(m),B)). Multiply those completion
counts over the owned coordinates. Merge equal projected terms.
CRT then gives the original count exactly, over the same full M.

For the six native rows the incidence edges are certified in SCOPES.
Removing the degree-one coordinate vertices leaves two stars, on
10079 and 197. The only nontrivial shared powers are 10079^1 and
197^1, for every positive odd cap. The original higher 10079 digits
are owned by the 10079 row. The remaining 10079 tests are exactly
7390,1279,3013,5656; the remaining 197 tests are 88,166,90,164,149.
Thus the two stars have 5 and 6 states and the 1523 row is scalar.
Adding back the coordinate leaves to the two stars and scalar row
gives a width-one incidence tree decomposition: root each component,
use one two-vertex bag per edge, and attach each edge bag to the bag
of its parent edge (with an optional singleton bag at the root).

In a shared atom, for each row with P private completions and S
passing completions use S+(P-S)*x, then multiply and sum with atom
cardinalities. Convolve the disjoint component polynomials. The
coefficient of x^j is the exact integer number of t mod M with j odd
hits at the prescribed caps. For these stars after projection the
working state (excluding the input) uses 15 merged terms, 11 atom
states and O(number of rows) polynomial coefficients. Only one
atom's product is live at a time. This state count is independent of
cap, while integer bit lengths can grow with log M.

For an independent check write u,v,w,a,b,c for the individual finite
hit proportions, g=2/5039, y=x-1. The expected normalized polynomial
is (1+(u+v)*y+g*v*y^2)*(1+w*y)*(1+(a+b+c)*y). The first quadratic
comes from the already audited directed lift dependence at 10079,
the last factor from the disjoint tame projections at 197. Its degree
is four. A native exact-four-hit CRT point is verified below.

This is a finite complete-period count on the literal E+St. The
method does not count an arbitrarily clipped interval or any
all-prime survival event.
"""
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path


DATA = ((10079,5039,(3043,3975)),(161263,10079,(3013,5656)),
        (1523,761,(92,341)),(3547,197,(88,166)),(13003,197,(90,164)),
        (66587,13*197,(1725,)))
SCOPES = ((5039,10079),(10079,161263),(761,1523),(197,3547),
          (197,13003),(13,197,66587))


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def private_projection(rows,powers):
    # First pass reads only the per-row maximal moduli for each prime.
    scopes = []
    stock = defaultdict(list)
    for i,row in enumerate(rows):
        footprint = {}
        for _,_,m in row:
            for p,q in powers(m).items():
                footprint[p] = max(q,footprint.get(p,1))
        scopes.append(tuple(sorted(footprint)))
        for p,q in footprint.items():
            stock[p].append((q,i))
    low,high = {},{}
    owners = [[] for _ in rows]
    for p,reads in stock.items():
        ordered = sorted(reads,reverse=True)
        top,i = ordered[0]
        second = ordered[1][0] if len(ordered) > 1 else 1
        low[p],high[p] = second,top
        if top > second:
            owners[i].append((p,top,second))

    # Second pass needs only the compressed term accumulators.
    projected,private = [],[]
    for row,own in zip(rows,owners):
        terms = defaultdict(int)
        private.append(prod(top//second for _,top,second in own))
        for c,a,m in row:
            reads = powers(m)
            q = prod(min(power,low[p]) for p,power in reads.items())
            completions = prod(top//max(second,reads.get(p,1)) for p,top,second in own)
            terms[(a%q,q)] += c*completions
        projected.append([(c,a,m) for (a,m),c in sorted(terms.items()) if c])
    M = prod(high.values())
    shared = {p:q for p,q in low.items() if q > 1}
    assert M == prod(shared.values())*prod(private)
    return M,shared,private,projected,tuple(scopes)


def multiply(a,b):
    result = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j] += x*y
    return result


def star_histogram(old, shared, private, projected):
    groups = defaultdict(list)
    poly = [1]
    for i,row in enumerate(projected):
        readers = {p for _,_,m in row for p in old['powers'](m)}
        assert len(readers) <= 1
        if readers:
            groups[readers.pop()].append(i)
        else:
            passes = sum(c for c,_,m in row if m == 1)
            assert 0 <= passes <= private[i]
            poly = multiply(poly,[passes,private[i]-passes])

    counts, labels = {},{}
    for p,modulus in shared.items():
        group = groups[p]
        balls = {(a,m) for i in group for _,a,m in projected[i] if m > 1}
        cells = old['atoms'](balls,modulus)
        counts[p] = len(cells)
        labels[p] = tuple(sorted(balls))
        block = [0]*(len(group)+1)
        for ball,weight in cells:
            line = [weight]
            for i in group:
                passes = sum(c for c,a,m in projected[i] if old['subset'](ball,(a,m)))
                assert 0 <= passes <= private[i]
                line = multiply(line,[passes,private[i]-passes])
            for j,count in enumerate(line):
                block[j] += count
        assert sum(block) == modulus*prod(private[i] for i in group)
        poly = multiply(poly,block)
    return poly,counts,labels


def analytic(caps):
    mass = [Fraction(len(roots)*p,d*(p+1))*(1-Fraction(1,p**(k+1)))
            for (p,d,roots),k in zip(DATA,caps)]
    u,v,w,a,b,c = mass
    both = Fraction(2,5039)*v
    first = [1-u-v+both,u+v-2*both,both]
    assert all(x > 0 for x in (first[0],u-both,v-both,both,1-w,w,1-a-b-c,a,b,c))
    return multiply(multiply(first,[1-w,w]),[1-a-b-c,a+b+c])


def controls(src,ori):
    src['frozen_controls']()
    assert ori['recover'](src['W'],12,10,538)[2] == (1390,383)
    assert [src['v_unit'](t,10079) for t in (3043,6982058)] == [(1,4026),(2,9756)]
    for t,read5 in ((0,1875),(2,625)):
        z = src['pell'](src['E']+src['S']*t,11*3125)[1]
        f = 11*442**2+4*(50*z*z+9)*442-16
        assert f%3125 == read5 and f%11 == 1
    for t,e,unit in ((2217332227754377715186,2,9756),(4108055682446628821022,3,9254)):
        assert t%(5039*10079) == 6982058 and t%(761*1523) == 92
        assert [src['v_unit'](t,p) for p in (10079,161263,1523)] == [(e,unit),(0,138689),(1,57)]
    cell = (0,1)
    for a,m in ((3043,5039),(3013,10079),(0,161263),(92,761*1523),(88,197*3547)):
        cell = src['join'](cell,(a,m))
    assert cell == (5827041445994061471712285,6632977331541326497276931)
    witness = tuple(src['v_unit'](cell[0],p) for p,_,_ in DATA)
    assert witness == ((1,2760),(1,81415),(1,57),(1,2405),(0,9313),(0,21121))
    print('four-hit native t, period, reads:',*cell,witness)


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    old = pin('h91_finite_crt_tree',
              '8cf4db55e43d75b634630855c4d20b454ea3953d010da5a2af900138f9fd42eb')
    controls(src,ori)
    for caps in ((1,)*6,(3,)*6,(1,3,1,3,1,3)):
        rows = [old['row'](src,p,d,r,(k+1)//2) for (p,d,r),k in zip(DATA,caps)]
        assert {src['child'](10079,a,5039,1)%10079 for a in DATA[0][2]} == {7390,1279}
        M,shared,private,compressed,scopes = private_projection(rows,old['powers'])
        assert scopes == SCOPES and shared == {10079:10079,197:197}
        assert tuple(map(len,compressed)) == (3,3,1,3,3,2)
        hist,atoms,labels = star_histogram(old,shared,private,compressed)
        assert atoms == {10079:5,197:6}
        assert labels == {p:tuple((a,p) for a in aa) for p,aa in (
            (10079,(1279,3013,5656,7390)),(197,(88,90,149,164,166)))}
        assert sum(hist) == M and hist[5:] == [0,0] and all(x > 0 for x in hist[:5])
        assert [Fraction(c,M) for c in hist[:5]] == analytic(caps)
        original,passes,_ = old['forest_count'](rows)
        assert (original,passes) == (M,hist[0])
        print('caps, complete period, exact hit histogram:',caps,M,hist[:5])
    print('certified read scopes:',SCOPES)
    print('shared atoms:',atoms,'merged signed terms:',sum(map(len,compressed)))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Sparse exact CRT overlap through row/prime-coordinate forests.

Each finite H91 row is a list of signed congruences (coefficient,a,m).
For no odd hit use 1 minus the sum of the odd shells. A shell is the
parent class minus its Hensel child. For an intersection one can also
feed hit factors, or a mix of hit and no-hit factors. Their product is
summed over one complete CRT period M=lcm(all term moduli). The input
term moduli are factored, and this calculation never visits all M t's.

Give each row i a selector ranging over its T_i terms, with the signed
coefficient as unary weight. For each prime coordinate l, the observed
balls mod l^a form a laminar family, including the full coordinate.
A ball minus its maximal strict children is an atom. For l^E in M,
its cardinality is l^E/m minus the sum of the children's l^E/m'.
Every test is constant on each atom; a test contains that atom iff it
contains the atom's ball. Keep just the A_l nonempty atoms, with their
exact cardinalities as unary weights. There are at most one plus the
number of distinct tested balls. On every row-coordinate edge use the
zero-one compatibility between a selected term and an atom.
Expanding in row selectors, the edge product imposes precisely that
tuple of congruences. Summing their weighted atoms recovers the native
CRT multiplicity. This proves the signed contraction equals the exact
integer count; intermediate sums may be signed.

On a forest a child sends to a parent the sum of its own weighted
child messages against the edge compatibility. Apart from atom
construction, the number of arithmetic operations is
O(sum_(i,l) T_i*A_l + sum_v domain(v)), rather than M or prod_i T_i.
Our straightforward laminar preprocessing is quadratic in the
number of observed balls, with no dependence on the raw domain size.
On a supplied width-w tree decomposition of the incidence graph the
same finite contraction uses separator assignments and bag products,
O(sum_B (1+local factors in B)*prod_(v in B) domain(v)) on a nice
decomposition (bounded-degree bags); complexity is in arithmetic
operations on exact integers. Each absolute intermediate entry is
bounded by M*prod_i sum_j |coefficient_ij|. The algorithm does not
require the dense row-sharing graph to have low treewidth. A shared
coordinate of any arity is a single node in the incidence graph.

Dual option for low treewidth of the row-sharing graph: eliminate
the prime coordinate l before its row selectors. Take the most
restrictive selected l-power ball. The factor is l^E/m_max if all
other selected balls contain it, and zero otherwise. Each such
factor has scope the rows reading l, a clique in the row graph, so
the row-selector tree decomposition applies directly. This also
handles several coordinates read by the same pair of rows without
a product state at their separator.

The result counts a complete finite CRT period of the prescribed
caps, or a union of complete periods. Uniform atom cardinality does
not give a clipped interval count. No all-inert-prime density or
norm witness follows. The six native rows below are already archived;
66587 is used only to test the triangle on the shared coordinate 197.
"""
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from math import lcm, prod
from pathlib import Path
from runpy import run_path


def powers(m):
    """Small factorization for these pinned physical periods."""
    out = {}
    p = 2
    while p*p <= m:
        if m%p == 0:
            q = 1
            while m%p == 0:
                m //= p
                q *= p
            out[p] = q
        p += 1
    if m > 1:
        out[m] = m
    return out


def subset(a,b):
    """Both moduli are powers of the same prime."""
    x,m = a
    y,n = b
    return m >= n and x%n == y


def atoms(balls, full):
    balls = sorted(balls | {(0,1)},key=lambda z: z[1])
    sizes = [full//m for _,m in balls]
    for i in range(1,len(balls)):
        parent = next(j for j in range(i-1,-1,-1) if subset(balls[i],balls[j]))
        sizes[parent] -= full//balls[i][1]
    assert all(n >= 0 for n in sizes) and sum(sizes) == full
    return [(b,n) for b,n in zip(balls,sizes) if n]


def forest_count(terms):
    weights, domain, adjacency = {},{},defaultdict(list)
    tests = defaultdict(set)
    full = defaultdict(lambda: 1)
    conditions = {}
    for i,row in enumerate(terms):
        node = ('row',i)
        conditions[i] = []
        neighbours = set()
        for coeff,a,m in row:
            reads = {p:(a%q,q) for p,q in powers(m).items()}
            conditions[i].append(reads)
            for p,ball in reads.items():
                tests[p].add(ball)
                full[p] = max(full[p],ball[1])
                neighbours.add(p)
        weights[node] = [c for c,_,_ in row]
        for p in sorted(neighbours):
            coordinate = ('prime',p)
            adjacency[node].append(coordinate)
            adjacency[coordinate].append(node)
    for p,balls in tests.items():
        node = ('prime',p)
        domain[node],weights[node] = map(list,zip(*atoms(balls,full[p])))

    visited = set()
    edge_pairs = 0

    def inward(node,parent):
        nonlocal edge_pairs
        assert node not in visited, 'the incidence graph is not a forest'
        visited.add(node)
        values = weights[node].copy()
        for child in adjacency[node]:
            if child != parent:
                message = inward(child,node)
                values = [v*m for v,m in zip(values,message)]
        if parent is None:
            return sum(values)
        edge_pairs += len(values)*len(weights[parent])
        if node[0] == 'row':
            p = parent[1]
            return [sum(v for v,reads in zip(values,conditions[node[1]])
                        if subset(ball,reads.get(p,(0,1)))) for ball in domain[parent]]
        p = node[1]
        return [sum(v for v,ball in zip(values,domain[node])
                    if subset(ball,reads.get(p,(0,1)))) for reads in conditions[parent[1]]]

    answers = []
    for node in weights:
        if node not in visited:
            answers.append(inward(node,None))
    return prod(full.values()),prod(answers),edge_pairs


def signed_check(src, terms, period):
    """Small cap-one control by direct signed generalized CRT."""
    def count(i,cell):
        if i == len(terms):
            return period//cell[1]
        out = 0
        for c,a,m in terms[i]:
            joined = src['join'](cell,(a,m))
            if joined is not None:
                out += c*count(i+1,joined)
        return out
    return count(0,(0,1))


def row(src,p,d,roots,h):
    assert src['row'](p,d) == list(roots)
    x,z = src['pell'](src['S']*d,p*p)
    assert x == 1 and z%p == 0 and z
    terms = [(1,0,1)]
    for r in roots:
        a,m = r,d
        for e in range(1,2*h):
            b = src['child'](p,a,m,e)
            if e%2:
                terms.extend(((-1,a,m),(1,b,m*p)))
            a,m = b,m*p
    return terms


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    src['frozen_controls']()
    assert ori['recover'](src['W'],12,10,538)[2] == (1390,383)
    assert [src['v_unit'](t,10079) for t in (3043,6982058)] == [(1,4026),(2,9756)]
    for t,e,unit in ((2217332227754377715186,2,9756),(4108055682446628821022,3,9254)):
        assert t%(5039*10079) == 6982058 and t%(761*1523) == 92
        assert [src['v_unit'](t,p) for p in (10079,161263,1523)] == [(e,unit),(0,138689),(1,57)]
    for t,read5 in ((0,1875),(2,625)):
        z = src['pell'](src['E']+src['S']*t,11*3125)[1]
        f = 11*442**2+4*(50*z*z+9)*442-16
        assert f%3125 == read5 and f%11 == 1

    data = ((10079,5039,(3043,3975)),(161263,10079,(3013,5656)),
            (1523,761,(92,341)),(3547,197,(88,166)),(13003,197,(90,164)),
            (66587,13*197,(1725,)))
    assert tuple(r%197 for _,_,roots in data[3:] for r in roots) == (88,166,90,164,149)
    assert tuple(src['v_unit'](t,p)[0] for t,p in ((88,3547),(90,13003),(1725,66587))) == (1,1,1)
    assert {src['child'](10079,a,5039,1)%10079 for a in (3043,3975)} == {7390,1279}
    assert not ({7390,1279}&{3013,5656})

    for h in (1,2):
        terms = [row(src,p,d,roots,h) for p,d,roots in data]
        M,count,pairs = forest_count(terms)
        assert M == lcm(*(d*p**(2*h-1) for p,d,_ in data))
        mass = [Fraction(len(roots)*p,d*(p+1))*(1-Fraction(1,p**(2*h)))
                for p,d,roots in data]
        u,v,w = mass[:3]
        first = (1-w)*(1-u-(1-Fraction(2,5039))*v)
        ac,bc,cc = mass[3:]
        central = 1-ac-bc-cc
        assert Fraction(count,M) == first*central
        # A genuine intersection with four other rows required to pass.
        mixed = [[(-c,a,m) for c,a,m in r[1:]] for r in terms[:2]] + terms[2:]
        period,intersection,_ = forest_count(mixed)
        assert period == M and Fraction(intersection,M) == Fraction(2,5039)*v*(1-w)*central
        assert central < prod(1-a for a in mass[3:])
        # Dropping an edge of the row triangle gives the wrong product too.
        assert (1-ac-bc)*(1-bc-cc)/(1-bc)-central == ac*cc/(1-bc) > 0
        if h == 1:
            assert count == signed_check(src,terms,M)
        print('cap, complete period, survivors, edge pairs, selector tuples:',
              2*h-1,M,count,pairs,prod(map(len,terms)))


if __name__ == '__main__':
    main()

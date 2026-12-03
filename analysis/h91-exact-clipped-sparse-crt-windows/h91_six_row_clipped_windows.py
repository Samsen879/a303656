#!/usr/bin/env python3
"""Exact clipped t-window histograms and the first four-hit point on H91.

The six rows are P,Q,L,A,B,C in DATA, all on the literal original
E+St. For positive finite odd caps let V_i be the hit indicator.
The three 197 readers are mutually exclusive. A Q hit fixes a
10079 label outside the two first lift children of P. Thus
V_P*V_Q=H_P*V_Q pointwise, where H_P is the base P-root indicator.
The exact binomial-moment polynomial at an integer t becomes
  (1+y*(V_P+V_Q)+y^2*H_P*V_Q)*(1+y*V_L)*
  (1+y*(V_A+V_B+V_C)).
Write each V_i as its signed parent-child congruence differences.
Joining the three blocks by exact CRT gives a finite signed table
keyed by degree, modulus and residue. Unlike private integration
over full periods, this retains the actual congruence offsets.
At common cap 3 this forms at most 33*9*21 raw term tuples, with
no iteration over the physical period or the t-window width.

For a modulus m and signed residue coefficients c_a, put C=sum c_a.
For [lo,hi] of integer length N=q*m+r, the exact block total is
q*C+sum c_a on the circular arc [lo mod m, lo+r mod m). Sorted
residue prefix sums answer the latter without enumerating r points.
Compared with N*C/m the exact discrepancy is the arc sum minus
r*C/m. If r=0 this is zero. Otherwise if C+ and C- are the positive
and negative masses, its absolute value is at most
max(C+ - r*C/m, C- + r*C/m). Sum these bounds for a rigorous window
bound, or sum the exact differences for the actual signed error.
Binomial inversion gives the number with each 0,...,4 hits. For
the zero-hit discrepancy set y=-1 and merge the modulus blocks.

Every four-hit point must be at the simultaneous base roots of
P,Q,L and one of A,B,C, since the latter share mutually exclusive
197 projections. This gives exactly 2*2*2*5=40 parent CRT classes.
The least nonnegative representative over them is 107671037103.
Its four hits have exact valuation one, proving it is first for
every choice of the six positive finite odd caps. No earlier t is
discarded on the basis of a truncated high-depth reading.

All window results concern the fixed six-row finite panel only.
An entry with zero hits is a local survivor of that panel.
"""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, lcm
from pathlib import Path
from runpy import run_path


DATA = ((10079,5039,(3043,3975)),(161263,10079,(3013,5656)),
        (1523,761,(92,341)),(3547,197,(88,166)),(13003,197,(90,164)),
        (66587,13*197,(1725,)))


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def combine(src,left,right):
    terms = defaultdict(int)
    for (i,a,m),c in left.items():
        for (j,b,n),d in right.items():
            cell = src['join']((a,m),(b,n))
            if cell is not None:
                terms[(i+j,*cell)] += c*d
    return {k:c for k,c in terms.items() if c}


def add(*tables):
    terms = defaultdict(int)
    for table in tables:
        for key,c in table.items():
            terms[key] += c
    return {k:c for k,c in terms.items() if c}


def compile_table(src,old,caps):
    hit = [{(1,a,m):-c for c,a,m in old['row'](src,p,d,r,(k+1)//2)[1:]}
           for (p,d,r),k in zip(DATA,caps)]
    assert tuple(a%197 for _,_,roots in DATA[3:] for a in roots) == (88,166,90,164,149)
    assert {src['child'](10079,a,5039,1)%10079 for a in DATA[0][2]} == {7390,1279}
    assert not (set(DATA[1][2])&{7390,1279})
    ordinary = {(0,0,1):1}
    H = {(1,a,5039):1 for a in DATA[0][2]}
    pq = add(ordinary,hit[0],hit[1],combine(src,H,hit[1]))
    table = combine(src,combine(src,pq,add(ordinary,hit[2])),add(ordinary,*hit[3:]))
    assert max(j for j,_,_ in table) == 4
    return table


def grouped(table, pass_only=False):
    piles = defaultdict(lambda: defaultdict(int))
    for (j,a,m),c in table.items():
        piles[(0 if pass_only else j,m)][a] += c*((-1)**j if pass_only else 1)
    blocks = []
    for (j,m),terms in sorted(piles.items()):
        residues, prefix, plus, minus = [],[0],0,0
        for a,c in sorted(terms.items()):
            if c:
                residues.append(a)
                prefix.append(prefix[-1]+c)
                plus += max(c,0)
                minus += max(-c,0)
        if residues:
            blocks.append((j,m,residues,prefix,plus,minus))
    return blocks


def query(blocks,lo,hi,max_degree):
    assert 0 <= lo <= hi
    N = hi-lo+1
    total = [0]*(max_degree+1)
    mean, bound = [Fraction(0) for _ in total],[Fraction(0) for _ in total]
    for j,m,residues,prefix,plus,minus in blocks:
        q,r = divmod(N,m)
        s = lo%m
        end = s+r
        C = prefix[-1]
        left = prefix[bisect_left(residues,s)]
        tail = (prefix[bisect_left(residues,end)]-left if end <= m
                else C-left+prefix[bisect_left(residues,end-m)])
        total[j] += q*C+tail
        mean[j] += Fraction(C,m)
        if r:
            bias = Fraction(r*C,m)
            bound[j] += max(plus-bias,minus+bias)
    assert all(abs(c-N*p) <= e for c,p,e in zip(total,mean,bound))
    return total,mean,bound


def invert(moment):
    return [sum((-1)**(j-k)*comb(j,k)*moment[j] for j in range(k,len(moment)))
            for k in range(len(moment))]


def first_four(src):
    cells = []
    for a,b,c in product(*(t[2] for t in DATA[:3])):
        cell = src['join']((a,5039),(b,10079))
        cell = src['join'](cell,(c,761))
        for p,d,roots in DATA[3:]:
            for alpha in roots:
                joined = src['join'](cell,(alpha,d))
                cells.append((*joined,p,(a,b,c,alpha)))
    assert len(cells) == len({(a,m) for a,m,_,_ in cells}) == 40
    t,m,p,labels = min(cells)
    assert (t,m,p,labels) == (107671037103,7613996739277,13003,(3043,3013,92,164))
    reads = tuple(src['v_unit'](t,p) for p,_,_ in DATA)
    assert reads == ((1,2760),(1,70506),(1,93),(0,683),(1,12704),(0,42625))
    print('first four-hit t, parent, labels, literal reads:',t,m,labels,reads)
    return t


def direct(src,caps,lo,hi):
    out = [0]*5
    for t in range(lo,hi+1):
        hits = 0
        for (p,_,_),k in zip(DATA,caps):
            residue = src['read'](t,p,k+1)
            if residue:
                e = 0
                while residue%p == 0:
                    e += 1
                    residue //= p
                hits += e%2
        out[hits] += 1
    return out


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    old = pin('h91_finite_crt_tree',
              '8cf4db55e43d75b634630855c4d20b454ea3953d010da5a2af900138f9fd42eb')
    hist = pin('h91_private_digits_hit_histogram',
               '5955226c54e8aa62b018dfb5e75b0a3442a39d370e9d1327f3b0b834adc82042')
    hist['controls'](src,ori)
    t = first_four(src)
    for caps in ((1,)*6,(3,)*6,(1,3,1,3,1,3)):
        table = compile_table(src,old,caps)
        full,passes = grouped(table),grouped(table,pass_only=True)
        M = lcm(*(d*p**k for (p,d,_),k in zip(DATA,caps)))
        count,mean,bound = query(full,37,36+M,4)
        assert bound == [0]*5 and invert(mean) == hist['analytic'](caps)
        assert invert(count) == [p*M for p in hist['analytic'](caps)]
        short = invert(query(full,t-20,t+21,4)[0])
        assert short == direct(src,caps,t-20,t+21)
        prev = None
        for lo,hi in ((0,t-1),(0,t),(0,10**12),(t-20,t+21)):
            bins = invert(query(full,lo,hi,4)[0])
            q,mu,error = query(passes,lo,hi,0)
            assert sum(bins) == hi-lo+1 and min(bins) >= 0 and q[0] == bins[0]
            if hi == t-1:
                assert bins[4] == 0
                prev = bins
            elif hi == t:
                assert bins == prev[:4]+[1]
            elif hi == 10**12:
                assert bins[4] == 2
            delta = q[0]-(hi-lo+1)*mu[0]
            if hi == t-1 and caps in ((1,)*6,(3,)*6):
                floor = -2537 if caps[0] == 1 else -5770
                assert Fraction(floor,1000) < delta < Fraction(floor+1,1000)
            print('caps, window, hist, exact pass error, upper bound:',caps,(lo,hi),bins,delta,error[0])
        print('caps, sparse terms, modulus moment blocks:',caps,len(table),len(full))


if __name__ == '__main__':
    main()

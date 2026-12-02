#!/usr/bin/env python3
"""Exact closed-window updates for the frozen H91 finite parity panel.

Keep beside the two pinned sources below. Requires Python 3.10+ and g++.
Count at an anchor once. For closed integer intervals I and J, add the
disjoint strips of J minus I and subtract those of I minus J. Each strip
uses the unweighted cap-two quotient CRT followed by the odd-shell union
inside cap-two pass, then exact valuation for any uncovered singleton.
No periodic expectation or valuation tail is used. Pass --window LO HI
to count from the anchor without running the demonstration windows.
"""
from argparse import ArgumentParser
from collections import Counter
from dataclasses import dataclass
from functools import cache
from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory
from time import perf_counter

PINS = {
    'h91_compressed_odd_shell_union.py':
        '182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2',
    'h91_full_window_1e15.py':
        'b5bd35fd4571d911f305840d7df6ed347ed02bb703472dd5fcf87f7b72ce94f0',
}
H = 10**15
ANCHOR = (-H, H)
ANCHOR_COUNT = 1761211992153748
ANCHOR_PROBES = 625449380


def load(filename):
    path = Path(__file__).with_name(filename)
    assert sha256(path.read_bytes()).hexdigest() == PINS[filename]
    return run_path(str(path), run_name=path.stem)


def difference(I, J):
    """The disjoint closed subintervals of I minus J, in increasing order."""
    a, b = I
    c, d = J
    if a > b:
        return ()
    if c > d:
        return (I,)
    return tuple((l, h) for l, h in (
        (a, min(b, c-1)), (max(a, d+1), b)
    ) if l <= h)


def signed_strips(I, J):
    return [(1, box) for box in difference(J, I)] + [
        (-1, box) for box in difference(I, J)
    ]


@dataclass(frozen=True)
class Strip:
    cap: int
    shell_union: int
    pending_branches: int
    pending_sites: int
    odd_sites: int
    shells: int
    overlaps: int
    probes: int
    seconds: float

    @property
    def literal(self):
        return self.cap - self.shell_union - self.odd_sites


def refined_shells(base, rows, lo, hi):
    """Retain the depth-three shell even on a one-point strip."""
    mass = base['multiplicity']
    shells, pending = [], {}
    for p, (T, _, J) in rows.items():
        for a in J:
            e, m = 2, p*T
            while (n := mass(a, m, lo, hi)):
                if n == 1 and e >= 4:
                    k = a+m*((lo-1-a)//m+1)
                    pending[p,k] = e
                    break
                child = base['lift'](p, a, m, e)
                inner = mass(child, p*m, lo, hi)
                if e % 2 and n > inner:
                    terms = [(a, m, 1)]
                    if inner:
                        terms.append((child, p*m, -1))
                    shells.append((p, e, terms))
                a, m, e = child, p*m, e+1
    return shells, pending


def check_geometry():
    endpoints = range(-3, 4)
    boxes = [(a,b) for a in endpoints for b in endpoints]
    for I in boxes:
        for J in boxes:
            expected = Counter(range(J[0], J[1]+1))
            expected.subtract(range(I[0], I[1]+1))
            actual = Counter()
            for sign, (lo,hi) in signed_strips(I,J):
                for k in range(lo,hi+1):
                    actual[k] += sign
            assert actual == expected


def main():
    parser = ArgumentParser()
    parser.add_argument('--window', type=int, nargs=2, metavar=('LO','HI'))
    parser.add_argument('--check-16', action='store_true',
                        help='also check cap counts with the smaller mask cutoff')
    args = parser.parse_args()
    if args.window:
        lo,hi = args.window
        if not (-(1<<63) <= lo <= hi < 1<<63 and hi-lo < (1<<63)-1):
            parser.error('the quotient worker requires a nonempty signed-64-bit window')

    base = load('h91_compressed_odd_shell_union.py')
    cap = load('h91_full_window_1e15.py')
    check_geometry()
    rows = base['active_rows']()
    assert (len(rows),sum(len(J) for T,A,J in rows.values())) == (103,221)

    # block_tables prunes first-lift residues outside its input window.
    # The construction window contains one full period of every such row.
    assert all(p*T <= 2*10**12+1 for p,(T,A,J) in rows.items())
    blocks = base['block_tables'](rows,-10**12,10**12)
    spec = [(m,loss,[(p,T,A,J) for p,(T,A,J) in rows.items()
                      if m%(p*T)==0]) for m,den,loss,_ in blocks]
    assert len(spec) == 92 and sum(len(part) for _,_,part in spec) == 103

    @cache
    def direct(k):
        bad = []
        for p,(T,A,J) in rows.items():
            if k%T in A:
                assert base['literal_w'](k,p) == 0
                v, unit = base['exact_depth'](p,k,1)
                assert (v >= 2) == (k%(p*T) in J)
                if v % 2:
                    bad.append((p,v,unit))
        return tuple(bad)

    with TemporaryDirectory(prefix='h91-thin-strip-') as temp:
        cpp, exe = Path(temp)/'cap.cpp', Path(temp)/'cap'
        cpp.write_text(cap['NATIVE'])
        run(['g++','-O3','-std=c++17',str(cpp),'-o',str(exe)],check=True)
        cap['arithmetic_controls'](exe,base['join'])

        @cache
        def read(box):
            lo,hi = box
            start = perf_counter()
            cap_count,log = cap['native_count'](exe,lo,hi,spec)
            fields = log.split()
            counters = dict(zip(fields[1::2],fields[2::2]))
            shells,pending = refined_shells(base,rows,lo,hi)
            seeds,_,edges = base['union_sources'](shells,lo,hi)
            settled,_ = base['restricted'](blocks,lo,hi,seeds)
            sites,promoted = base['promotion_count'](rows,pending,seeds)
            assert 0 <= promoted <= sites
            assert 0 <= settled+promoted <= cap_count <= hi-lo+1
            out = Strip(cap_count,settled,len(pending),sites,promoted,
                        len(shells),len(edges),int(counters['probes']),
                        perf_counter()-start)
            if args.check_16:
                assert cap['native_count'](exe,lo,hi,spec,leaf=16)[0] == out.cap
            if hi-lo < 1000:
                assert out.literal == sum(not direct(k) for k in range(lo,hi+1))
            return out

        def compare(label,I,J):
            changes = [(sign,box,read(box)) for sign,box in signed_strips(I,J)]
            total = sum(sign*r.literal for sign,_,r in changes)
            work = sum(r.probes for _,_,r in changes)
            points = sum(box[1]-box[0]+1 for _,box,_ in changes)
            wall = sum(r.seconds for _,_,r in changes)
            print(label,I,J)
            for sign,box,r in changes:
                print('  ',sign,box,r,'literal',r.literal)
            print('  delta',total,'positions',points,'probes',work,
                  'strip-seconds',round(wall,6))
            return total

        if args.window:
            delta = compare('requested window',ANCHOR,tuple(args.window))
            print('  exact from anchor',ANCHOR_COUNT+delta)
            return

        # Actual panel endpoints and literal odd valuations on both overlap types.
        k_pos,k_neg = 865571009591549,-560158064815864
        assert direct(k_pos) == ((823,3,572),(1439,3,770))
        assert (823,3,155) in direct(k_neg) and (3547,3,2726) in direct(k_neg)
        p,n = read((k_pos,k_pos)), read((k_neg,k_neg))
        assert (p.cap,p.shells,p.overlaps,p.shell_union,p.literal) == (1,2,1,1,0)
        assert (n.cap,n.shells,n.overlaps,n.shell_union,n.literal) == (0,2,1,0,0)
        for point in (k_pos,k_neg):
            for adj in ((point-1,point),(point,point+1)):
                compare('shell endpoint', (adj[0],adj[0]), adj)
                compare('shell endpoint', adj, (adj[1],adj[1]))
        print('ordered actual odd valuations',direct(k_pos),direct(k_neg))

        W = 2*H+1
        assert compare('one step across overlapping shells',
                       (k_pos-W,k_pos-1), (k_pos-W+1,k_pos)) == -1

        # A surviving deeper singleton is decided by its literal fifth power.
        k = -614825977997666
        assert direct(k) == ((1439,5,159),)
        r = read((k,k))
        assert (r.cap,r.shell_union,r.pending_branches,r.pending_sites,
                r.odd_sites,r.literal) == (1,0,1,1,1,0)
        print('resolved depth-five singleton',k,r)

        for sign,first in ((-1,14),(1,7)):
            for distance in range(1,first+1):
                shift = sign*distance
                moved = (ANCHOR[0]+shift,ANCHOR[1]+shift)
                result = sum(s*read(box).literal for s,box in signed_strips(ANCHOR,moved))
                assert result == (distance == first)
            print('nearest nonzero change',sign*first,result,ANCHOR_COUNT+result)

        for shift,expected in ((-10**8,34),(10**8,331)):
            moved = (ANCHOR[0]+shift,ANCHOR[1]+shift)
            delta = compare('same width',ANCHOR,moved)
            assert delta == expected
            print('  exact from anchor',ANCHOR_COUNT+delta,
                  'reference full-window cap probes',ANCHOR_PROBES)
        larger = (ANCHOR[0],ANCHOR[1]+64)
        delta = compare('width +64',ANCHOR,larger)
        assert delta == 57
        print('  exact from anchor',ANCHOR_COUNT+delta)

if __name__ == '__main__':
    main()

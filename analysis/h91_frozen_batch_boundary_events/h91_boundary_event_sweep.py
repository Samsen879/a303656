#!/usr/bin/env python3
"""Exact adjacent-shift sweep for frozen H91; no whole-window recomputation.

For s from a+1 to b, the change is bad(L+s-1)-bad(R+s).
Build the union of the two physical bands once, then merge the signed
sources by step s. Optional --check-crt replays selected thin strips.
"""
from argparse import ArgumentParser
from hashlib import sha256
from heapq import merge
from itertools import groupby
from operator import itemgetter
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory
from time import perf_counter

H = 10**15
ANCHOR_COUNT = 1761211992153748
PINS = {
    'h91_compressed_odd_shell_union.py':
        '182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2',
    'h91_full_window_1e15.py':
        'b5bd35fd4571d911f305840d7df6ed347ed02bb703472dd5fcf87f7b72ce94f0',
    'h91_thin_strip_update.py':
        '32a5c323154b502c1fa2ad3adbf52972dd42beb4b7c615c494fca8e50431e4a4',
}


def load(name):
    path = Path(__file__).with_name(name)
    assert sha256(path.read_bytes()).hexdigest() == PINS[name]
    return run_path(str(path), run_name=path.stem)


def mark_shell(failed, start, end, a, m, child, p):
    """Mark parent a mod m except child mod p*m. Return raw event count."""
    first = start + (a-start) % m
    if first > end:
        return 0
    offset = first-start
    n = 1+(end-first)//m
    hole = ((child-first)//m) % p
    if hole >= n:
        failed[offset::m] = b'\1'*n
        return n
    for j in range(min(p,n)):
        if j != hole:
            first_index = offset + j*m
            failed[first_index::(p*m)] = b'\1'*(1+(n-1-j)//p)
    return n-(1+(n-1-hole)//p)


def read_band(base, rows, lo, hi):
    blocked = bytearray(hi-lo+1)
    raw, lifts, singles = 0,0,0
    for p,(T,A,J) in rows.items():
        for a,child in zip(A,J):
            m,e = T,1
            while (first := lo+(a-lo)%m) <= hi:
                if e >= 2 and first+m > hi:
                    v,_ = base['exact_depth'](p,first,e)
                    singles += 1
                    if v%2:
                        blocked[first-lo] = 1
                        raw += 1
                    break
                if e >= 2:
                    child = base['lift'](p,a,m,e)
                    lifts += 1
                if e%2:
                    raw += mark_shell(blocked,lo,hi,a,m,child,p)
                a,m,e = child,p*m,e+1
    return blocked,(raw,lifts,singles)


def build_bands(base, rows, L, R, a, b):
    assert L <= R and a < b
    physical = ((L+a,L+b-1),(R+a+1,R+b))
    (x,y),(z,w) = physical
    intervals = ((x,w),) if z <= y+1 else physical
    bands = [(lo,hi,*read_band(base,rows,lo,hi)) for lo,hi in intervals]
    sources = []
    for lo,hi in physical:
        band_lo,_,mask,_ = next(
            band for band in bands if band[0] <= lo <= hi <= band[1])
        sources.append((mask,lo-band_lo))
    return bands,sources


def events(source, first, last, sign):
    mask,offset = source
    stop = offset+last-first+1
    j = mask.find(b'\1',offset,stop)
    while j >= 0:
        yield first+j-offset,sign
        j = mask.find(b'\1',j+1,stop)


def sweep(sources, a, b, anchor, requests):
    """Return exact relative extrema and query answers over all shifts [a,b]."""
    assert a <= anchor <= b
    # The event at step s takes us from s-1 to s.
    prefix = [mask.count(1,offset,offset+anchor-a) for mask,offset in sources]
    value = prefix[1]-prefix[0]
    groups = groupby(merge(events(sources[0],a+1,b,1),
                           events(sources[1],a+1,b,-1)),key=itemgetter(0))
    queries = iter(sorted(set(requests) | {anchor}))
    query = next(queries,None)
    answers, extreme, crossings = {},{},[]
    previous_nonzero_end, previous_sign = None,0
    collisions, first_collision, steps = 0,None,0

    def record(lo,hi,v):
        nonlocal query, previous_nonzero_end, previous_sign
        assert lo <= hi
        while query is not None and query <= hi:
            assert lo <= query
            answers[query] = v
            query = next(queries,None)
        for tag,sense in (('min',1),('max',-1)):
            if tag not in extreme or sense*v < sense*extreme[tag][0]:
                extreme[tag] = (v,(lo,hi),1,hi-lo+1)
            elif v == extreme[tag][0]:
                _, first, runs, size = extreme[tag]
                extreme[tag] = (v,first,runs+1,size+hi-lo+1)
        if v:
            sign = 1 if v > 0 else -1
            if previous_sign == -sign:
                crossings.append((previous_nonzero_end,lo,previous_sign,sign))
            previous_nonzero_end,previous_sign = hi,sign

    left = a
    for s, simultaneous in groups:
        changes = tuple(change for _,change in simultaneous)
        delta = sum(changes)
        if delta:
            record(left,s-1,value)
            value += delta
            left = s
            steps += 1
        else:
            collisions += 1
            if first_collision is None:
                first_collision = s
    record(left,b,value)
    assert answers[anchor] == 0 and query is None
    return extreme,answers,crossings,(steps,collisions,first_collision)


def direct(base, rows, k):
    return all(base['exact_depth'](p,k,1)[0]%2 == 0
               for p,(T,A,J) in rows.items() if k%T in A)


def checks(base,rows):
    for lo in range(-5,5):
        for hi in range(lo,lo+9):
            for m in range(1,5):
                for p in (3,5):
                    for child in range(m*p):
                        mask = bytearray(hi-lo+1)
                        count = mark_shell(mask,lo,hi,child%m,m,child,p)
                        expected = bytes(k%m==child%m and k%(m*p)!=child
                                         for k in range(lo,hi+1))
                        assert mask == expected and count == expected.count(1)

    # Actual overlap of two physical bands; k is odd for two different primes.
    k = 865571009591549
    assert tuple(base['exact_depth'](p,k,1) for p in (823,1439)) == ((3,572),(3,770))
    L,R,a,b = k-2,k,-2,4
    bands,sources = build_bands(base,rows,L,R,a,b)
    assert len(bands) == 1 and bands[0][:2] == (k-4,k+4)
    assert bands[0][3][0] > bands[0][2].count(1)
    assert bands[0][2][k-bands[0][0]] == 1
    lookup = lambda s: sum(direct(base,rows,j) for j in range(L+s,R+s+1))
    _,answers,_,stats = sweep(sources,a,b,0,range(a,b+1))
    assert answers == {s:lookup(s)-lookup(0) for s in range(a,b+1)}
    # The same physical k leaves at step 3 and enters at step 0.
    assert (dict(events(sources[0],a+1,b,1))[3],
            dict(events(sources[1],a+1,b,-1))[0]) == (1,-1)
    print('native overlapping bands',bands[0][:2],answers,stats)


def check_crt(base,rows,answers):
    """Independent single-shift thin-strip replay; never ask for a whole window."""
    cap = load('h91_full_window_1e15.py')
    thin = load('h91_thin_strip_update.py')
    assert all(p*T <= 2*10**12+1 for p,(T,_,_) in rows.items())
    blocks = base['block_tables'](rows,-10**12,10**12)
    spec = [(m,loss,[(p,T,A,J) for p,(T,A,J) in rows.items()
                     if m%(p*T)==0]) for m,den,loss,_ in blocks]
    with TemporaryDirectory(prefix='h91-event-crt-') as tmp:
        exe,cpp = Path(tmp)/'count',Path(tmp)/'count.cpp'
        cpp.write_text(cap['NATIVE'])
        run(['g++','-std=c++17','-O3',str(cpp),'-o',str(exe)],check=True)
        probes, calls = 0,0
        begin = perf_counter()
        for s,expected in answers.items():
            if not s:
                continue
            assert abs(s) < 2*H+1
            change = 0
            for sign,(lo,hi) in thin['signed_strips']((-H,H),(-H+s,H+s)):
                c,log = cap['native_count'](exe,lo,hi,spec)
                probes += int(log.split()[4])
                calls += 1
                sh,pending = base['make_shells'](rows,lo,hi)
                seeds,_,_ = base['union_sources'](sh,lo,hi)
                odd,_ = base['restricted'](blocks,lo,hi,seeds)
                _,rest = base['promotion_count'](rows,pending,seeds)
                change += sign*(c-odd-rest)
            assert change == expected,(s,change,expected)
        print('independent thin replays',calls,'CRT probes',probes,
              'seconds',perf_counter()-begin)


def main():
    p = ArgumentParser()
    p.add_argument('--check-crt',action='store_true')
    args = p.parse_args()
    base = load('h91_compressed_odd_shell_union.py')
    rows = base['active_rows']()
    checks(base,rows)
    a,b = -10**6,10**6
    query = list(range(a,b+1,31250))+[-14,-13,-1,0,1,6,7]
    query += [134719,134720,134724,134725,966203,966204,966205]
    query += [-596514,-596513,-596512,-596511,-999907,-999906]
    t = perf_counter()
    bands,sources = build_bands(base,rows,-H,H,a,b)
    build = perf_counter()-t
    t = perf_counter()
    extrema,answers,crossings,stats = sweep(sources,a,b,0,query)
    elapsed = perf_counter()-t
    print('bands',[(lo,hi,mask.count(1),details) for lo,hi,mask,details in bands])
    print('extrema',extrema,'crossings',len(crossings),crossings[:8], 'steps',stats)
    assert extrema == {'min':(-60,(134720,134724),3,16),
                       'max':(152,(966204,966204),1,1)}
    assert len(crossings) == 1076 and crossings[0] == (-596514,-596511,1,-1)
    assert [answers[i] for i in range(-596514,-596510)] == [1,0,0,-1]
    assert stats == (424281,26615,-999906)
    assert answers[-10**6] == 74 and answers[10**6] == 127
    print('answers at edges, extrema and first crossing',
          {s:answers[s] for s in
           (a, b, 134719,134720,134724,134725,966203,966204,966205,
            -596514,-596513,-596512,-596511)},'anchor',ANCHOR_COUNT)
    print('band build seconds',build,'event sweep seconds',elapsed)
    assert [answers[i] for i in (-14,-13,-1,0,1,6,7)] == [1,0,0,0,0,0,1]
    s = stats[2]
    assert not direct(base,rows,-H+s-1) and not direct(base,rows,H+s)
    assert answers[s] == answers[s-1]
    print('first paired cancellation',s,-H+s-1,H+s,answers[s-1],answers[s])
    if args.check_crt:
        check_crt(base,rows,answers)


if __name__ == '__main__':
    main()

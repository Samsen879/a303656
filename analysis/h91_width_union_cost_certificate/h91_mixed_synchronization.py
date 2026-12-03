#!/usr/bin/env python3
"""Exact frozen H91 mixed-depth boundary deltas, using two pinned sources.

For a synchronized row p, let c[p] be the synchronization depth. Its
clipped valuation min(v,c[p]) is shared at the two edges. G is the OR
of the clipped odd parities; U is the exact OR for unsynchronized rows.
The baseline step is (1-G)*(U_left-U_right). Only a depth c[p]+1 hit
can change it. At such a step the Boolean repair on either edge is
(1-U)*(S_true-G), where S_true is the exact OR for synchronized rows.
"""
from collections import defaultdict
from hashlib import sha256
from itertools import groupby
from heapq import merge
from math import lcm
from operator import itemgetter
from pathlib import Path
from runpy import run_path
from time import perf_counter

PINS = {
    'h91_compressed_odd_shell_union.py':
        '182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2',
    'h91_boundary_event_sweep.py':
        '6e37d7e7066c50e607a72ae2a9067f9994a3f44805ecfce4aabce4772af4dd7c',
}


def load(name):
    path = Path(__file__).with_name(name)
    assert sha256(path.read_bytes()).hexdigest() == PINS[name]
    return run_path(str(path),run_name=path.stem)


def partition(base, rows, W):
    assert W > 0
    unsynced,sync = {},{}
    for p,(T,A,J) in rows.items():
        if W%T:
            unsynced[p] = (T,A,J)
            continue
        levels = [(T,frozenset(A)),(p*T,frozenset(J))]
        while W%levels[-1][0] == 0:
            m,roots = levels[-1]
            levels.append((p*m,frozenset(base['lift'](p,z,m,len(levels))
                                         for z in roots)))
        # Preserve the layers through len(levels)-1. The last is the repair set.
        sync[p] = levels
    return unsynced,sync


def high_steps(sync,L,W,a,b):
    candidates = defaultdict(lambda: [set(),set()])
    lower,upper = L+a,L+b-1
    for p,levels in sync.items():
        m,roots = levels[-1]
        for z in roots:
            for side,offset in enumerate((0,W)):
                first = lower+(z-offset-lower)%m
                for k in range(first,upper+1,m):
                    candidates[k-L+1][side].add(p)
    return candidates


def clipped(sync,k):
    return {p:next((e for e in range(len(levels)-1,0,-1)
                    if k%levels[e-1][0] in levels[e-1][1]),0)
            for p,levels in sync.items()}


def side_repair(base,k,U,profile,high,G):
    """Return B_true - B_baseline and the number of literal high reads."""
    if U or any(v%2 and p not in high for p,v in profile.items()):
        return 0,0
    calls = 0
    for p in sorted(high):
        calls += 1
        d,_ = base['exact_depth'](p,k,profile[p]+1)
        if d%2:
            return 1-G,calls
    return -G,calls


def unsynced_events(event,sources,a,b):
    stream = merge(event['events'](sources[0],a+1,b,1),
                   event['events'](sources[1],a+1,b,-1))
    steps = {}
    for s,items in groupby(stream,key=itemgetter(0)):
        delta = sum(sign for _,sign in items)
        if delta:
            steps[s] = delta
    return steps


def combine(base,event,unsynced,sync,L,W,a,b):
    """Return all nonzero exact deltas on a+1..b and a separate repair ledger."""
    assert a < b and W > 0
    _,sources = event['build_bands'](base,unsynced,L,L+W-1,a,b)
    low = unsynced_events(event,sources,a,b)
    high = high_steps(sync,L,W,a,b)
    exact,ledger = {},{}
    for s in sorted(low.keys() | high.keys()):
        k = L+s-1
        profile = clipped(sync,k)
        G = int(any(v%2 for v in profile.values()))
        U = tuple(mask[offset+s-a-1] for mask,offset in sources)
        baseline = (1-G)*(U[0]-U[1])
        repairs,calls = [],0
        if s in high:
            for side,tagged in enumerate(high[s]):
                assert all(profile[p] == len(sync[p])-1 for p in tagged)
                r,n = side_repair(base,k+side*W,U[side],profile,tagged,G)
                repairs.append(r)
                calls += n
        else:
            repairs = [0,0]
        value = baseline+repairs[0]-repairs[1]
        if value:
            assert value in (-1,1)
            exact[s] = value
        ledger[s] = (U,G,baseline,tuple(repairs),calls,value)
    return exact,ledger,(len(low),len(high))


def literal(base,rows,k):
    return tuple((p,*base['exact_depth'](p,k,1))
                 for p,(T,A,_) in rows.items() if k%T in A)


def full_delta(base,rows,k,W):
    left,right = (literal(base,rows,x) for x in (k,k+W))
    return any(d%2 for _,d,_ in left)-any(d%2 for _,d,_ in right)


def main():
    base = load('h91_compressed_odd_shell_union.py')
    event = load('h91_boundary_event_sweep.py')
    rows = base['active_rows']()
    width_unit = lcm(rows[823][0]*823, rows[6163][0])
    W = width_unit*((2*10**15+width_unit)//width_unit)
    assert W == 2000000001619537
    unsynced,sync = partition(base,rows,W)
    depths = {p:len(probes)-1 for p,probes in sync.items()}
    assert len(unsynced) == 101 and depths == {823:2,6163:1}
    assert not partition(base,rows,2*10**15+1)[1]
    print('width',W,'exact synchronized depths',depths)

    controls = (
        ('high restores',1000000003371312,
         ((6163,1,662),),((6163,2,5823),),
         ((0,0),1,0,(0,-1),1,1),(0,1)),
        ('unsynced veto survives',1000000017490745,
         ((6163,1,662),),((4519,1,3958),(6163,2,918)),
         ((0,1),1,0,(0,0),0,0),(1,1)),
        ('common low odd veto',1000000003000249,
         ((4519,1,4036),(6163,1,1776)),((6163,1,1114),),
         ((1,0),1,0,(0,0),0,0),(1,0)),
        ('third layer restores',1000000033180531,
         ((823,3,477),),((823,2,497),),
         ((0,0),0,0,(1,0),1,1),(0,1)),
        ('joint high repair',1010569204266370,
         ((823,3,445),(6163,1,662)),((823,2,497),(6163,2,4149)),
         ((0,0),1,0,(0,-1),1,1),(0,1)),
    )
    for name,k,left,right,expected,sizes in controls:
        assert (literal(base,rows,k),literal(base,rows,k+W)) == (left,right)
        exact,ledger,stats = combine(base,event,unsynced,sync,k,W,0,1)
        assert ledger == {1:expected} and stats == sizes
        assert exact.get(1,0) == full_delta(base,rows,k,W) == expected[-1]
        if name == 'joint high repair':
            assert high_steps(sync,k,W,0,1) == {1:[{823},{6163}]}
        print(name,'outgoing',k,'incoming',k+W,left,right,ledger[1],stats)

    L = controls[0][1]
    a,b = -2048,2048
    start = perf_counter()
    exact,ledger,(n_low,n_high) = combine(base,event,unsynced,sync,L,W,a,b)
    mixed_time = perf_counter()-start
    start = perf_counter()
    _,sources = event['build_bands'](base,rows,L,L+W-1,a,b)
    direct = unsynced_events(event,sources,a,b)
    direct_time = perf_counter()-start
    assert exact == direct
    assert exact.get(1) == 1
    assert all(exact.get(s,0) == full_delta(base,rows,L+s-1,W)
               for s in (-2047,-1,0,1,2,2048))
    n_masked = sum(U[0]!=U[1] and G for U,G,*_ in ledger.values())
    n_reads = sum(record[-2] for record in ledger.values())
    print('new batch',a,b,'ungated unsynced deltas',n_low,
          'gated differences',n_masked,'high candidate steps',n_high,
          'exact high reads',n_reads,'literal nonzero steps',len(exact),
          'net',sum(exact.values()))
    print('seconds mixed',mixed_time,'full boundary comparator',direct_time)


if __name__ == '__main__':
    main()

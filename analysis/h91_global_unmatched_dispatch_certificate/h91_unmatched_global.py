#!/usr/bin/env python3
"""Global finite H91 unmatched dispatch certificate.

D is the unmatched baseline count after the common clipped veto, and R
is the count of literal synchronized repair probes. If J is the joint
veto count outside that common veto, then D = E - 2J, where E counts
gated endpoint events. For full endpoint union counts F_left, F_right,
we have E+R >= F_left+F_right-2*G, where G is the common veto size.
Consequently an upper bound on cross-parent pairs gives a lower bound
on D+R; odd-shell holes and the common veto can only decrease J.

Requires NumPy and the pinned prior certificate in the same directory.
All arithmetic in the width sieve and CRT refinement is integer.
"""
from collections import Counter
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

import numpy as np

PIN = '5545cfc91c07d81d0c7f33dba15bc0bec2c890fc1e4b88a224763450850de72e'
WITNESS = 1999999996826844
CONTROL = 2000000006444778


def full_floor(union,base,rows,lo,hi,low,high):
    raw,left_overlap,_ = union['union_defects'](base,rows,lo,hi)
    full_left = raw-sum(left_overlap.values())
    _,right_overlap,_ = union['union_defects'](base,rows,lo+low,hi+high)
    n = hi-lo+1
    peak = union['max_sliding_defect'](right_overlap,lo+low,lo+high,n)
    raw_right = sum(len(A)*(n//T-(n+p*T-1)//(p*T))
                    for p,(T,A,J) in rows.items())
    return full_left+raw_right-peak,(full_left,raw_right,peak)


def clip_table(table):
    return {p:[0]+[sum(counts[j]-counts[j+1] for j in range(1,d,2))
                  +(d%2)*counts[d] for d in range(1,len(counts)-1)]
            for p,(_,counts,_,_) in table.items()}


def CRT_majorants(union,ordered,lo,hi,low,high):
    """Return coprime pair caps, tail caps and a resonance majorant of W."""
    n = hi-lo+1
    k = len(ordered)
    coprime = np.zeros((k,k),dtype=np.int64)
    clauses = Counter()
    for i,(_,m,A) in enumerate(ordered):
        for j,(_,s,B) in enumerate(ordered):
            g = gcd(m,s)
            period = (m//g)*s
            cap = (n+period-1)//period
            if g == 1:
                coprime[i,j] = len(A)*len(B)*cap
                continue
            for a in A:
                for b in B:
                    r = (b-a)%g
                    # Either matching row would be synchronized in this case.
                    if r or (g != m and g != s):
                        clauses[g,r] += cap
    assert sum(clauses.values()) < 2**31
    resonance = np.zeros(high-low+1,dtype=np.int32)
    for (g,r),mass in clauses.items():
        resonance[(r-low)%g::g] += mass
    tails = np.array([sum(union['nclass'](a,m,lo,hi) for a in A)
                      +len(A)*((n+m-1)//m) for _,m,A in ordered],
                     dtype=np.int64)
    return coprime,tails,resonance,len(clauses)


def take_widths(union,opt,rows,table,lo,hi,low,high,F,best):
    """Filter all widths by feasible LCM classes and cross-CRT envelopes."""
    ordered = sorted(((p,T,A) for p,(T,A,_) in rows.items()),key=lambda t:t[1])
    periods = {m for levels,_,_,_ in table.values() for m,_ in levels[:-1]}
    states,_ = opt['lcm_states'](periods,low,high)
    clip = clip_table(table)
    coprime,tails,resonance,n_clauses = CRT_majorants(union,ordered,lo,hi,low,high)
    cache = {}
    candidates = set()
    fired = 0
    for m in sorted(states):
        sig = opt['signature'](table,m)
        sync = tuple(p for p,d in sig)
        if sync not in cache:
            keep = [i for i,(p,_,_) in enumerate(ordered) if p not in sync]
            k = coprime[np.ix_(keep,keep)]
            t = tails[keep]
            # Pair the remaining short rows; charge each discarded tail
            # through its entire first-hit capacity on the two sides.
            diffs = k.diagonal()+2*np.sum(np.tril(k,k=-1),axis=1)-t
            cache[sync] = int(t.sum()+np.min(np.r_[0,np.cumsum(diffs)]))
        G = sum(clip[p][d] for p,d in sig)
        if (threshold := (F-2*G-best-1)//2-cache[sync]) < 0:
            candidates.update(range(low+(-low)%m,high+1,m))
            fired += 1
            continue
        offset = (-low)%m
        hits = np.flatnonzero(resonance[offset::m] > threshold)
        if hits.size:
            candidates.update((hits*m+low+offset).tolist())
            fired += 1
    return sorted(candidates), (len(states),fired,n_clauses,int(resonance.max()))


def exact_parent_pairs(rows,widths,lo,hi):
    """Exact ungated *parent-pair* count, an upper bound on gated joint vetoes."""
    n = hi-lo+1
    orders = {m:widths%m for m,_,_ in rows.values()}
    bounds = np.zeros(len(widths),dtype=np.int64)
    for m,A,_ in rows.values():
        left_unsynced = orders[m] != 0
        for s,B,_ in rows.values():
            idx = np.flatnonzero(left_unsynced & (orders[s] != 0))
            if not idx.size:
                continue
            g = gcd(m,s)
            s0 = s//g
            period = m*s0
            whole,tail = divmod(n,period)
            inv = pow(m//g,-1,s0) if s0 > 1 else 0
            w = orders[s][idx]
            left = lo%period
            for a in A:
                for b in B:
                    diff = b-a-w
                    if g == 1:
                        good,delta = idx,diff
                    else:
                        hit = diff%g == 0
                        good,delta = idx[hit],diff[hit]//g
                    # a + m*((b-a-W)/g)*(m/g)^(-1) reduced modulo ms/g.
                    r = a+m*(delta*inv%s0)
                    bounds[good] += whole+((r-left)%period < tail)
    return bounds


def direct_parent_check(rows):
    widths = np.array([1,13,72,103,197,246131,CONTROL],dtype=np.int64)
    k = 1000000003002698
    lo,hi = k-16,k+16
    actual = exact_parent_pairs(rows,widths,lo,hi)
    expected = []
    for W in widths.tolist():
        unsync = [(T,A) for T,A,J in rows.values() if W%T]
        expected.append(sum(
            sum(x%T in A for T,A in unsync)
            *sum((x+W)%T in A for T,A in unsync)
            for x in range(lo,hi+1)
        ))
    assert actual.tolist() == expected


def main():
    path = Path(__file__).with_name('h91_width_union_certificate.py')
    assert sha256(path.read_bytes()).hexdigest() == PIN
    union = run_path(str(path),run_name='h91_union')
    base = union['load']('h91_compressed_odd_shell_union')
    opt = union['load']('h91_width_lcm_optimum')
    mixed = union['load']('h91_mixed_synchronization')
    rows = base['active_rows']()
    lo,hi = opt['LEFT'],opt['LEFT']+opt['SPAN']-1
    low,high = opt['W0']-opt['RADIUS'],opt['W0']+opt['RADIUS']
    table = opt['prepare'](base,rows,low,high,lo,hi)
    direct_parent_check(rows)

    floor,components = full_floor(union,base,rows,lo,hi,low,high)
    assert (floor,components) == (250017,(125240,132388,7611))
    tested = {}

    def literal_cost(W):
        if W not in tested:
            exact,repair = union['evaluate'](base,mixed,rows,W,lo,hi)
            tested[W] = (exact[5],repair[2])
        return sum(tested[W])

    assert literal_cost(WITNESS) == 123009
    goal = literal_cost(CONTROL)
    assert goal == 131370
    candidates,stats = take_widths(union,opt,rows,table,lo,hi,low,high,floor,goal)
    print('full union floor',floor,components)
    print('first stage',len(candidates),'states, fired, resonances, peak',stats)
    assert (len(candidates),stats) == (12975,(3407,313,290,26321))

    parent = exact_parent_pairs(rows,np.array(candidates,dtype=np.int64),lo,hi)
    clips = clip_table(table)
    survivors = []
    above = []
    for W,pairs in zip(candidates,parent.tolist()):
        G = sum(clips[p][d] for p,d in opt['signature'](table,W))
        lower = floor-2*(G+pairs)
        if lower <= goal:
            survivors.append((W,lower,pairs,G))
        else:
            above.append(lower)
    print('second stage',len(survivors),'next rejected bound',min(above))
    assert (len(survivors),min(above)) == (13,137471)
    rank = sorted((literal_cost(W),W) for W,_,_,_ in survivors)
    assert rank[:2] == [(123009,WITNESS),(131370,CONTROL)]
    assert rank[2][0] > goal
    for W,lower,cross,G in survivors:
        value = literal_cost(W)
        assert value >= lower
        print('literal survivor',W,'parent pairs',cross,'gate upper',G,
              'lower',lower,'unmatched, reads',tested[W],'cost',value)
    print('exact rank head',rank[:4])


if __name__ == '__main__':
    main()

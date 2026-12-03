#!/usr/bin/env python3
"""Frozen H91 gated-union and repair work by CRT overlap corrections.

Let x,y be the raw odd row multiplicities on the outgoing/incoming
edges, and g the common clipped veto multiplicity. At any coordinate
with x+y+g <= 1, x+y already equals both the gated endpoint count
and the gated unmatched-event count. The two corrections therefore
need only the coordinates in genuine shell intersections.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from runpy import run_path

PINS = {
    'h91_compressed_odd_shell_union':
        '182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2',
    'h91_mixed_synchronization':
        'e0f4dba567e6996456b495926820be96ad54a279ae9732c10286a8ffda5ae828',
    'h91_width_lcm_optimum':
        '33b841da1307c16484c268f52908dba6b309297057fd8172fb72a133f5214602',
}


def load(name):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == PINS[name]
    return run_path(str(path),run_name=name)


def nclass(a,m,lo,hi):
    return (hi-a)//m-(lo-1-a)//m


def nshell(shell,lo,hi):
    parent,hole = shell
    return nclass(*parent,lo,hi)-(nclass(*hole,lo,hi) if hole else 0)


def odd_shells(base,row,p,shift,lo,hi):
    """Actual odd valuation shells, pulled back to the outgoing coordinate."""
    T,A,J = row
    for z,first in zip(A,J):
        m,h = T,1
        while (n := nclass(z-shift,m,lo,hi)):
            parent = ((z-shift)%m,m)
            if h >= 2 and n == 1:
                k = lo+(z-shift-lo)%m+shift
                if base['exact_depth'](p,k,h)[0]%2:
                    yield parent,None
                break
            child = first if h == 1 else base['lift'](p,z,m,h)
            if h%2:
                shell = (parent,((child-shift)%(m*p),m*p))
                if nshell(shell,lo,hi):
                    yield shell
            z,m,h = child,m*p,h+1


def gate_shells(levels,lo,hi):
    """The odd shells of a clipped valuation, including an odd cap."""
    cap = len(levels)-1
    for d in range(1,cap+1,2):
        m,roots = levels[d-1]
        if d == cap:
            for z in roots:
                if nclass(z,m,lo,hi):
                    yield (z,m),None
            continue
        n,children = levels[d]
        by_parent = {z%m:z for z in children}
        for z in roots:
            shell = ((z,m),(by_parent[z],n))
            if nshell(shell,lo,hi):
                yield shell


def assemble(base,unsynced,sync,W,lo,hi):
    labelled = []
    for side,shift in enumerate((0,W)):
        for p,row in unsynced.items():
            labelled.extend((side,p,s) for s in odd_shells(base,row,p,shift,lo,hi))
    for p,levels in sync.items():
        labelled.extend((2,p,s) for s in gate_shells(levels,lo,hi))
    return labelled


def pair_intersections(base,labelled,lo,hi,resolve):
    bits,masks = {},[0,0,0]
    for side,p,_ in labelled:
        if (side,p) not in bits:
            bits[side,p] = 1<<len(bits)
            masks[side] |= bits[side,p]
    pair = [0,0,0]  # same endpoint, opposite endpoints, common gate
    visits,seen = 0,{}
    join = base['join']

    def joint_size(x,y):
        if x is None or y is None:
            return 0
        residue = join(*x,*y)
        return nclass(*residue,lo,hi) if residue is not None else 0

    for (i,p,(a,ah)),(j,q,(b,bh)) in combinations(labelled,2):
        if (i,p) == (j,q) or i == j == 2:
            continue
        parent = join(*a,*b)
        if parent is None:
            continue
        r,m = parent
        first = lo+(r-lo)%m
        if first > hi:
            continue
        n = 1+(hi-first)//m
        if resolve:
            joined_bits = bits[i,p] | bits[j,q]
            count = 0
            visits += n
            for k in range(first,hi+1,m):
                if (ah and k%ah[1] == ah[0]) or (bh and k%bh[1] == bh[0]):
                    continue
                seen[k] = seen.get(k,0) | joined_bits
                count += 1
        else:
            count = n-joint_size(ah,b)-joint_size(a,bh)+joint_size(ah,bh)
        pair[2 if i == 2 or j == 2 else int(i != j)] += count
    return masks,pair,seen,visits


def overlap_certificate(base,labelled,lo,hi,resolve):
    """Certified moments, optionally resolving only overlap coordinates."""
    masks,pair,seen,visits = pair_intersections(base,labelled,lo,hi,resolve)
    raw = [sum(nshell(sh,lo,hi) for group,p,sh in labelled if group == side)
           for side in (0,1)]
    q = sum(raw)
    lower = (max(0,q-pair[0]-pair[2]),max(0,q-pair[0]-2*pair[1]-pair[2]))
    if not resolve:
        return raw,pair,lower,q

    gated_endpoints = raw.copy()
    baseline = q
    witness = None
    for k,mask in seen.items():
        x,y,g = ((mask & t).bit_count() for t in masks)
        l,r = bool(x and not g),bool(y and not g)
        gated_endpoints[0] -= x-l
        gated_endpoints[1] -= y-r
        baseline -= x+y-(l != r)
        if x and y and g and (witness is None or k < witness[0]):
            witness = k,x,y,g
    assert lower[0] <= sum(gated_endpoints) <= q
    assert lower[1] <= baseline <= sum(gated_endpoints)
    return raw,pair,lower,q,gated_endpoints,baseline,len(seen),visits,witness


def repairs(base,mixed,unsynced,sync,W,lo,hi):
    high = mixed['high_steps'](sync,lo,W,0,hi-lo+1)
    calls,total,live = 0,0,0
    for s,tagged in high.items():
        k = lo+s-1
        profile = mixed['clipped'](sync,k)
        G = int(any(v%2 for v in profile.values()))
        value = []
        before = calls
        for side,primes in enumerate(tagged):
            pos = k+side*W
            U = any(d%2 for _,d,_ in mixed['literal'](base,unsynced,pos))
            r,n = mixed['side_repair'](base,pos,U,profile,primes,G)
            calls += n
            value.append(r)
        total += value[0]-value[1]
        live += calls > before
    return len(high),live,calls,total


def evaluate(base,mixed,rows,W,lo,hi):
    unsynced,sync = mixed['partition'](base,rows,W)
    labelled = assemble(base,unsynced,sync,W,lo,hi)
    exact = overlap_certificate(base,labelled,lo,hi,True)
    repair = repairs(base,mixed,unsynced,sync,W,lo,hi)
    return exact,repair


def union_defects(base,rows,lo,hi):
    labelled = [(0,p,shell) for p,row in rows.items()
                for shell in odd_shells(base,row,p,0,lo,hi)]
    _,_,seen,visits = pair_intersections(base,labelled,lo,hi,True)
    raw = sum(nshell(shell,lo,hi) for _,_,shell in labelled)
    return raw,{k:bits.bit_count()-1 for k,bits in seen.items()},visits


def max_sliding_defect(defects,first,last,n):
    """Peak defect of a length-n window, over all allowed left endpoints."""
    events = Counter()
    for k,v in defects.items():
        a,b = max(first,k-n+1),min(last,k)
        if a <= b:
            events[a] += v
            events[b+1] -= v
    value,peak = 0,0
    for x in sorted(events):
        value += events[x]
        peak = max(peak,value)
    assert value == 0
    return peak


def global_endpoint_lower(base,opt,rows,table,lo,hi,low,high,incumbent):
    """Width-uniform lower bound for endpoint-plus-literal-repair cost."""
    left_raw,left_defect,_ = union_defects(base,rows,lo,hi)
    full_left = left_raw-sum(left_defect.values())
    _,right_defect,visits = union_defects(base,rows,lo+low,hi+high)
    n = hi-lo+1
    peak = max_sliding_defect(right_defect,lo+low,lo+high,n)
    floor_raw = sum(len(A)*(n//T-(n+p*T-1)//(p*T))
                    for p,(T,A,J) in rows.items())
    full_floor = full_left+floor_raw-peak
    # E + R = full bad count on both ends minus 2*common gate size
    #         plus R minus the sum of the two signed side repairs.
    # That last difference is nonnegative under the literal probe rule.
    periods = {m for levels,_,_,_ in table.values() for m,_ in levels[:-1]}
    states,_ = opt['lcm_states'](periods,low,high)
    clips = {p:[0]+[sum(counts[j]-counts[j+1] for j in range(1,d,2))
                     +(d%2)*counts[d] for d in range(1,len(counts)-1)]
             for p,(_,counts,_,_) in table.items()}
    survivors = set()
    next_lower = None
    for m in states:
        lower = full_floor-2*sum(clips[p][d] for p,d in opt['signature'](table,m))
        if lower <= incumbent:
            survivors.update(range(((low+m-1)//m)*m,high+1,m))
        elif next_lower is None or lower < next_lower:
            next_lower = lower
    return survivors,next_lower,(full_left,floor_raw,peak,len(right_defect),visits)


def direct_check(base,mixed,rows,W,k):
    """Independent full-panel pointwise count on a tiny signed subinterval."""
    lo,hi = k-8,k+8
    odd_endpoints = [0,0]
    unmatched,net = 0,0
    _,sync = mixed['partition'](base,rows,W)
    for j in range(lo,hi+1):
        per_side = []
        gate = []
        full = []
        for side,offset in enumerate((0,W)):
            reads = mixed['literal'](base,rows,j+offset)
            G = any(min(d,len(sync[p])-1)%2 for p,d,u in reads if p in sync)
            U = any(d%2 for p,d,u in reads if p not in sync)
            gate.append(G)
            full.append(any(d%2 for p,d,u in reads))
            per_side.append(U and not G)
            odd_endpoints[side] += per_side[-1]
        assert gate[0] == gate[1]
        unmatched += per_side[0] != per_side[1]
        net += full[0]-full[1]
    exact,repair = evaluate(base,mixed,rows,W,lo,hi)
    assert (exact[4],exact[5],sum((exact[4][0],-exact[4][1],repair[3]))) == (
        odd_endpoints,unmatched,net
    )


def main():
    base = load('h91_compressed_odd_shell_union')
    mixed = load('h91_mixed_synchronization')
    opt = load('h91_width_lcm_optimum')
    rows = base['active_rows']()
    lo,hi = opt['LEFT'],opt['LEFT']+opt['SPAN']-1
    low,high = opt['W0']-opt['RADIUS'],opt['W0']+opt['RADIUS']
    table = opt['prepare'](base,rows,low,high,lo,hi)
    old_top,shortlist,*_ = opt['optimize'](base,rows,table,low,high,lo,hi)
    assert old_top[0] == (121375,1999999996826844) and len(shortlist) == 13
    result = {}
    print('outgoing band',lo,hi)
    for W,(old,_) in sorted(shortlist.items()):
        exact,repair = evaluate(base,mixed,rows,W,lo,hi)
        raw,pair,lower,_,ends,unmatched,sites,visits,point = exact
        probes = repair[2]
        cost = (sum(ends)+probes,unmatched+probes)
        result[W] = (old,*cost)
        print('width',W,'old credit',old,'raw',raw,'pairs',pair,
              'moment lower',lower,'gated endpoints',ends,'gated unmatched',unmatched,
              'high steps, live, probes, net repair',repair,'cost',cost,
              'overlap sites',sites,'parent pair visits',visits)
    A,B = 2000000003238800,2000000006444778
    signature = opt['signature']
    assert signature(table,A) == signature(table,B) == (
        (823,1),(3547,1),(6163,1),(13003,1)
    )
    assert result[A] == (109728,142627,132725)
    assert result[B] == (109722,142596,131370)
    assert min(result,key=lambda W:result[W][1]) == old_top[0][1]
    by_dispatch = sorted(result,key=lambda W:result[W][2])
    assert by_dispatch[:2] == [old_top[0][1],B]

    winner = old_top[0][1]
    survivors,global_floor,bound_counts = global_endpoint_lower(
        base,opt,rows,table,lo,hi,low,high,result[winner][1]
    )
    assert result[winner] == (121375,131533,123009)
    assert survivors == {winner} and global_floor == 140171
    assert bound_counts == (125240,132388,7611,145266,156328)
    print('global endpoint optimum',winner,result[winner][1],
          'other widths cost at least',global_floor,'survivors',sorted(survivors))
    print('full left, minimum raw right, peak right overlap, sites, visits',
          bound_counts)

    unsynced,sync = mixed['partition'](base,rows,A)
    labelled = assemble(base,unsynced,sync,A,lo,hi)
    exact = overlap_certificate(base,labelled,lo,hi,True)
    assert overlap_certificate(base,labelled,lo,hi,False) == exact[:4]
    k,x,y,g = exact[-1]
    assert (k,x,y,g) == (1000000003002698,1,1,1)
    for W in (A,B):
        direct_check(base,mixed,rows,W,k)
    old_left,old_right = (mixed['literal'](base,rows,j) for j in (k,k+A))
    print('native shared triple',k,k+A,old_left,old_right)
    print('strict reversal',A,result[A],B,result[B])


if __name__ == '__main__':
    main()

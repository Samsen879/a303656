#!/usr/bin/env python3
"""Exact width choice for frozen H91, weighted by actual boundary events.

For each synchronized row the credit is its exact odd-event count on
both edges minus the next-depth candidate count on both edges. Events
are charged per row, before unions or the common gate.

For any width its exact synchronization signature is represented by
the LCM of its dividing periods. We inspect feasible subset LCMs and
bound every width with the corresponding signature before scoring it.
"""
from hashlib import sha256
from math import lcm
from pathlib import Path
from runpy import run_path
from time import perf_counter

PIN = '182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2'
W0 = 2*10**15+1
RADIUS = 10**7
LEFT = 10**15+3000000
SPAN = 2**20


def multiplicity(a,m,lo,hi):
    return (hi-a)//m-(lo-1-a)//m


def read_level(level,lo,hi):
    m,roots = level
    return sum(multiplicity(z,m,lo,hi) for z in roots)


def odd_count(base,p,row,lo,hi):
    """Count raw odd row events by disjoint shells and exact singletons."""
    T,A,J = row
    total = 0
    for z,first_lift in zip(A,J):
        m,h = T,1
        while (n := multiplicity(z,m,lo,hi)):
            if h >= 2 and n == 1:
                k = lo+(z-lo)%m
                total += base['exact_depth'](p,k,h)[0]%2
                break
            child = first_lift if h == 1 else base['lift'](p,z,m,h)
            if h%2:
                total += n-multiplicity(child,p*m,lo,hi)
            z,m,h = child,p*m,h+1
    return total


def common_multiple(m,lo,hi):
    return hi//m > (lo-1)//m


def lcm_states(periods,lo,hi):
    """All feasible subset LCMs. An infeasible LCM has no feasible multiple."""
    states = {1}
    checks = 0
    for period in sorted(set(periods)):
        before = tuple(states)
        checks += len(before)
        for m in before:
            joint = lcm(m,period)
            if common_multiple(joint,lo,hi):
                states.add(joint)
    return states,checks


def prepare(base,rows,low,high,lo,hi):
    table = {}
    for p,row in rows.items():
        T,A,J = row
        if not common_multiple(T,low,high):
            continue
        levels = [(T,A),(p*T,J)]
        while common_multiple(levels[-1][0],low,high):
            m,roots = levels[-1]
            levels.append((p*m,[base['lift'](p,z,m,len(levels)) for z in roots]))
        counts = [0]+[read_level(level,lo,hi) for level in levels]
        left_odd = odd_count(base,p,row,lo,hi)
        upper = [0]
        resolved = 0
        for depth in range(1,len(levels)):
            m,roots = levels[depth]
            clip = resolved+(depth%2)*counts[depth]
            floor_next = len(roots)*((hi-lo+1)//m)
            # The same clipped bits hold at the incoming edge. A deep
            # even clip can gain at most one odd event per repair hit.
            # A deep odd clip already contributes no more than one.
            upper.append(left_odd-counts[depth+1]+clip-(depth%2)*floor_next)
            if depth%2:
                resolved += counts[depth]-counts[depth+1]
        table[p] = (levels,counts,left_odd,upper)
    return table


def signature(table,W):
    return tuple((p,d) for p,(levels,_,_,_) in table.items()
                 if (d := next((i for i in range(len(levels)-1,0,-1)
                                if W%levels[i-1][0] == 0),0)))


def score(base,rows,table,W,lo,hi):
    ledger = []
    for p,d in signature(table,W):
        levels,counts,left_odd,_ = table[p]
        right_odd = odd_count(base,p,rows[p],lo+W,hi+W)
        left_high = counts[d+1]
        right_high = read_level(levels[d],lo+W,hi+W)
        value = left_odd+right_odd-left_high-right_high
        ledger.append((p,d,left_odd,right_odd,left_high,right_high,value))
    return sum(row[-1] for row in ledger),ledger


def optimize(base,rows,table,low,high,lo,hi):
    periods = {m for levels,_,_,_ in table.values() for m,_ in levels[:-1]}
    states,checks = lcm_states(periods,low,high)
    ranked = []
    count_max = -1
    most_rows_width = None
    deep_ceiling = 0
    for m in states:
        sig = signature(table,m)
        bound = sum(table[p][3][d] for p,d in sig)
        ranked.append((bound,m))
        if any(d >= 2 for _,d in sig):
            deep_ceiling = max(deep_ceiling,bound)
        width = ((low+m-1)//m)*m
        if len(sig) > count_max or (len(sig) == count_max
                                    and width < most_rows_width):
            count_max,most_rows_width = len(sig),width

    tested = {}
    top = []
    next_bound = None
    for ceiling,m in sorted(ranked,reverse=True):
        if len(top) == 2 and ceiling < top[1][0]:
            next_bound = ceiling
            break
        for W in range(((low+m-1)//m)*m,high+1,m):
            if W in tested:
                continue
            value,ledger = score(base,rows,table,W,lo,hi)
            tested[W] = (value,ledger)
            top = sorted(top+[(value,W)],reverse=True)[:2]
    return top,tested,next_bound,deep_ceiling,(len(periods),len(states),checks),(
        count_max,most_rows_width
    )


def small_check():
    periods = (3,4,5,9,9,10,17)
    low,high = 91,112
    states,_ = lcm_states(periods,low,high)
    all_subsets = {1}
    for p in periods:
        all_subsets |= {lcm(x,p) for x in all_subsets}
    assert states == {x for x in all_subsets if common_multiple(x,low,high)}
    for w in range(low,high+1):
        assert lcm(*(p for p in periods if w%p == 0)) in states


def check_odd_reader(base,rows):
    for p,k in ((1439,-614825977997666),(823,865571009591549),
                (6163,1000000003371312)):
        row = rows[p]
        T,A,_ = row
        lo,hi = k-6,k+6
        expected = sum(base['exact_depth'](p,v,1)[0]%2
                       for v in range(lo,hi+1) if v%T in A)
        assert odd_count(base,p,row,lo,hi) == expected


def main():
    path = Path(__file__).with_name('h91_compressed_odd_shell_union.py')
    assert sha256(path.read_bytes()).hexdigest() == PIN
    base = run_path(str(path),run_name='h91_frozen')
    rows = base['active_rows']()
    small_check()
    check_odd_reader(base,rows)
    low,high = W0-RADIUS,W0+RADIUS
    lo,hi = LEFT,LEFT+SPAN-1
    timer = perf_counter()
    table = prepare(base,rows,low,high,lo,hi)
    top,tested,bound,deep,work,row_control = optimize(base,rows,table,low,high,lo,hi)
    elapsed = perf_counter()-timer
    assert top == [(121375,1999999996826844),(109728,2000000008047767)]
    assert (bound,len(tested),work) == (99928,13,(134,3407,276602))
    print('width band',low,high,'outgoing band',lo,hi)
    print('top',top,'next upper bound',bound,'actual width scores',len(tested),
          'periods, states, checks',work,'seconds',elapsed)
    print('upper bound if any row synchronizes through depth two',deep)
    assert deep == 83244 < top[0][0]
    for value,w in top:
        print('optimal ledger',w,value,tested[w][1])
    count_max,w = row_control
    control = score(base,rows,table,w,lo,hi)
    assert (count_max,w,control[0]) == (5,1999999990946788,46896)
    print('row-count control',count_max,w,control)
    previous = 2000000001619537
    print('old mixed width',previous,score(base,rows,table,previous,lo,hi))
    w = top[0][1]
    all_raw = sum(odd_count(base,p,row,lo,hi)+odd_count(base,p,row,lo+w,hi+w)
                  for p,row in rows.items())
    floor_raw = sum(odd_count(base,p,row,lo,hi)+len(row[1])*(
                        SPAN//row[0]-(SPAN+row[0]*p-1)//(row[0]*p))
                    for p,row in rows.items())
    assert (all_raw,floor_raw) == (265394,265081)
    print('all raw odd visits',all_raw,'retained after this substitution',
          all_raw-top[0][0])
    print('uniform raw floor',floor_raw,'uniform retained floor',floor_raw-top[0][0])


if __name__ == '__main__':
    main()

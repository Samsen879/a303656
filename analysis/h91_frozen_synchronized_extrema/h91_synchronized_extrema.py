#!/usr/bin/env python3
"""Sparse exact shift extrema by synchronizing Pell lift periods.

Write C[p,e] for p**e divisibility, periodic modulo T[p]*p**(e-1).
When the width preserves C[p,e] through e=h-1, the two endpoint
valuations agree if both are less than h. Thus only the union of
the depth-h hit classes can change the count. At full h alignment
the two hit classes coincide. If every depth-h period exceeds b-a,
each root yields at most two candidates, or one at full alignment.

The older frozen-panel source in the same directory supplies local lifts.
"""
from hashlib import sha256
from collections import Counter
from math import gcd, lcm
from pathlib import Path
from runpy import run_path
from time import perf_counter

PIN = '182d19ab7522036746fcbd3991986e6860d446158d550cdb5ed2f525e881cfa2'


def read_rows():
    path = Path(__file__).with_name('h91_compressed_odd_shell_union.py')
    assert sha256(path.read_bytes()).hexdigest() == PIN
    base = run_path(str(path), run_name='h91_frozen')
    return base,base['active_rows']()


def synchronized_width(rows, depth):
    return lcm(*(T*p**(depth-1) for p,(T,_,_) in rows.items()))


def candidate_steps(base, rows, L, W, a, b, depth):
    """Return a sparse mapping step -> {(prime, side)} and lift work.

    Integer steps are a+1,...,b. W is the positive closed-window width.
    Side 0 is the exiting point, side 1 is the entering point.
    """
    assert W > 0 and a <= b and depth >= 2
    lower = L+a
    upper = L+b-1
    candidates, lifts = {},0
    for p,(T,_,J) in rows.items():
        if W%(T*p**(depth-2)):
            raise ValueError(f'width is not synchronized through depth {depth-1} at {p}')
        period = T*p**(depth-1)
        offsets = (0,W) if W%period else (0,)
        for root in J:
            m = T*p
            for e in range(2,depth):
                if all(lower+(root-offset-lower)%m > upper for offset in offsets):
                    break
                root = base['lift'](p,root,m,e)
                m *= p
                lifts += 1
            else:
                assert m == period
                for side,offset in enumerate(offsets):
                    start = lower+(root-offset-lower)%m
                    for k in range(start,upper+1,m):
                        labels = candidates.setdefault(k-L+1,set())
                        labels.add((p,side))
                        if len(offsets) == 1:
                            labels.add((p,1))
    return candidates,lifts


def reads(base, rows, k):
    return tuple((p,*base['exact_depth'](p,k,1))
                 for p,(T,A,_) in rows.items() if k%T in A)


def bad(base, rows, k):
    return any(v%2 for _,v,_ in reads(base,rows,k))


def extrema(base, rows, L, W, a, b, anchor, depth):
    assert a <= anchor <= b
    candidates,lifts = candidate_steps(base,rows,L,W,a,b,depth)
    changes = {}
    for s in sorted(candidates):
        k = L+s-1
        delta = bad(base,rows,k)-bad(base,rows,k+W)
        if delta:
            changes[s] = delta
    # Normalize the value at anchor to zero and express the answer as runs.
    value = -sum(delta for s,delta in changes.items() if s <= anchor)
    runs = []
    first = a
    for s,delta in changes.items():
        runs.append((first,s-1,value))
        first,value = s,value+delta
    runs.append((first,b,value))
    levels = [value for _,_,value in runs]
    return candidates,changes,runs,(min(levels),max(levels)),lifts


def new_widths(base, rows, k, p):
    """Make an incoming exact-six point and a same-depth flat comparison."""
    depth = 5
    B = synchronized_width(rows,depth)
    T = rows[p][0]
    assert B%(T*p**4) == 0 and B%(T*p**5)
    q = p**6
    f0 = base['literal_w'](k,q)
    f1 = base['literal_w'](k+B,q)
    assert f0%p**5 == f1%p**5 == 0 and f0
    slope = ((f1-f0)//p**5)%p
    t = (-f0//p**5*pow(slope,-1,p))%p
    assert t
    q *= p
    f2 = base['literal_w'](k+B*t,q)
    f3 = base['literal_w'](k+B*(t+p),q)
    assert f2%p**6 == f3%p**6 == 0 and f2 != f3
    j = int(f2 == 0)
    return B,p*B,B*(t+j*p),(slope,t,j)


def main():
    base,rows = read_rows()
    sizes = Counter(len(A) for _,A,_ in rows.values())
    assert sizes == {1:1, 2:94, 4:8}
    assert all(gcd(len(A),T*p) == 1 for p,(T,A,J) in rows.items())
    # A translation stabilizing the roots has orbit length dividing their
    # count and the modulus. The guard above makes the stabilizer trivial
    # at every lift depth, where the root count is unchanged.
    print('root-count histogram',dict(sizes),'common period bits depths 1,2,5',
          [synchronized_width(rows,h).bit_length() for h in (1,2,5)])
    k,p = -614825977997666,1439
    a,b = -123456,234567
    B,flat,turn,digits = new_widths(base,rows,k,p)
    assert (B.bit_length(),digits) == (7089,(19,749,0))
    assert all(T*q**4 > b-a for q,(T,_,_) in rows.items())
    old = reads(base,rows,k)
    assert [(q,v,u) for q,v,u in old if v%2] == [(p,5,159)]
    assert bad(base,rows,k+flat) and not bad(base,rows,k+turn)
    print('frozen width base bits',B.bit_length(),'width selection',digits)
    print('exiting',old,'entering flat',reads(base,rows,k+flat),
          'entering turn',reads(base,rows,k+turn))
    for name,W,depth in (('flat',flat,5),('turn',turn,5),
                         ('partial sync',turn,6)):
        start = perf_counter()
        cand,changes,runs,limits,lifts = extrema(base,rows,k,W,a,b,0,depth)
        assert cand == {1:({(p,1)} if depth == 6 else {(p,0),(p,1)})}
        assert changes == ({} if name == 'flat' else {1:1})
        assert limits == (0,int(name != 'flat'))
        print(name,'width bits',W.bit_length(),'shifts',b-a+1,
              'candidates',cand,'lifts',lifts,'extrema',limits,
              'runs',runs,'seconds',perf_counter()-start)

    original = 2*10**15+1
    n_aligned = sum(original%T == 0 for T,_,_ in rows.values())
    assert n_aligned == 0
    print('original width tame synchronization',n_aligned,'of',len(rows))
    # Real fixed-width control outside the previously swept displacement range.
    k0 = 1000000003000054
    left,right = reads(base,rows,k0),reads(base,rows,k0+original)
    assert left == ((823,1,419),) and not right
    print('unsynchronized actual pair',k0,k0+original,left,right)


if __name__ == '__main__':
    main()

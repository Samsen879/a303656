#!/usr/bin/env python3
"""Finite signed-window CRT boxes for the original H91 three-prime branch.

An ordinary lift row on t=C+K*z starts with v_p >= h on the whole
chart and has one depth-e class C_e modulo p**(e-h). On a finite
window the allowed indicator equals the sum of C_e - C_{e+1} over
the eligible odd depths. The code stores these successive changes
of the indicator. Once the period exceeds the window span, the
class is empty or a singleton. A singleton's literal W is positive,
so its exact valuation resolves the remaining tail in finite depth.
Products of the two signed columns are counted by CRT and floors.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path

PIN = 'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c'
PARENT = 97490515554791269670454631645805380
PERIOD = 701867427457749869777125373912789459


def occ(a,m,lo,hi):
    return (hi-a)//m-(lo-1-a)//m if lo <= hi else 0


def lift_on_chart(src,p,chart,a,m,e):
    C,K = chart
    b = src['child'](p,C+K*a,K*m,e)
    child,rem = divmod(b-C,K)
    assert rem == 0 and child%m == a
    return child,p*m


def layer(src,p,chart,h,e):
    assert h <= e
    a,m = 0,1
    for d in range(h,e):
        a,m = lift_on_chart(src,p,chart,a,m,d)
    return a,m


def column(src,p,chart,h,lo,hi,minimum=3):
    """Return a signed parity indicator on the particular closed window."""
    C,K = chart
    assert h >= 1 and src['read'](C,p,h) == 0
    assert src['pell'](src['S']*K,p**h) == (1,0)
    a,m,e,inside = 0,1,h,0
    terms = []
    while (n := occ(a,m,lo,hi)):
        if n == 1:
            z = lo+(a-lo)%m
            depth,_ = src['v_unit'](C+K*z,p)
            assert depth >= e
            want = int(depth >= minimum and depth%2 == 1)
            if want != inside:
                terms.append((e,a,m,want-inside))
            return terms,('singleton',e,z,depth)
        want = int(e >= minimum and e%2 == 1)
        if want != inside:
            terms.append((e,a,m,want-inside))
        inside = want
        a,m = lift_on_chart(src,p,chart,a,m,e)
        e += 1
    return terms,('empty',e)


def boxes(src,columns):
    out = []
    for choices in product(*columns):
        phase = (0,1)
        sign = 1
        depths = []
        for e,a,m,c in choices:
            phase = src['join'](phase,(a,m))
            if phase is None:
                break
            depths.append(e)
            sign *= c
        else:
            out.append((tuple(depths),*phase,sign))
    return out


def count(boxes,lo,hi):
    return sum(c*occ(a,m,lo,hi) for _,a,m,c in boxes)


def select(boxes,lo,hi,k):
    """1-based selection, with exact nonnegative prefix masses."""
    if not 1 <= k <= count(boxes,lo,hi):
        return None
    a,b = lo,hi
    while a < b:
        middle = (a+b)//2
        if count(boxes,lo,middle) < k:
            a = middle+1
        else:
            b = middle
    assert count(boxes,lo,a-1) == k-1 and count(boxes,lo,a) == k
    return a


def profile(src,chart,z):
    C,K = chart
    return tuple(src['v_unit'](C+K*z,src[name])[0] for name in ('P','Q','R'))


def main():
    path = Path(__file__).with_name('h91_first_joint_odd_veto.py')
    assert sha256(path.read_bytes()).hexdigest() == PIN
    src = run_path(str(path),run_name='h91_fixed_parents')
    src['frozen_controls']()
    p,q,r = (src[name] for name in ('P','Q','R'))
    assert profile(src,(PARENT,PERIOD),0) == (1,3,3)
    # Move into both depth-four children of the original parent.
    offset = []
    for prime in (q,r):
        b = src['child'](prime,PARENT,PERIOD,3)
        offset.append(((b-PARENT)//PERIOD,prime))
    u,step = src['join'](*offset)
    B,K = PARENT+PERIOD*u,PERIOD*step
    assert u == 150353979 and step == q*r
    assert B == 105528560546257062862513912820105325795712741
    assert K == 172381131111123415571549830850933107620189991
    assert profile(src,(B,K),0) == (1,4,4)
    assert K%q**3 == K%r**3 == 0 and K%q**4 and K%r**4

    # Choose a literal center in the r depth-seven class and place the
    # q depth-six hole at the second common depth-five candidate.
    lo,hi = -step*r,step
    rq,mq = layer(src,q,(B,K),4,6)
    rr,mr = layer(src,r,(B,K),4,7)
    center,_ = src['join'](((rq-lo-step)%mq,mq),(rr,mr))
    assert center == 27365445363615756593
    chart = (B+K*center,K)
    C,K = chart
    assert C+K*lo >= 0
    assert C%(811*1621) == 43494 and K%(811*1621) == 0
    assert src['pell'](src['E']+src['S']*C,5039**2) == (10162137,4015466)
    assert src['pell'](src['S']*K,5039**2) == (1,0)
    assert src['v_unit'](C,p) == (1,2760)
    assert src['pell'](src['S']*K,p*p) == (1,0)

    cols,stops = zip(*(column(src,z,chart,4,lo,hi) for z in (q,r)))
    assert stops == (('empty',7),('empty',8))
    cells = boxes(src,cols)
    ledger = {(d1,d2):c*occ(a,m,lo,hi)
              for (d1,d2),a,m,c in cells if occ(a,m,lo,hi)}
    assert ledger == {(5,5):1525,(5,6):-2,(5,7):1,(6,5):-1}
    assert count(cells,lo,hi) == 1523
    assert [select(cells,lo,hi,k) for k in (1,2,1522,1523,1524)] == [
        lo+2*step,lo+3*step,0,step,None
    ]
    assert (profile(src,chart,lo),profile(src,chart,lo+step),
            profile(src,chart,lo+2*step),profile(src,chart,0)) == (
        (1,5,6),(1,6,5),(1,5,5),(1,5,7)
    )
    for pivot in (lo,lo+step,lo+2*step,0):
        a,b = max(pivot-2,lo),min(pivot+2,hi)
        local = boxes(src,[column(src,z,chart,4,a,b)[0] for z in (q,r)])
        assert count(local,a,b) == count(cells,a,b) == sum(
            all(v >= 3 and v%2 for v in profile(src,chart,x)[1:])
            for x in range(a,b+1)
        )

    print('chart t = C + K*z',chart,'signed window',(lo,hi))
    print('columns',list(cols),'stop certificates',stops)
    print('signed box ledger',ledger,'total',count(cells,lo,hi))
    print('first two',select(cells,lo,hi,1),select(cells,lo,hi,2),
          'rank of seven-layer return',count(cells,lo,0))
    for z in (lo,lo+step,lo+2*step,lo+3*step,0,hi):
        print('native z',z,'t',C+K*z,'valuations',profile(src,chart,z))


if __name__ == '__main__':
    main()

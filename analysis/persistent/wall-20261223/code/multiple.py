#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/multiple.py"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import factorial, gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk,root,points
from halves import cut


Q, L, X = 53, 8, 10**9
M = 3*(Q-1)*L


def stream():
    y = cut(X,304)
    ss = lcm(*range(1,y+1))
    for p in range(X+1+(-X)%Q, 2*X+1, Q):
        if p%12 != 11 or p%5 not in (2,3) or ss%(p-1) or not fk.is_prime(p):
            continue
        if min(fk.periods(p))**100 <= p**49:
            continue
        w = root(p,Q)
        if len({pow(pow(w,i,p)-1,Q,p) for i in range(1,Q)}) != Q-1:
            continue
        assert (max(t**v for t,v in fk.factorize(p-1).items()))**1000 <= X**304
        assert pow(3,(p-1)//2,p) == 1 and pow(5,(p-1)//2,p) == p-1
        yield p,w


def cells(p,w,t,c,z):
    h,g,S = points(p,c,z,(pow(w,t,p),p-w))
    assert h == g == Q
    return {((2*a+c[0])%Q,(2*b+c[1])%Q) for a,b in S}


def test_scales():
    # r = 2^512, K = 2^64. The main proof compares powers of r.
    r = 2**512
    K = 2**64
    assert 256*K*r*512 < r*2**256
    assert 128*K*r*512 <= r*r//400
    assert 2**(r.bit_length()*2) < (1 << 2048)
    assert 128*K*2**128 < 2**256
    assert F(2**64,2**256)*512 < F(1,10**10)
    # Small combinatorial analogue. Every 2r-set is tested for pairwise overlap.
    pool = range(24)
    from itertools import combinations
    fixed = set(range(4))
    total = bad = 0
    groups = []
    for p in combinations(pool,4):
        t = frozenset(p)
        total += 1
        bad += int(len(t&fixed) >= 2)
        if all(len(t&s)<2 for s in groups):
            groups.append(t)
    assert bad*len(groups) >= total
    assert all(len(x&y)<2 for x,y in combinations(groups,2))
    print("packing",total,bad,len(groups))


def main():
    test_scales()
    assert sum(F(8**r,factorial(r)) for r in range(21)) > Q*Q
    assert M < Q*(Q-1)//2 and F(2*M,Q*Q)**2*F(25,16) > 1
    assert F(M,Q*(Q-1)-1) < 1 and F(2*M,Q*Q-2) < 1
    assert Q*(Q-1) > 3
    inp = stream()
    off = [(a,b) for a in range(Q) for b in range(Q) if a!=b]
    same = [(a,b) for a in range(Q) for b in range(a+1,Q)]
    axes = [(a,0) for a in range(1,Q)]+[(0,b) for b in range(1,Q)]
    neg,real,opposite,equal = Counter(),Counter(),Counter(),Counter()
    text = ["p,w,copy,negative_slope,z_negative_01,z_positive_01,z_positive_00"]
    pp = []
    for i in range(M):
        p,w = next(inp)
        pp.append(p)
        k,j = divmod(i,3*(Q-1))
        t = j%(Q-1)+1
        z = 0
        if j>=Q-1:
            a,b = axes[j-(Q-1)]
            z = (pow(w,t*a,p)-pow(w,b,p))%p
            assert z
        v = cells(p,w,t,(0,1),z)
        u = cells(p,w,1,(0,1),z)
        assert {(t*a%Q,b) for a,b in v} == u
        neg.update(v)
        real.update(u)
        a,b = off[i-1]
        z_op = (pow(w,a,p)-pow(w,b,p))%p if i else 0
        v = cells(p,w,1,(0,1),z_op)
        assert v == ({(a,b)} if i else {(a,a) for a in range(Q)})
        opposite.update(v)
        a,b = same[i]
        z_same = (pow(w,a,p)+pow(w,b,p))%p
        v = cells(p,w,1,(0,0),z_same)
        assert v == {(a,b),(b,a)}
        equal.update(v)
        # Affine change on the first coordinate verifies all labels at once.
        for c in (0,1):
            a1 = [(t*(2*a+c)-c)*pow(2,-1,Q)%Q for a in range(Q)]
            assert len(set(a1))==Q
            assert all(pow(pow(w,t,p),2*a+c,p) == pow(w,2*b+c,p) for a,b in enumerate(a1))
        text.append(",".join(map(str,(p,w,k,t,z,z_op,z_same))))
    assert len(set(pp)) == M
    assert sorted(Counter(neg.values()).items()) == [(L, Q*Q-1),(L*(Q-1),1)]
    assert len(opposite) == Q+M-1 and len(equal)==2*M
    data = ("\n".join(text)+"\n").encode()
    path = Path(__file__).with_name("receipts")/"multiple.csv"
    if sys.argv[1:] == ["--write"]:
        path.write_bytes(data)
    assert path.read_bytes()==data
    print("labels",len(pp),min(pp),max(pp),"sha256",sha256(data).hexdigest())
    for name,c in [("negative",neg),("positive same",real),("positive opposite",opposite),
                   ("positive equal",equal)]:
        print(name,len(c),sorted(Counter(c.values()).items()))


if __name__ == "__main__":
    main()

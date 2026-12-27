#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/twin_panel.py"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, points, root


Q = 257
X = 10**9
M = 3*(Q-1)


def candidates():
    start = X+1 + (-X) % Q
    while start % 60 != 47:
        start += Q
    for p in range(start,2*X+1,60*Q):
        if not fk.is_inert(p):
            continue
        if any((q**k)**1000 > X**453 for q,k in fk.factorize(p-1).items()):
            continue
        if min(fk.periods(p))**100 <= p**49:
            continue
        w = root(p,Q)
        if len({pow(pow(w,i,p)-1,Q,p) for i in range(1,Q)}) != Q-1:
            continue
        yield p,w


def cells(p,w,t,c,z):
    h,g,S = points(p,c,z,(pow(w,t,p),p-w))
    assert h == g == Q
    return {(2*a+c[0])%Q*Q+(2*b+c[1])%Q for a,b in S}


def main():
    assert fk.is_prime(Q) and M <= Q*(Q-1)//2
    records = ["p,w,negative_slope,z_negative_01,z_positive_01,z_positive_00"]
    stream = candidates()
    extra = [(i,0) for i in range(1,Q)]+[(0,i) for i in range(1,Q)]
    off = [(i,j) for i in range(Q) for j in range(Q) if i!=j]
    halves = [(i,j) for i in range(Q) for j in range(i+1,Q)]
    neg,actual,pos,even = Counter(),Counter(),Counter(),Counter()
    pp = []
    for k in range(M):
        p,w = next(stream)
        pp.append(p)
        assert p % 60 == 47 and (p-1) % (2*Q) == 0
        assert pow(3,(p-1)//2,p) == 1 == pow(w,(p-1)//2,p)
        assert pow(5,(p-1)//2,p) == p-1 == pow(p-w,(p-1)//2,p)
        t = k%(Q-1)+1
        z = 0
        if k>=Q-1:
            a,b = extra[k-Q+1]
            z = (pow(w,t*a,p)-pow(w,b,p))%p
            assert z
        bad = cells(p,w,t,(0,1),z)
        same = cells(p,w,1,(0,1),z)
        assert {((i//Q*t)%Q)*Q+i%Q for i in bad} == same
        assert len(bad) == (1 if z else Q)
        neg.update(bad)
        actual.update(same)
        a,b = off[k-1]
        y = (pow(w,a,p)-pow(w,b,p))%p if k else 0
        hit = cells(p,w,1,(0,1),y)
        if k:
            assert hit == {a*Q+b}
        else:
            assert hit == {i*Q+i for i in range(Q)}
        pos.update(hit)
        a,b = halves[k]
        v = (pow(w,a,p)+pow(w,b,p))%p
        assert v
        plus = cells(p,w,1,(0,0),v)
        assert plus == {a*Q+b,b*Q+a}
        even.update(plus)
        for c in (0,1):
            perm = {(t*(2*a+c)-c)*pow(2,-1,Q)%Q for a in range(Q)}
            assert len(perm) == Q
            assert all(pow(pow(w,t,p),2*a+c,p) == pow(w,2*((t*(2*a+c)-c)
                       *pow(2,-1,Q)%Q)+c,p) for a in range(Q))
        records.append(",".join(map(str,[p,w,t,z,y,v])))
    assert len(set(pp)) == M
    assert sorted(Counter(neg.values()).items()) == [(1,Q**2-1),(Q-1,1)]
    assert len(pos) == Q+M-1 and len(even) == 2*M
    assert len(actual) <= len(pos)
    for name, obj in [("negative 01",neg),("positive same targets",actual),
                      ("positive max 01",pos),("positive max 00",even)]:
        print(name,len(obj), sorted(Counter(obj.values()).items()))
    data = ("\n".join(records)+"\n").encode()
    path = Path(__file__).with_name("receipts")/"twin_panel.csv"
    if sys.argv[1:] == ["--write"]:
        path.write_bytes(data)
    assert path.read_bytes() == data
    print("range",min(pp),max(pp),"rows",len(records)-1,"sha256",
          sha256(data).hexdigest(),"PASS")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/last_axis.py"""
import csv
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, root, points
from twin_panel import cells


def powers():
    v = F(1, 1000)
    assert v*v < v/12 and (56+F("2.2"))*v < F(".5")
    assert 23-F("1.5")-F("2.1")-12 == F("7.4")
    assert 23-18-F(".75") == F("4.25")
    assert F("3.5")-F(".75") == F("2.75") > F("2.5") > F("2.3")
    assert F(".5")+(F(".75")+72+F("4.4"))*v < 1
    assert F("3.75")+F("2.2")-(9-F("2.2")) == -F(".85")
    assert 24+F("2.2") < 27 < 28-F(".1")
    assert F(".5")+24*v-F(2,3) < -F(".1")
    assert F(".001")+F(9,200**2) < F(".007")/5
    assert F(".85")*F(".04") > F(".03")
    assert F(7,120) > F(25,430)
    assert F(25**2,1300) < F(1,2)
    assert F(25,60) < F(".85")/2 and F(25,128) < F(".85")*F(".24")
    assert F(".9771")**2/F(".99")+2*5000**6*F("1e-35")+F("2e-5") < F(".965")
    print("power margins and payment OK")


def box(q, r):
    return {(-j*pow(i, -1, q))%q
            for i in range(1, r+1) for j in range(-r, r+1) if j}


def witness(q):
    # For every unit slope, find an integral primitive witness.
    n = isqrt(q)
    largest = 0
    for s in range(1, q):
        i, j = min(((i, j) for i in range(1, n+1) for j in range(-n, n+1)
                    if (s*i+j)%q == 0 and gcd(i,j)==1), key=lambda w:max(map(abs,w)))
        largest = max(largest, abs(i), abs(j))
    assert box(q, n) == set(range(1, q))
    print(q, "smallest radius meeting all slopes", largest)


def single():
    q = 257
    path = Path(__file__).with_name("receipts")/"twin_panel.csv"
    assert sha256(path.read_bytes()).hexdigest() == (
        "8a02dc591a7673dad1fa8bae582a297b52490c997a92e5820e5960a7f1da33a9")
    with path.open(encoding="utf-8") as stream:
        rows = [(int(r["p"]), int(r["w"])) for r in csv.DictReader(stream)]
    assert len(rows) == len(set(p for p,_ in rows)) == 3*(q-1)
    for p, w in rows:
        assert fk.is_inert(p) and fk.order(w,p) == q
        assert len({pow(pow(w,j,p)-1,q,p) for j in range(1,q)}) == q-1
    extra = [(a,0) for a in range(1,q)] + [(0,b) for b in range(1,q)]
    m = len(rows)
    for r in range(1,isqrt(q)+1):
        reserved = box(q,r)
        unseen = sorted(set(range(1,q))-reserved)
        if len(unseen)<2:
            print("radius",r,"unseen",len(unseen))
            continue
        # All singleton rows use marker 1, which is in reserved.
        tagged = [k+1 if k<q-1 else 1 for k in range(m)]
        changed = [s if s in reserved else unseen[0] for s in tagged]
        L = len(set(changed))
        cap = 1+(q-1)*L+m-L
        assert cap < q*q and len(unseen) >= 2
        assert all((s in reserved and t==s) or not ({s,t} & reserved)
                   for s,t in zip(tagged,changed))
        if r not in (1,5,10,14,15):
            continue
        away = ((i,j) for i in range(q) for j in range(q)
                if all((t*i-j)%q for t in set(changed)))
        negative, same, optimal, even, used = set(), set(), set(), set(), set()
        for k, ((p,w),s,t) in enumerate(zip(rows,tagged,changed)):
            z = 0
            if k >= q-1:
                i,j = extra[k-q+1]
                z = (pow(w,i,p)-pow(w,j,p))%p
                assert z and s==t==1
            negative.update(cells(p,w,s,(0,1),z))
            same.update(cells(p,w,t,(0,1),z))
            if t not in used:
                used.add(t)
                y = 0
            else:
                i,j = next(away)
                y = (pow(w,t*i,p)-pow(w,j,p))%p
                assert y
            optimal.update(cells(p,w,t,(0,1),y))
            # Distinct unused pairs in the involution (A,B) -> (B/t,tA).
            inv = pow(t,-1,q)
            for index in range(q*q):
                i,j = divmod(index,q)
                swap = (inv*j%q)*q+t*i%q
                if swap!=index and index not in even and swap not in even:
                    y = (pow(w,t*i,p)+pow(w,j,p))%p
                    hit = cells(p,w,t,(0,0),y)
                    assert hit == {index,swap}
                    even.update(hit)
                    break
            else:
                raise AssertionError("unfilled row")
        assert (len(negative),len(same),len(optimal),len(even)) == (
            q*q, 1+(q-1)*(L+2), cap, 2*m)
        # On this one-block panel run the actual kernel at delta=1/5.
        alpha = F(len(same),q*q)
        bad_cost = max(0,alpha-F(1,5))/F(4,5)
        delta_rows = q-1-L
        difference = F(q-1,q*q)*delta_rows
        assert 1-alpha == difference
        assert 1-bad_cost <= F(5,4)*difference
        if r==15:
            assert 1-bad_cost == F(5,4)*difference == F(320,66049)
            print("one changed row, equality",1-bad_cost)
        print("radius, protected slopes, changed labels, sizes -, same, +01, +00:",
              r,len(reserved),q-1-L,len(negative),len(same),len(optimal),len(even))


def lower():
    p, d, q, low = 358667, 1309, 17, 77
    assert fk.is_inert(p) and (p-1)%(2*d)==0 and d*d>p and low*q==d
    w = root(p,d)
    left, right = sorted(set(range(1,q))-box(q,3))
    s,t = [next(i for i in range(1,d) if i%low==2 and i%q==k)
           for k in (left,right)]
    assert s!=t and gcd(s,d)==gcd(t,d)==1
    checks = 0
    for i in range(-4,5):
        for j in range(-4,5):
            ords = [fk.order(pow(pow(w,b,p),2*i,p)*pow(p-w,2*j,p)%p,p)
                    for b in (s,t)]
            assert ords == [d//gcd(d,b*i+j) for b in (s,t)]
            if max(abs(i),abs(j))<=3:
                assert ords[0]==ords[1]
            checks += ords[0]!=ords[1]
    assert checks
    # For every named state (a,b) mod low, verify all output multiplicities
    # by a child permutation. Also compute actual zero fibres for another p'.
    ratio = t*pow(s,-1,d)%d
    for c in fk.CLASSES:
        Y = [pow(p-w,2*b+c[1],p) for b in range(d)]
        u = [pow(pow(w,s,p),2*a+c[0],p) for a in range(d)]
        v = [pow(pow(w,t,p),2*a+c[0],p) for a in range(d)]
        perm = [((ratio*(2*a+c[0])-c[0])*pow(2,-1,d))%d for a in range(d)]
        assert sorted(perm)==list(range(d)) and all((a-b)%low==0 for a,b in enumerate(perm))
        assert all((v[a]+y)%p==(u[perm[a]]+y)%p for a in range(d) for y in Y)
    d2 = q*7
    p2 = next(x for x in range(2*d2+1,d2*d2,2*d2)
              if x%60==47 and fk.is_inert(x))
    w2 = root(p2,d2)
    def zeros(P,D,W,S):
        h,g,pts = points(P,(0,1),0,(pow(W,S,P),P-W))
        assert h==g==D and len(pts)==D
        return {(a+i,b+j) for a,b in pts for i in range(0,d,D) for j in range(0,d,D)}
    minus, plus, fixed = zeros(p,d,w,s), zeros(p,d,w,t), zeros(p2,d2,w2,t)
    assert plus<=fixed and len(minus & fixed)==low
    assert len(minus|fixed)-len(plus|fixed)==d-low
    # In these two examples the only terminal round is 17. At earlier
    # rounds there are no bad children, hence the lower state is Haar.
    def counts(S):
        hist = [0]*(low*low)
        for a,b in S:
            hist[(a%low)*low+b%low] += 1
        return hist
    left_count = counts(minus)
    right_count = counts(plus)
    assert left_count==right_count
    old = counts(plus|fixed)
    new = counts(minus|fixed)
    assert max(old)*5 < q*q and max(new)*5 < q*q
    # At each state the good children are uniform. This is also the
    # increment for any subsequently inserted events computed on this law.
    mass = sum((F(y-x,q*q-x) for x,y in zip(old,new)),F(0))/low**2
    bound = F(5,4)*F(len(minus-fixed),d*d)
    assert 0<mass<=bound
    print("conditional mass and terminal bound",mass,bound)
    print("D, s-, s+, p2, tested cells, order discrepancies at 4, unions -/+:",
          d,s,t,p2,4*d*d,checks,len(minus|fixed),len(plus|fixed))


if __name__ == "__main__":
    powers()
    for q in (17,53,257):
        witness(q)
    lower()
    single()
    print("PASS")

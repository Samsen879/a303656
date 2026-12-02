#!/usr/bin/env python3
from argparse import ArgumentParser
from hashlib import sha256
from heapq import heapify, heappop, heappush
from pathlib import Path
from runpy import run_path

def main():
    p=ArgumentParser()
    for n in ("s1434","s3074","s3087"):
        p.add_argument(n,type=Path)
    a=p.parse_args()
    assert sha256(a.s3074.read_bytes()).hexdigest()=="f605a9efebfbeb784f54cfe3014c35cdfb21bc86fb1ca04282e95f7d1e692f41"
    assert sha256(a.s3087.read_bytes()).hexdigest()=="fad3a697e8bdcba4325ed3ce8c7abfa5e2e6834494cd7235c8ec02c42cd70345"
    base,par=map(lambda f:run_path(str(f)),(a.s3074,a.s3087))
    _,density,raw=base["read_components"](a.s1434.resolve())
    c=run_path(str(a.s1434/"base_plane_verify.py"))
    R,M=c["R"],c["M"]
    rows=par["reconstruct_rows"](raw,R,M)
    L,U=par["L"],par["U"]
    width=U-L+1
    stop=11939974
    assert 586413696<width*density<586413697
    count,lift=par["count_class"],par["next_lift"]
    strips=[(L,L+stop-1),(U+1,U+stop)]
    assert sum(len(J) for _,_,J in rows.values())==221
    for prime,(T,A,J) in rows.items():
        for x in J:
            b=lift(prime,x,T*prime,2,R,M)
            assert all(count(b,T*prime**2,lo,hi)==0 for lo,hi in strips)
    C=par["depth_two_components"](rows)
    def exact(h):
        z=base["window_mean"](C,L+h,U+h)*width
        assert z.denominator==1
        return int(z)-par["parity_correction"](rows,L+h,U+h,R,M)[1]
    center=exact(0)
    assert center==586413615
    checks={3309353:586413445,10000000:586413520,stop-1:586413696,stop:586413697}
    fail=[bytearray(stop+1),bytearray(stop+1)]
    events=bytearray(stop+1)
    heap=[]
    for side,(lo,_) in enumerate(strips):
        for prime,(T,A,J) in rows.items():
            for x in A:
                d=(x-lo)%T+1
                if d<=stop: heap.append((d,side,prime))
                for h in range(d,stop+1,T):
                    events[h]=1
                    if (lo+h-1)%(prime*T) not in J:
                        fail[side][h]=1
    value=minimum=center
    firstmin=0
    changed=0
    for h in range(1,stop+1):
        delta=fail[0][h]-fail[1][h]
        changed+=delta!=0
        value+=delta
        if value<minimum: minimum,firstmin=value,h
        if h in checks: assert value==checks[h]
        assert (value>=586413697)==(h==stop)
    assert (minimum,firstmin)==(586413445,3309353)
    assert sum(events)==2690651 and changed==2528260
    heapify(heap)
    value,prev,seen,changed=center,0,0,0
    while heap:
        h=heap[0][0]
        for x,v in checks.items():
            if prev<x<h: assert value==v
        sides=[0,0]
        while heap and heap[0][0]==h:
            _,side,prime=heappop(heap)
            T,A,J=rows[prime]
            if (strips[side][0]+h-1)%(prime*T) not in J:
                sides[side]=1
            if h+T<=stop: heappush(heap,(h+T,side,prime))
        delta=sides[0]-sides[1]
        changed+=delta!=0
        value+=delta
        seen+=1
        prev=h
        if h in checks: assert value==checks[h]
        assert (value>=586413697)==(h==stop)
    assert (seen,changed)==(2690651,2528260)
    p=28579
    leaving,entering=L+stop-1,U+stop
    assert leaving==-320964784 and entering==344955842
    assert [q for q,(T,A,J) in rows.items() if leaving%T in A]==[p]
    T,A,J=rows[p]
    assert T==1429 and leaving%T==48
    assert all(entering%T not in A for T,A,J in rows.values())
    assert par["W"](par["pell"](2*(R+M*leaving),p*p)[1])%(p*p)==24142*p
    for h in (stop-1,stop):
        assert exact(h)==checks[h]
        print(h,L+h,U+h,checks[h])
    print("Both sweeps, both disjoint deeper-lift strips, and the CRT endpoints agree.")

if __name__=="__main__":
    main()

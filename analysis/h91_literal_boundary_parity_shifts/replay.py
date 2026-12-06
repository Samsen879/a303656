#!/usr/bin/env python3
from heapq import heapify, heappop, heappush

def updates(rows, odd3, L, U, sign, span):
    origins = (L-1, U) if sign == 1 else (L, U+1)
    heap = []
    for side, origin in enumerate(origins):
        for p, (T, roots, _) in rows.items():
            for a in roots:
                d = 1 + (sign*(a-origin)-1) % T
                if d <= span:
                    heap.append((d, side, p))
    heapify(heap)

    while heap:
        d = heap[0][0]
        passes = [1, 1]
        while heap and heap[0][0] == d:
            _, side, p = heappop(heap)
            T, _, first = rows[p]
            k = origins[side] + sign*d
            if k % (p*T) not in first or k in odd3.get(p, ()):
                passes[side] = 0
            if d+T <= span:
                heappush(heap, (d+T, side, p))
        yield sign*d, sign*(passes[1]-passes[0])

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from runpy import run_path

def main():
    parser = ArgumentParser()
    parser.add_argument("s1434",type=Path)
    parser.add_argument("s3074",type=Path)
    parser.add_argument("s3087",type=Path)
    a = parser.parse_args()
    assert sha256(a.s3074.read_bytes()).hexdigest()=="f605a9efebfbeb784f54cfe3014c35cdfb21bc86fb1ca04282e95f7d1e692f41"
    assert sha256(a.s3087.read_bytes()).hexdigest()=="fad3a697e8bdcba4325ed3ce8c7abfa5e2e6834494cd7235c8ec02c42cd70345"
    base, par = (run_path(str(p)) for p in (a.s3074,a.s3087))
    _,density,raw=base["read_components"](a.s1434.resolve())
    c=run_path(str(a.s1434/"base_plane_verify.py"))
    R,M=c["R"],c["M"]
    rows=par["reconstruct_rows"](raw,R,M)
    L,U=par["L"],par["U"]
    width=U-L+1
    lo,hi=L-10**7,U+10**7
    count=par["count_class"]
    lift=par["next_lift"]
    odd3={}
    for p,(T,A,J) in rows.items():
        m=T*p
        for x in J:
            if not count(x,m,lo,hi):
                continue
            b=lift(p,x,m,2,R,M)
            if not count(b,m*p,lo,hi):
                continue
            c=lift(p,b,m*p,3,R,M)
            assert count(c,m*p*p,lo,hi)==0
            odd3.setdefault(p,set()).update(b+m*p*j for j in range((lo-1-b)//(m*p)+1,(hi-b)//(m*p)+1))
    assert len(set().union(*odd3.values()))==31
    assert {(p,k) for p, ks in odd3.items() for k in ks if k<L or k>U or abs(k-L)<10**7 or abs(k-U)<10**7} == {
        (823,-338825050),(823,328596033),(839,323792342),(2203,324444950)}
    assert 586413696<width*density<586413697
    C=par["depth_two_components"](rows)
    def exact(h):
        x=base["window_mean"](C,L+h,U+h)*width
        assert x.denominator==1
        return int(x)-par["parity_correction"](rows,L+h,U+h,R,M)[1]
    center=exact(0)
    assert center==586413615
    target={-8681701:586413696,-8681702:586413697,3309353:586413445,10000000:586413520}
    observed={}
    mini=maxi=center
    events={}
    for sign in (-1,1):
        value,prev,n=center,0,0
        for h,delta in updates(rows,odd3,L,U,sign,10**7):
            n+=1
            for t in target:
                if prev<t*sign<h*sign:
                    observed[t]=value
            value+=delta
            if h in target:
                observed[h]=value
            if value>=586413697:
                assert h==-8681702 and sign==-1
                break
            mini=min(mini,value)
            maxi=max(maxi,value)
            prev=h*sign
        else:
            for t in target:
                if prev<t*sign<=10**7:
                    observed[t]=value
        events[sign]=n
    assert events=={-1:1956287,1:2253430}
    assert (mini,maxi)==(586413445,586413696)
    assert observed==target
    for h,k in target.items():
        assert exact(h)==k
        print(h,L+h,U+h,k)
    assert all(-341586459%T not in A for T,A,J in rows.values())
    assert [p for p,(T,A,J) in rows.items() if 324334167%T in A]==[823]
    assert par["W"](par["pell"](2*(R+M*324334167),823**2)[1])%823**2==434*823
    print("Literal sweep and four independent full-window controls passed.")

if __name__=="__main__":
    main()

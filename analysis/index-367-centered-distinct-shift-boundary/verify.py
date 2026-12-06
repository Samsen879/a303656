#!/usr/bin/env python3
"""Finite Gaussian off-diagonal, physical endpoints, and shared-height checks."""
import argparse
import json
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1
from hashlib import sha1
from itertools import product
from math import isqrt
from pathlib import Path
from pathlib import Path

Q=5
CUTS=(F(55,4),F(14),F(111,4),F(28))
TOP=56
LABELS=Counter(3**c+5**d for c,d in product(range(7),range(5)) if 3**c+5**d<=TOP)
R=Counter(a*a+b*b for a in range(-isqrt(TOP),isqrt(TOP)+1)
          for b in range(-isqrt(TOP-a*a),isqrt(TOP-a*a)+1))
NU=[F(sum((a*a+b*b-i)%Q==0 for a,b in product(range(Q),repeat=2)),Q) for i in range(Q)]
SHIFTS=tuple(sorted(LABELS))


def response(n,s):
    return R[n-s]


def height(n,s):
    return NU[(n-s)%Q] if n>=s else F(0)


def cells(points):
    return [[n for n in points if n%Q==a] for a in range(Q)]


def cov(points,test):
    out=Counter()
    for cell in cells(points):
        if not cell:
            continue
        means={s:F(sum(test(n,s) for n in cell),len(cell)) for s in SHIFTS}
        for s,t in product(SHIFTS,repeat=2):
            out[s,t]+=sum((test(n,s)-means[s])*(test(n,t)-means[t]) for n in cell)
    return out


def total(matrix,same):
    return sum(LABELS[s]*LABELS[t]*matrix[s,t] for s,t in product(SHIFTS,repeat=2)
               if (s==t)==same)


def check_raw_and_height(X):
    N=list(range(X//1+1,(2*X)//1+1))
    A,B=cov(N,response),cov(N,height)
    raw_diag=F(0)
    parts={key:Counter() for key in ("clock","height","mean_error","raw_error")}
    for a,cell in enumerate(cells(N)):
        if not cell:
            continue
        count=len(cell)
        assert count==((2*X-a)//Q-(X-a)//Q)
        K={s:NU[(a-s)%Q] for s in SHIFTS}
        length={s:(2*X-a)//Q-(max(X//1,s-1)-a)//Q for s in SHIFTS}
        length={s:max(0,v) for s,v in length.items()}
        assert all(v==sum(n>=s for n in cell) for s,v in length.items())
        error={s:sum(response(n,s) for n in cell)-K[s]*length[s] for s in SHIFTS}
        for s,t in product(SHIFTS,repeat=2):
            key=(s,t)
            C0=K[s]*K[t]*length[max(s,t)]
            B0=C0-K[s]*K[t]*F(length[s]*length[t],count)
            actual_raw=sum(response(n,s)*response(n,t) for n in cell)
            parts["clock"][key]+=C0
            parts["height"][key]+=B0
            parts["raw_error"][key]+=actual_raw-C0
            parts["mean_error"][key]+=F(K[s]*length[s]*error[t]
                                         +K[t]*length[t]*error[s]+error[s]*error[t],count)
            if s==t:
                raw_diag+=LABELS[s]**2*actual_raw
    assert B==parts["height"]
    for s,t in product(SHIFTS,repeat=2):
        key=(s,t)
        assert A[key]==B[key]+parts["raw_error"][key]-parts["mean_error"][key]
        if min(s,t)<=N[0]:
            assert B[key]==0

    true_off=total(A,False)
    counted_by_label=total(A,True)-sum(LABELS[s]*A[s,s] for s in SHIFTS)
    clock_diag,clock_off=total(B,True),total(B,False)
    wrong_clock=clock_diag+clock_off-total(parts["clock"],True)
    values=(true_off,raw_diag,total(A,True),4*A[28,28],clock_off,clock_diag,4*B[28,28],wrong_clock)
    print(f"X={X}, cuts=({N[0]-1},{N[-1]}], N={len(N)}")
    print("  actual off, raw group diag, centered group diag, centered 28:",*values[:4])
    print("  height off, height group diag, height 28, raw-diagonal subtraction:",*values[4:])
    return N,A,B,counted_by_label,values


def update(old,new,test,key):
    s,t=key
    gone,added=set(old)-set(new),set(new)-set(old)
    assert len(gone)==len(added)==1
    lo,hi=next(iter(gone)),next(iter(added))
    assert lo%Q!=hi%Q
    lower=[n for n in old if n%Q==lo%Q]
    upper=[n for n in old if n%Q==hi%Q]
    assert len(lower)>1 and upper

    def diff(cell,n,h):
        return test(n,h)-F(sum(test(m,h) for m in cell),len(cell))

    remove=-F(len(lower),len(lower)-1)*diff(lower,lo,s)*diff(lower,lo,t)
    append= F(len(upper),len(upper)+1)*diff(upper,hi,s)*diff(upper,hi,t)
    return remove,append


def verify():
    assert LABELS[28]==2 and 28==3+25==27+1 and R[0]==1
    results=[check_raw_and_height(X) for X in CUTS]
    N,A,B,excess,values=results[1]
    assert values[0]==F(-1072,3) and values[3]==F(8,3)
    assert values[4:7]==(F(96,25),F(874,75),F(216,25))
    assert excess==F(4,3) and values[7]==F(-7301,75)
    assert sum(response(n,26)*response(n,28) for n in N)==4==R[2]
    assert B[26,28]==F(24,25)
    assert results[0][-1][4]==0 and results[3][-1][6]==0

    for i in (0,2):
        n0,a0,b0,*_=results[i]
        n1,a1,b1,*_=results[i+1]
        for test,m0,m1 in ((response,a0,a1),(height,b0,b1)):
            for s,t in product(SHIFTS,repeat=2):
                assert sum(update(n0,n1,test,(s,t)))==m1[s,t]-m0[s,t]
        print("  atom move",sorted(set(n0)-set(n1)),sorted(set(n1)-set(n0)),
              "actual (26,28) remove/add",update(n0,n1,response,(26,28)))
    print("PASS exact off-diagonal blocks, physical clocks, both endpoint updates")


def authenticate(directory):
    data=json.loads(Path(__file__).with_name("ANCHORS.json").read_bytes())
    for p in data["sources"]:
        raw=(directory/p["replay_filename"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==p["git_blob"]


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir",type=Path)
    args=parser.parse_args()
    if args.source_dir is not None:
        authenticate(args.source_dir)
    verify()

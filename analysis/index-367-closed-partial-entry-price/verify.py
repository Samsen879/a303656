#!/usr/bin/env python3
"""Anchor-based finite price for the #3511 height term only."""
import argparse
import json
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1
from hashlib import sha1
from itertools import product
from pathlib import Path
from pathlib import Path


def powers(p,end):
    xs=[]
    y=1
    while y<=end:
        xs.append(y)
        y*=p
    return xs


def geom(p,end):
    n=len(powers(p,end))
    return n,(p**n-1)//(p-1)


def anchors(X,p):
    seq=powers(p,2*X)
    low=[v for v in seq if X/2<v<=X]
    high=[v for v in seq if X<v<=2*X]
    assert len(low)<=1 and len(high)<=1
    return (low[0] if low else None,high[0] if high else None)


def closed(X,A):
    B=0
    DX=F(0)
    for b,c in ((3,5),(5,3)):
        low,high=A[b]
        if high:
            count,weight=geom(c,2*X-high)
            B+=count
            DX+=weight
        if low:
            n1,z1=geom(c,X)
            n0,z0=geom(c,X-low)
            B+=n1-n0
            DX+=(low-X)*(n1-n0)+z1-z0
    if A[3][0] and A[5][0]:
        B-=1
        DX-=A[3][0]+A[5][0]-X
    return B,DX/X


def labels(X,A):
    pairs=set()
    for b,c in ((3,5),(5,3)):
        for v in A[b]:
            if v is not None:
                for w in powers(c,2*X-v):
                    if X<v+w:
                        pairs.add((v,w) if b==3 else (w,v))
    return sorted(pairs)


def bridge(u,v):
    return min(u,v)-u*v


def certificate(X,Q):
    assert 1<=Q<=X/2
    A={b:anchors(X,b) for b in (3,5)}
    pairs=labels(X,A)
    B,D=closed(X,A)
    h={0:F(0),3:F(0),5:F(0)}
    for b in (3,5):
        if A[b][1]:
            h[b]=(A[b][1]-X)/X
    group=Counter()
    mixed=Counter()
    dist=Counter()
    for a,b in pairs:
        i=3 if a>X else 5 if b>X else 0
        group[i]+=1
        mixed[i,a+b]+=1
        dist[a+b]+=abs((a+b-X)/X-h[i])
    m=Counter(a+b for a,b in pairs)
    assert B==len(pairs) and D==sum(dist.values())<=F(11,2)
    common={(i,j):sum(mixed[i,s]*mixed[j,s] for s in m) for i,j in product(h,repeat=2)}
    main=sum(bridge(h[i],h[j])*(group[i]*group[j]-common[i,j]) for i,j in product(h,repeat=2))
    # True endpoints and the exact residues in each nonempty cell.
    left,right=X//1,(2*X)//1
    N=right-left
    ns=[(right-a)//Q-(left-a)//Q for a in range(Q)]
    assert sum(ns)==N and ns[0]>0 and min(ns)>0
    rho=Counter((a*a+b*b)%Q for a,b in product(range(Q),repeat=2))
    nu=[F(rho[a],Q) for a in range(Q)]
    nu_l2=sum(z*z for z in nu)/Q
    cost=F(0)
    for a,n in enumerate(ns):
        ts={s:F((s-1-a)//Q-(left-a)//Q,n) for s in m}
        assert all(0<=u<=1 for u in ts.values())
        cost+=n*sum(m[s]*m[t]*nu[(a-s)%Q]*nu[(a-t)%Q]*bridge(ts[s],ts[t])
                    for s,t in product(m,repeat=2) if s!=t)
    cost/=N
    floor_error=F(4,min(ns))*(B*B-sum(v*v for v in m.values()))
    weight=F(Q*max(ns),N)*nu_l2
    error=2*sum((B-m[s])*dist[s] for s in m)
    ceiling=weight*(main+error+floor_error)
    assert cost<=ceiling
    print(f"X={X}, Q={Q}, endpoints={(left,right)}, N={N}, B={B}")
    print(f"  anchor counts {dict(sorted(group.items()))}, cross common shifts={common[3,5]}")
    print(f"  D={D}, anchor term={main}, linear error={error}, floor error={floor_error}")
    print(f"  actual height={cost}, priced ceiling={ceiling}")
    return A,B,D,main,common,cost,ceiling


def check():
    # Only closure formulas plus the 21 entering labels; no physical-point scan.
    X=F(3**30)+F(1,2)
    assert 5**20<3**30<X< F(5**21,2)<F(3**31,2)
    A,B,D,main,common,cost,ceiling=certificate(X,1)
    assert A=={3:(3**30,None),5:(None,None)} and B==21 and main==0
    assert ceiling<F(24)<F(B*(B-1),4)
    lower=3**30+5**19
    upper=F(5**21,2)
    assert 2*5**20<3**30<lower<upper<F(3**31,2)
    assert upper-3**30<5**20
    assert labels(F(lower),{p:anchors(F(lower),p) for p in (3,5)})==[(3**30,5**20)]
    assert labels(upper-F(1,4),{p:anchors(upper-F(1,4),p) for p in (3,5)})==[(3**30,5**20)]
    print(f"single-entry range [{lower},{upper}): distinct-value height=0")
    # Two different anchor groups have the same literal numerical shift 28.
    X=F(61,4)
    A,B,D,main,common,cost,ceiling=certificate(X,3)
    assert B==3 and common[3,5]==common[5,3]==1
    assert (27,1) in labels(X,A) and (3,25) in labels(X,A)
    # Obstruction to a uniform linear-in-B charge. At this window the 3
    # anchor is X*3/2 and the selected labels lie in the middle band.
    X=2*3**29
    first_count=len(powers(5,F(X,8)))
    A,B,D,main,common,cost,ceiling=certificate(F(X),1)
    assert A[3][1]==3**30
    lb=F(3,16)*first_count*(first_count-1)
    assert cost>=lb
    print(f"middle-band obstruction: {first_count} labels force height >= {lb}")
    print("PASS exact multiplicity, closed entry sums, and scoped lower control")


def authenticate(directory):
    data=json.loads(Path(__file__).with_name("ANCHORS.json").read_bytes())
    for p in data["sources"]:
        raw=(directory/p["replay_filename"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==p["git_blob"]


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir",type=Path)
    opts=parser.parse_args()
    if opts.source_dir is not None:
        authenticate(opts.source_dir)
    check()

#!/usr/bin/env python3
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from runpy import run_path

P3074 = "f605a9efebfbeb784f54cfe3014c35cdfb21bc86fb1ca04282e95f7d1e692f41"
P3087 = "fad3a697e8bdcba4325ed3ce8c7abfa5e2e6834494cd7235c8ec02c42cd70345"

def main():
    p=ArgumentParser()
    for name in ("s1434","s3074","s3087"):
        p.add_argument(name,type=Path)
    op=p.parse_args()
    assert sha256(op.s3074.read_bytes()).hexdigest()==P3074
    assert sha256(op.s3087.read_bytes()).hexdigest()==P3087
    base,par=(run_path(str(f)) for f in (op.s3074,op.s3087))
    _,_,raw=base["read_components"](op.s1434.resolve())
    source=run_path(str(op.s1434/"base_plane_verify.py"))
    R,M=source["R"],source["M"]
    rows=par["reconstruct_rows"](raw,R,M)
    components=par["depth_two_components"](rows)
    lo,hi=-10**12,10**12
    width=hi-lo+1
    upper=base["window_mean"](components,lo,hi)*width
    assert upper==base["window_mean"](components,lo,hi,ascending=True)*width
    assert upper==1761212070084
    count,lift=par["count_class"],par["next_lift"]
    def physical(a,m):
        return (a+m*i for i in range((lo-1-a)//m+1,(hi-a)//m+1))
    odd=set()
    single=defaultdict(list)
    depth=Counter()
    for prime,(T,roots,first) in rows.items():
        for a0 in sorted(first):
            a,m,e=a0,T*prime,2
            while (n:=count(a,m,lo,hi)):
                if n==1:
                    x,=physical(a,m)
                    depth[e]+=1
                    single[x].append((prime,e))
                    break
                b=lift(prime,a,m,e,R,M)
                if e%2:
                    odd.update(x for x in physical(a,m) if x%(m*prime)!=b)
                a,m,e=b,m*prime,e+1
    assert depth=={3:28,4:7}
    def optimistic(k):
        return all(k%T not in A or k%(prime*T) in J for prime,(T,A,J) in rows.items())
    known=sum(optimistic(k) for k in odd)
    unresolved={k:items for k,items in single.items() if k not in odd and optimistic(k)}
    assert known==76645 and len(unresolved)==30
    bound_hi=upper-known
    assert (bound_hi-len(unresolved),bound_hi)==(1761211993409,1761211993439)
    def residue(prime,k,e):
        q=prime**(e+1)
        return par["W"](par["pell"](2*(R+M*k),q)[1])%q
    def valuation(prime,k,e):
        for t in range(e,32):
            r=residue(prime,k,t)
            if r:
                assert r%prime**t==0
                return t
        raise RuntimeError("precision limit leaves unresolved singleton")
    remaining_odd={k for k,items in unresolved.items()
                   if any(valuation(prime,k,e)%2 for prime,e in items)}
    assert len(remaining_odd)==23
    answer=bound_hi-len(remaining_odd)
    assert answer==1761211993416
    assert residue(1439,-334286176457,4)==1405*1439**4
    assert residue(15959,603838264712,3)==8573*15959**3
    print("depth two",upper,"settled odd",known,"unresolved",len(unresolved))
    print("interval",bound_hi-len(unresolved),bound_hi,"exact",answer)
    print("Two component orders and both native valuation controls agree.")

if __name__=="__main__":
    main()

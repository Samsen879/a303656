#!/usr/bin/env python3
"""From here after old_replay.py: python3 -I -B code/audit_reserve.py .work/old"""
from collections import Counter,defaultdict
from fractions import Fraction as F
import csv
import hashlib
import json
from math import ceil,gcd,lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"wave4"/"tools"))
import fibrekit as fk

grid=10**18
outgrid=10**16
lam=F(39,50)
P=30_000


def dy(ell): return F(1,4) if ell<=31 else F(1,2)


def inflate(a,b): return F(4,3)**a * (1<<b)


def positive(A,delta,second):
    threshold=lam*delta
    if A<=threshold: return 0
    x=min(A,2*threshold)
    return min(A-threshold,second*(x-threshold)/(x*x))/(1-delta)


def small(root,q,idx,n,delta):
    if not n: return (0,0)
    def read(kind): return json.loads((root/f"{kind}-rounds"/f"{idx}-{q}.json").read_bytes())
    ex,ot=read("exact"),read("orbit")
    assert ex["primes"]==ot["primes"]==n
    count=0
    exact=0
    for key,(v,dyads) in ex["bins"].items():
        late,h,t=map(int,key.split(","))
        assert late==int(q>31)
        count+=dyads
        exact+=F(v+dyads,10**19)*inflate(h,t)
    assert count==n*n
    coupled=F(ot["coupled_ceiling"],10**15)*4*delta*(1-delta)
    return exact,coupled


def main(root):
    panel=root/"panel.csv"
    with panel.open("rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()=="1623ca48bf9f0d4c41b64743e602b0e0db6647ab83458d903a9c8c0d30d90eb5"
    def lines():
        with panel.open() as f:
            src=csv.reader(f)
            next(src)
            yield from (tuple(map(int,line)) for line in src)
    counts=Counter(row[3] for row in lines())
    assert sum(counts.values())==332397 and len(counts)==77648
    include={q for q,n in counts.items() if F(n,q)>lam*dy(q)}
    rows=defaultdict(list)
    bits={}
    for p,h,g,q,a,b,s,t,w0,w1,w2,w3,den in lines():
        if q not in include: continue
        weights=(w0,w1,w2,w3)
        if p>P: assert den==max(h,g) and weights==(1,1,1,1)
        else: assert den==h*g and max(weights)<=min(h,g)
        u=v=0
        for r in fk.factorize(lcm(a,b)):
            if r not in bits: bits[r]=1<<len(bits)
            if r<=31: u|=bits[r]
            else: v|=bits[r]
        rows[q].append((p,h,g,a,b,max(s,t),u,v,weights,den))
    answer=[[0]*4 for _ in range(2)]
    checked=large_d=big_both=mixed=small_d=small_both=0
    for q in sorted(rows):
        block=sorted(rows[q])
        delta=dy(q)
        caps=[F(0)]*4
        n=0
        for p,h,g,a,b,L,u,v,w,d in block:
            if p<=P: n+=1
            for idx in range(4): caps[idx]+=min(F(1,L),F(a*b*w[idx],d))
        if max(caps)<=lam*delta: continue
        checked+=1
        small_d+=n
        small_both+=n*(n-1)
        large_d+=len(block)-n
        big_both+=(len(block)-n)*(len(block)-n-1)
        mixed+=2*n*(len(block)-n)
        # Pay all pairs with a large member directly. No small-small replacement or subtraction.
        same=defaultdict(int)
        diff=defaultdict(lambda:[0,0,0,0])
        for i in range(n,len(block)):
            p,h,g,a,b,L,u,v,w,H=block[i]
            same[u.bit_count(),v.bit_count()]+=(grid-1)//(L*H)+1
            for j in range(i):
                _,hh,gg,aa,bb,_,uu,vv,ww,den=block[j]
                r,s=gcd(a,aa),gcd(b,bb)
                lower=max(h//r,g//s)
                other=max(hh//r,gg//s)
                key=(u|uu).bit_count(),(v|vv).bit_count()
                if j>=n:
                    # 1/(other*H) or 1/(lower*den) dominates r*s/(H*den).
                    same[key]+=2*((grid-1)//max(other*H,lower*den)+1)
                else:
                    # den is h' g'. The first term need not be redundant with mixed weights.
                    vals=diff[key]
                    for idx,vv0 in enumerate(ww):
                        vals[idx]+=2*min((grid*r*s*vv0-1)//(H*den)+1,
                                         (grid*vv0-1)//(lower*den)+1,(grid-1)//(other*H)+1)
        common=sum(inflate(*k)*v for k,v in same.items())/F(grid)
        for idx,A in enumerate(caps):
            add=common+sum(inflate(*k)*v[idx] for k,v in diff.items())/F(grid)
            for i,base in enumerate(small(root,q,idx,n,delta)):
                v=positive(min(A,1),delta,base+add)
                answer[i][idx]+=ceil(outgrid*v)
    print("groups by n/q, after cap, small diag, small ordered, large diag, mixed ordered, large-large ordered",
          len(include),checked,small_d,small_both,large_d,mixed,big_both)
    for r,target in zip(answer,[803313,798137]):
        print("K ceilings x 10^16 in fibrekit order",r,"reserve >=",F(11,50)*(1-F(max(r),outgrid)))
        assert max(r)<target*10**10


if __name__=="__main__":
    assert __debug__ and len(sys.argv)==2
    main(Path(sys.argv[1]))

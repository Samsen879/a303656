"""Census-based exact outward bounds, with disjoint shards of top-prime rounds."""
from collections import defaultdict
from functools import cache
from gzip import open as gzopen
from itertools import combinations
from math import gcd, isqrt
import json
import sys

SCALE=10**18
SHARDS=48


@cache
def primes_in(n):
    result=[]
    for k in range(3,isqrt(n)+1,2):
        if n%k==0:
            result.append(k)
            while n%k==0:
                n//=k
        if k*k>n:
            break
    if n>1:
        result.append(n)
    return result


@cache
def inflation(mask):
    early=(mask & 0xffff).bit_count()
    late=mask.bit_count()-early
    return (4**early*2**late,3**early)


def upper(num,den):
    return -(-num//den)


def main(shard):
    raw=defaultdict(list)
    ids={p:i for i,p in enumerate((3,5,7,11,13,17,19,23,29,31))}
    seen=0
    with gzopen("code/periods.tsv.gz","rt") as source:
        assert next(source).split()==["p","h3","h5","top","top_pp","H"]
        for row in source:
            p,h,g,top,_,big=map(int,row.split())
            assert p>3 and p%4==3 and big==max(h,g)
            seen+=1
            if (top//2)%SHARDS!=shard:
                continue
            r,t=h,g
            while r%top==0:
                r//=top
            while t%top==0:
                t//=top
            mask=0
            for q in set(primes_in(r)+primes_in(t)):
                if q not in ids:
                    ids[q]=max(16,len(ids)+6)
                mask|=1<<ids[q]
            raw[top].append((h,g,r,t,big,max(h//r,g//t),mask))
    assert seen==332397
    totals=[0,0]
    pairs=count=0
    for top,rows in raw.items():
        count+=len(rows)
        pairs+=len(rows)*(len(rows)-1)
        cn,cd=(4,3) if top<=31 else (1,1)
        scale=SCALE*cn
        for h,g,r,t,H,L,mask in rows:
            num,den=inflation(mask)
            term=upper(scale*num,cd*den*H*L)
            totals[0]+=term
            totals[1]+=term
        for a,b in combinations(rows,2):
            h,g,r,t,H,_,mask=a
            j,k,s,v,J,_,other=b
            x,y=gcd(r,s),gcd(t,v)
            num,den=inflation(mask|other)
            common=H*J
            # Take the minimum in (8), expressed as a choice of rational pairs.
            n,d=x*y,common
            u=H*max(j//x,k//y)
            w=J*max(h//x,g//y)
            cap=max(u,w)
            if n*cap>d:
                n,d=1,cap
            totals[0]+=upper(2*scale*num*n,cd*den*d)
            axis_sum = (y if g>h else x) + (y if k>j else x)
            totals[1]+=upper(scale*num*axis_sum,cd*den*common)
    print(json.dumps(dict(shard=shard, count=count, rounds=len(raw), pairs=pairs, totals=totals)))


if __name__=="__main__":
    main(int(sys.argv[1]))

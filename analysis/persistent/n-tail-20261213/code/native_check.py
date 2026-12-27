#!/usr/bin/env python3
"""From here: python3 -I -B code/native_check.py .work/native100.csv 100001"""
import csv
from collections import Counter
from fractions import Fraction as F
from math import ceil,gcd,isqrt,lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,direct,fac,fk,inflation,multiplier,root_term,steps

P=10**7


def prime(p):
    assert 2<=p<10**14
    return p==2 or (p%2!=0 and all(p%d for d in range(3,isqrt(p)+1,2)))


def split(D,n):
    # Each prime divisor has ord combined D, hence is 1 mod 2D.
    d=1+2*D
    while d*d<=n:
        if n%d==0:
            assert d>P and prime(d)
            e=0
            while n%d==0:
                e+=1
                n//=d
            yield d,e
        d+=2*D
    if n!=1:
        assert n>P and prime(n) and (n-1)%(2*D)==0
        yield n,1


def check_initial(data,N=501):
    # Independent direct gcd, no cached G_m and no dependence on (2D)-step stripping.
    for d in range(1,N+1,2):
        G=gcd(9**d-1,25**d-1)
        test=1
        for p,e in fac(G).items():
            if p>P and lcm(fk.order(9,p),fk.order(25,p))==d: test*=p**e
        assert data.get(d,1)==test


def read(src,limit):
    with open(src) as f:
        rows=csv.reader(f)
        assert next(rows)==["D","native_above_10000000"]
        prev=0
        data={}
        for a,b in rows:
            D,n=int(a),int(b)
            assert prev<D<=limit and D%2 and n>P
            prev=D
            data[D]=n
    check_initial(data,min(limit,501))
    ans={}
    for D,n in data.items():
        val=1
        for p,e in split(D,n):
            assert not p in ans
            h,g=fk.order(9,p),fk.order(25,p)
            assert (p-1)%(2*D)==0 and D==lcm(h,g)
            for base,r in [(9,h),(25,g)]:
                assert pow(base,r,p)==1 and all(pow(base,r//q,p)!=1 for q in fac(r))
                assert pow(base,D,p**e)==1
            assert any(pow(base,D,p**(e+1))!=1 for base in [9,25])
            if p%4==3:
                assert fk.is_inert(p) and fk.periods(p)==(h,g)
            ans[p]=Cell(h,g),e
            val*=p**e
        assert n==val
    return ans


def charge(cells):
    exact=direct(cells)
    assert steps(cells)==exact
    upper=0
    for x,a in cells.items():
        for y,b in cells.items():
            if x.ell!=y.ell: continue
            u,v=gcd(x.m,y.m),gcd(x.n,y.n)
            upper+=a*b*multiplier(x.ell)*inflation(x.r)*inflation(y.r)/inflation(u*v)*F(root_term(x,y,u,v),2**64)
    assert exact<=upper
    return exact,upper


def main(src,limit):
    table=read(src,limit)
    print("D<=",limit,"nontrivial products",len({x.D for x,e in table.values()}),
          "prime factors",len(table),"largest",max(table,default=None))
    sample={p:x for p,(x,e) in table.items() if p%4==3}
    values=sorted((x.D,p,x.h,x.g) for p,x in sample.items())
    print("first",values[:1],"largest inert",max(sample,default=None))
    grid=10**18
    for stop in sorted({n for n in [10001,30001,50001,100001,limit] if n<=limit}):
        arr=[x for p,x in sample.items() if x.D<=stop]
        c=Counter(arr)
        groups=Counter(x.ell for x in arr)
        fee,up=charge(c)
        print("D, inert, equal, H<D, rounds, pair, (E2) floor/ceil, (E3) ceil x 10^18",
              stop,len(arr),sum(x.h==x.g for x in arr),sum(x.H<x.D for x in arr),len(groups),
              sum(n*(n-1) for n in groups.values()),int(fee*grid),ceil(fee*grid),ceil(up*grid))
    for cutoff in (160000000,400000000):
        c=Counter(x for p,x in sample.items() if p>cutoff)
        print("above",cutoff,"residual",sum(c.values()),"ceil (E2),(E3) x 10^18",
              [ceil(x*grid) for x in charge(c)])
        print("D,p,h,g",[(d,p,h,g) for d,p,h,g in values if p>cutoff])


if __name__=="__main__":
    assert __debug__
    main(sys.argv[1],int(sys.argv[2]))

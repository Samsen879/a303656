#!/usr/bin/env python3
"""Replay: python3 -I -B code/eqenergy.py test .work/eqtest.csv ; python3 -I -B code/eqenergy.py summary code/receipts/eqenergy.csv"""
import csv
import struct
import sys
from fractions import Fraction as F
from math import isqrt,ceil,lcm
from pathlib import Path
from collections import Counter,defaultdict
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,fk,divisors,subset_products,inflation,direct,multiplier,band

W=1<<62
G=1<<84
B=1<<19
key="q,windows,count,terms,keys,large,maxD,maxMass,E,diag".split(',')

def interval(t):
    q,j,n,r,e,b,D,z,u,v=t
    assert 3<=q<=4000 and 0<n<=r and 0<=b<=e<=r and b<3*(1<<22)
    assert 0<D<=5*10**10 and 0<z<2**64 and min(u,v)>=0
    k=multiplier(q)
    return k*F(u,G)*(1-F(D,W))**2,k*F(u+r,G),k*F(v,G),k*F(v+n,G)

def rows(path):
    ans={}
    with open(path) as f:
        p=csv.reader(f)
        assert next(p)==key
        for l in p:
            t=tuple(map(int,l))
            assert t[:2] not in ans
            ans[t[:2]]=t
    return ans

def panel(lo,hi,Q,path):
    # Independent sieve with all integers, not only 3 mod 4.
    flags=bytearray(b'\1')*(hi-lo)
    for p in fk.primes_upto(isqrt(hi)):
        start=-(lo+1)%p
        flags[start::p]=bytes((hi-lo-1-start)//p+1)
    P=fk.primes_upto(Q)[1:]
    order=[]
    for j,w in enumerate(flags):
        if not w:continue
        p=lo+1+j
        if not fk.is_inert(p):continue
        # Smooth filter avoiding trial division to sqrt(hi) for every prime.
        r=(p-1)//2
        for l in P:
            while r%l==0:r//=l
        if r!=1:continue
        h,g=fk.periods(p)
        if h!=g:continue
        f=fac(h)
        q=max(f)
        order.append((q,h//(q**f[q]),f[q]))
    order.sort()
    words=[(P.index(q)<<50)+(m<<6)+a for q,m,a in order]
    assert path.read_bytes()==b''.join(struct.pack("=Q",w) for w in words)
    return order

@cache
def coeff(d):
    return sum(t*F(d//u,inflation(d//u)) for u,t in subset_products(d))

def test(path):
    data=rows(path)
    sub=path.parent
    inp=[(10000,500000,'small'),(500000,850000,'more'),(5000000000,5000500000,'big')]
    freq=defaultdict(Counter)
    S=defaultdict(Counter)
    E=Counter()
    diag=Counter()
    Dmax=Counter()
    reg=Counter()
    count=0
    for j,(x,y,key) in enumerate(inp,1):
        order=panel(x,y,97,sub/('eq'+key+'.bin'))
        for q,m,a in order:
            D=m*q**a
            freq[q][Cell(D,D)]+=1
            w=ceil(W*inflation(m)*F(1,D))
            Dmax[q]=max(Dmax[q],D)
            diag[q]+=int(G*inflation(m)*F(1,D*q**a))
            for d in divisors(m):
                E[q]+=int(F(G*w*(2*S[q][d]+w),W*W)*coeff(d))
                reg[q]+=1
                S[q][d]+=w
        print(x,y,len(order))
        for q,p in sorted(freq.items()):
            v=S[q]
            n=sum(p.values())
            t=data.pop((q,j))
            assert t==(q,j,n,reg[q],len(v),sum(d>=B for d in v),Dmax[q],max(v.values()),E[q],diag[q])
            lo,hi,dx,dy=interval(t)
            a=direct(p)
            b=sum(multiplier(q)*inflation(c.r)*F(m,c.H*c.L) for c,m in p.items())
            assert lo<=a<=hi and dx<=b<=dy
            count+=n*n
    assert not data
    print("prefix ordered pairs checked",count)

def summary(path,*heads):
    data=rows(path)
    ng=[12035553,14397267,16773307,18734652]
    if heads:
        assert len(heads)==4
        tally=Counter()
        for j,head in enumerate(heads,1):
            with open(head) as f:
                header=f.readline().split()
                assert int(header[-1])==ng[j-1]
                for line in f:
                    if line.startswith("q "):
                        _,q,n,*_=line.split()
                        tally[int(q)]+=int(n)
            assert dict(tally)=={q:t[2] for (q,u),t in data.items() if u==j}
        print('matched per-top counts across all windows')
    def show(j,title,r):
        sums=list(map(sum,zip(*(interval(t) for t in r))))
        parts=tuple(int(z*10**18) if i%2==0 else ceil(z*10**18) for i,z in enumerate(sums))
        print(j,title,len(r),sum(t[2] for t in r),sum(t[3] for t in r),sum(t[2]**2 for t in r),*parts)
        return parts
    assert max(j for q,j in data)==4
    for j in range(1,5):
        r=[t for (q,u),t in data.items() if u==j]
        assert sum(t[2] for t in r)==sum(ng[:j])
        for t in r:
            q=t[0]
            assert q in fk.primes_upto(4000)
            if j<4: assert all(a<=b for a,b in zip(t[2:],data[q,j+1][2:]))
        full=show(j,"all",r)
        if j==4:
            for i in range(5):
                show(j,i,[t for t in r if band(t[0])==i])
            hi=show(j,">31",[t for t in r if t[0]>31])
            assert 45203722545349957*100>2324*full[1]
            assert 44769162460821189*10>233*hi[1]
    print("max keys, large, mass",*(max(t[i] for t in data.values()) for i in (4,5,7)))

if __name__=="__main__":
    assert __debug__
    {"test":test,"summary":summary}[sys.argv[1]](*map(Path,sys.argv[2:]))

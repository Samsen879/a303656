#!/usr/bin/env python3
"""Replay here: python3 -I -B -S code/trace_recover.py"""
from collections import Counter
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk, root


def divisors(n):
    return [i for i in range(1,n+1) if n%i==0]


def histogram_table(p,u,v,c,d,e):
    h,g=fk.order(u*u%p,p),fk.order(v*v%p,p)
    assert h%d==g%e==0
    a=[pow(u,2*i+c[0],p) for i in range(h)]
    b=[pow(v,2*j+c[1],p) for j in range(g)]
    tab=[[Counter() for _ in range(e)] for _ in range(d)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            tab[i%d][j%e][(x+y)%p]+=1
    return tab


def moment(p,hist,m):
    z=sum(w*pow(i,m,p) for i,w in hist.items())
    return z*pow(sum(hist.values()),-1,p)%p


def observe(p,h,g,d,e,tab):
    ret=[[],[]]
    for ax,r,m in [(0,d,h//d),(1,e,g//e)]:
        if r==1:
            continue
        t=[moment(p,tab[i][0] if ax==0 else tab[0][i],m) for i in (0,1,2)]
        num=(t[2]-t[1])%p;den=(t[1]-t[0])%p
        assert num and den
        w=num*pow(den,-1,p)%p
        b=den*pow(w-1,-1,p)%p
        ret[ax]=[m,w,b]
    return ret


def bezout(a,b):
    if b==0:
        return a,1,0
    g,x,y=bezout(b,a%b)
    return g,y,x-(a//b)*y


def recover(p,obs):
    # This receives only powers read from the histograms, no original bases.
    res=[]
    for ax in [0,1]:
        a=0;t=b=1
        for row in obs:
            if not row[ax]:
                continue
            m,s,r=row[ax]
            g,x,y=bezout(a,m)
            a=g
            t=pow(t,x,p)*pow(s,y,p)%p
            b=pow(b,x,p)*pow(r,y,p)%p
        assert a==1
        res.append((b,t))
    return res


def one(p,u,v,c,queries):
    h,g=fk.order(u*u%p,p),fk.order(v*v%p,p)
    assert min(h,g)>1
    allobs=[]
    for d,e in queries:
        tab=histogram_table(p,u,v,c,d,e)
        data=observe(p,h,g,d,e,tab)
        for a,(z,t) in enumerate([(u,h),(v,g)]):
            if data[a]:
                m,s,b=data[a]
                assert s==pow(z,2*m,p) and b==pow(z,c[a]*m,p)
        allobs.append(data)
    (b,s),(r,t)=recover(p,allobs)
    for i,j in product(range(h),range(g)):
        assert (b*pow(s,i,p)+r*pow(t,j,p))%p==(
            pow(u,2*i+c[0],p)+pow(v,2*j+c[1],p))%p
    return len(queries),h*g


def test_recovery():
    rows=checks=cells=0
    for p in fk.inert_primes(7,155):
        h,g=fk.periods(p)
        for c in fk.CLASSES:
            x,y=one(p,3,5,c,[(d,e) for d in divisors(h) for e in divisors(g)
                              if (d,e)!=(h,g)])
            rows+=1;checks+=x;cells+=y
    print("native",rows,"tables",checks,"recovered",cells)
    rows=checks=cells=0
    p,h,g=631,45,63
    for a,b in product((1,-1),repeat=2):
        u=a*root(p,h)%p;v=b*root(p,g)%p
        for c in fk.CLASSES:
            x,y=one(p,u,v,c,[(9,7),(5,9)])
            rows+=1;checks+=x;cells+=y
    print("proper splits",rows,"tables",checks,"recovered",cells)


def test_hidden():
    cnt=cells=changed=0
    for p in fk.inert_primes(7,107):
        h,g=fk.periods(p)
        for c in fk.CLASSES:
            for ax,(z,n) in enumerate([(3,h),(5,g)]):
                for r in fk.factorize(n):
                    d,e=(h//r,g) if ax==0 else (h,g//r)
                    t=n//r
                    k=next(a for a in range(1+2*t,1+2*n,2*t) if gcd(a,n)==1)
                    u,v=(pow(z,k,p),5) if ax==0 else (3,pow(z,k,p))
                    assert histogram_table(p,3,5,c,d,e)==histogram_table(p,u,v,c,d,e)
                    assert pow(z,2*k,p)!=pow(z,2,p)
                    cnt+=1;cells+=h*g
                    changed+=sum(pow(z,k*(2*i+c[ax]),p)!=pow(z,2*i+c[ax],p)
                                 for i in range(n))*(h*g//n)
    print("hidden",cnt,"full cells",cells,"changed",changed)


if __name__=="__main__":
    assert __debug__
    test_recovery()
    test_hidden()

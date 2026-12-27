#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rank_pool.py test .work/rank_pool ; python3 -I -B -S code/rank_pool.py read code/receipts/rpool{2,20,100}.txt"""
from bisect import bisect_right
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import accumulate,product
from math import isqrt
from pathlib import Path
from subprocess import check_output,DEVNULL
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moment4 import fk,fac,params,band,B,I,price,kk,T,rate

D=1<<60
beta=(533851,573623,203493,157940,40397,8594)
def parse(text):
    head,*rows=text.splitlines()
    assert head.split()[0]=='rank_pool'
    a=list(map(int,head.split()[1:]))
    assert a[8:]==[50,60,76,56,8]
    y,lo,hi,Q,byq,n,N,k=a[:8]
    assert y<=lo<hi and byq in (0,1) and n>=N>=k
    cells={}
    for row in rows:
        q,m,l,j,t,w=map(int,row.split())
        assert m>=l>=1 and m%2==l%2==1 and t>=1 and w>=t
        key=(q,m,l,j)
        assert key not in cells and (3<=q<=Q if byq else 0<=q<=5)
        cells[key]=(t,w)
    assert sum(x for x,s in cells.values())==k
    return a[:8],cells
def scale(code):
    e,f=divmod(code,8)
    return F(8+f,8)*F(2)**e

def check(exe,y,lo,hi,Q,byq):
    a,h=parse(check_output([exe,*map(str,(y,lo,hi,Q,byq))],text=True,stderr=DEVNULL))
    P=fk.inert_primes(lo+1,hi)
    col={};c=F(1)
    for q in fk.primes_upto(Q):
        if q==2:continue
        col[q]=c
        c=F(int(c*(1+rate(q)/(q-1))*2**50),2**50)
    v=defaultdict(lambda:[0,0])
    z=0
    for p in P:
        if max(fac(p//2))>Q:continue
        z+=1
        H,G,d,u,q,L,r,K=params(p)
        m=p//2//d
        l=1+2*sum(1+2*d*j>y for j in range(1,m,2))
        c=col[q]
        for b,e in sorted(fac(r).items()):c=F(int(c*price(b**e)*2**50),2**50)
        w=int(D*kk(q)*c/((q-1)*d))
        n=isqrt(int(I(r)*kk(q)*2**76)*2**36//(d*L))<<4
        if not w or not n:continue
        j=0
        while scale(j)*w>n:j-=1
        while scale(j+1)*w<=n:j+=1
        assert scale(j)*w<=n<scale(j+1)*w
        key=(q if byq else band(q),m,l,j)
        v[key][0]+=1;v[key][1]+=w
    assert a==[y,lo,hi,Q,byq,len(P),z,sum(x for x,s in v.values())]
    assert h=={k:tuple(x) for k,x in v.items()}
    print('exact replay',*a,len(h))
def ceiling_root(n):
    v=isqrt(n)
    return v+(v*v<n)
def dual(cells):
    # Inputs w are dyadic units D^-1, c=scale(code). Return floors at D^-1.
    masses=sorted(sum(bucket.values()) for bucket in cells.values())
    sums=list(accumulate(masses,initial=0));n=len(masses)
    if n==0:return (0,0,0)
    U=sum((2*i+1)*v for i,v in enumerate(reversed(masses)))
    norm=ceiling_root(U*D)
    def area(x):
        i=bisect_right(masses,x)
        return (sums[i]+x*(n-i))*D//norm
    out=0
    for bucket in cells.values():
        ordered=sorted(bucket.items(),reverse=True)
        cap=[int(w*scale(k)) for k,w in ordered]
        tail=sum(cap);best=tail;s=0
        for (k,w),v in zip(ordered,cap):
            s+=w;tail-=v
            best=min(best,area(s)+tail)
        out+=best
    assert out<=norm
    return out,isqrt(U*D),U
def read(names):
    z=400000000
    modes=[defaultdict(lambda:defaultdict(Counter)) for _ in range(2)]
    flag=None
    for name in names:
        h,cells=parse(Path(name).read_text())
        assert h[0]==400000000 and h[1]==z and h[3]==10000
        if flag is None:flag=h[4]
        assert flag==h[4]
        z=h[2]
        print('header',h,'rows',len(cells))
        for (q,m,l,k),(n,w) in cells.items():
            for md,j in zip(modes,(m,l)):
                md[q][j][k]+=w
    for md in modes:
        total=[[0]*6 for _ in range(2)]
        solo=[0]*6
        for q,r in sorted(md.items()):
            i=band(q) if flag else q
            x,y,U=dual(r)
            for v,col in zip((x,y),total):col[i]+=v*v
            b=B[i]
            factor=F(isqrt(int(4*T*b*D**2)),D)
            for j,cells in r.items():
                main=F(b)*j
                for k,w in cells.items():
                    cap=scale(k)*factor
                    best=main if 2*main<=cap else cap*(1-cap/(4*main))
                    solo[i]+=int(w*best)
        print('L9 x10^15',sum(solo)*10**15//D,[x*10**15//D for x in solo])
        for s in total:
            vals=[isqrt(x) for x in s]
            v=sum((p*D+1000000*r)**2 for p,r in zip(beta,vals))
            print('norm x10^12',[x*10**12//D for x in vals],'all x10^15',v*1000//D**2)
if __name__=='__main__':
    assert __debug__
    if sys.argv[1]=='test':
        for args in ((1000,2000,20000,100),(1000,12000,120000,300),(8000,8000,72000,1000),
                     (200000,1950000,2000000,10000),(520000,1050000,1050900,65000)):
            for mode in (0,1):check(sys.argv[2],*args,mode)
    else:read(sys.argv[2:])

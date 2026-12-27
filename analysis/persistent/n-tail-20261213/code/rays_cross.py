#!/usr/bin/env python3
"""After SHAPES §3.2–3.3: python3 -I -B code/rays_cross.py .work/rays2b.bin code/receipts/rays2b.csv"""
from pathlib import Path
import sys
from struct import unpack
from math import ceil
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
import linear
from compress import proposed2
from compress_check import upper
from energy import Cell,fee
from rays_check import read,field
from native_check import read as native
Y=2000000000
R=linear.R

def section(f,n,q):
    a,b=0,n
    while a<b:
        i=(a+b)//2
        f.seek(i*16)
        if unpack('=4I',f.read(16))[1]<q:a=i+1
        else:b=i
    f.seek(a*16);count=0
    while a<n:
        p,r,h,g=unpack('=4I',f.read(16));a+=1
        if r!=q:break
        assert 10000000<p<=Y
        t=Cell(h,g);assert t.ell==q
        count+=1
        yield t
    print('q and section size',q,count)

def main(path,csv):
    linear.Y=Y
    h,k,stat,d=read(Path(csv).read_text())
    assert (h,k)==(Y,16)
    n=sum(t[0] for t in stat.values())
    assert n==48780228 and Path(path).stat().st_size==16*n
    z=Counter();raw={}
    for win,cap in [(200,200001),(300,300001)]:
        file=R/f'native{win}.csv'
        z+=linear.primitive(file,cap)
        raw.update(native(file,cap))
    assert z==Counter(x for p,(x,e) in raw.items() if p>Y and p%4==3)
    assert z==Counter([Cell(178215,35643),Cell(295121,295121)])
    G=10**30
    r0=r1=count=0
    with open(path,'rb') as f:
        for x in z:
            for m,points in ((1,[x]),(2,section(f,n,x.ell))):
                for t in points:
                    v=fee(x,t);b=proposed2(x,t)
                    assert 0<v*v<=b
                    r0+=m*ceil(v*G)
                    r1+=m*upper(b*G**2)
                    count+=m
    print('ordered',count,'upper x1e30',r0,r1)
    X=field(d)
    B,K=X[2]+F(r0,G),X[4]+F(r1,G)
    print('updated upper x1e18',ceil(B*10**18),ceil(K*10**18))
    print('remaining linear x1e18',int((F(11,250)-B)*10**18))
    def gap(j):
        w=F(j,10**12)
        z=F(11,250)-B-w
        return z>=0 and z*z>=4*K*w
    l,r=0,44*10**9
    while l+1<r:
        m=(l+r)//2
        if gap(m):l=m
        else:r=m
    assert gap(l) and not gap(r)
    print('remaining D x1e12',l)
    x0=F(39548554520279507,10**18);s0=F(18247734229,10**12)
    assert B+x0<=F(11,250) and K<=F(6216181956828448,10**18)
    assert x0>s0 and (x0-s0)**2>4*F(6216181956828448,10**18)*s0

if __name__=='__main__':
    assert __debug__
    main(*sys.argv[1:])

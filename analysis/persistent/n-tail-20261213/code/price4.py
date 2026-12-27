#!/usr/bin/env python3
"""Here: python3 -I -B -S code/price4.py .work/mres4.bin code/receipts/mres4.csv 59707901 ; replace by full4.bin full4.csv 94650316 for full count."""
from collections import Counter
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import linear
import rays_cross as old
from energy import Cell,fee
from compress import proposed2
from compress_check import upper
from native_check import read as native
from rays_check import field,read,fmt


def costs(csv):
    hi,k,stats,rows=read(Path(csv).read_text())
    assert k==16
    return hi,sum(y[0] for y in stats.values()),field(rows)


def main(path,csv,total):
    assert __debug__
    linear.Y=old.Y=4000000000
    h,n,r=costs(csv)
    assert (h,n)==(old.Y,int(total)) and Path(path).stat().st_size==n*16
    if n==59707901:
        a=costs(old.R/'rays2b.csv')[2]
        b=costs(old.R/'rays4.csv')[2]
        c=[r[0]-a[0]-b[0]]
        for j in (1,3):
            c.extend((r[j]-a[j+1]-b[j+1],r[j+1]-a[j]-b[j]))
        assert min(c)>0 and c[0]%2==0
        print('cross A, R x1e18',fmt(c))
    z=Counter();raw={}
    for cap in [200001,300001]:
        file=old.R/f'native{cap//1000}.csv'
        z+=linear.primitive(file,cap)
        raw.update(native(file,cap))
    assert z==Counter(x for p,(x,e) in raw.items() if p>h and p%4==3)
    assert z==Counter([Cell(178215,35643),Cell(295121,295121)])
    assert not any(2000000000<p<=h and p%4==3 for p in raw)
    print('extra',sorted(p for p in raw if p>h and p%4==3))
    G=10**30
    r0=r1=count=0
    with open(path,'rb') as f:
        for x in z:
            for m,points in ((1,[x]),(2,old.section(f,n,x.ell))):
                for t in points:
                    v=fee(x,t);b=proposed2(x,t)
                    assert 0<v*v<=b
                    r0+=m*ceil(v*G)
                    r1+=m*upper(b*G**2)
                    count+=m
    print('ordered',count,'upper x1e30',r0,r1)
    print('merged',fmt(r))
    r[0]+=count
    for j,v in [(1,r0),(3,r1)]:
        r[j]+=F(v-count,G)
        r[j+1]+=F(v,G)
    print('with extra',fmt(r))
    B,K=r[2],r[4]
    U,V=ceil(B*10**18),ceil(K*10**18)
    T=44*10**15-U
    print('remaining x1e18',T)
    def gap(j):
        t=F(T,10**18)-F(j,10**12)
        return t>=0 and t*t>=4*F(V,10**18)*F(j,10**12)
    l,u=0,44*10**9
    while l+1<u:
        mid=(l+u)//2
        if gap(mid):l=mid
        else:u=mid
    assert gap(l) and not gap(u)
    print('remaining D x1e12',l)
    if n==94650316:
        m=costs(old.R/'mres4.csv')[2]
        print('outside R increment, no extras x1e18',fmt([r[0]-count-m[0]]+
            [v for j in (1,3) for v in (costs(csv)[2][j]-m[j+1],costs(csv)[2][j+1]-m[j])]))
if __name__=='__main__':main(*sys.argv[1:])

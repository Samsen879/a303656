#!/usr/bin/env python3
"""Replay: python3 -I -B code/compress_check.py test .work/compress ; python3 -I -B code/compress_check.py summary code/receipts/comp400.txt code/receipts/ex400.txt"""
from pathlib import Path
import sys
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm,ceil,isqrt
from subprocess import check_output
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,Cell,fac,multiplier,band,fee,bounds
from compress import ETA,angle,sign,proposed2,trans

W=1<<52
P=1<<22
G=1<<72

def upper(x):
    assert x>0
    return isqrt((x.numerator-1)//x.denominator)+1

def raw(a,b):
    def values(x):
        return ceil(F(W,x.H)),upper(W**2*angle(x)/x.H**2)
    r,s=values(a)
    u,v=values(b)
    t=upper(F(P*P*gcd(a.m,b.m)*gcd(a.n,b.n)))
    def part(j):
        return ((t-j)*G*min((r-j)*(v-j),(s-j)*(u-j)) if sign(a)==sign(b)
            else (t-j)*G*(r-j)*(u-j))/(F(W*W*P))
    return int(part(1)),ceil(part(0))

def unpack(text):
    data={}
    stats={}
    sums=defaultdict(lambda:[F(0)]*4)
    for line in text.splitlines():
        k,*vals=line.split()
        if k=='panel':
            lo,hi,count,w,p,g=map(int,vals)
            assert (1<<w,1<<p,1<<g)==(W,P,G)
        if k=='band':
            i,n,h,m,mx=map(int,vals)
            assert i not in stats and 0<=m<=n
            stats[i]=n,h,m,mx
        if k!='bucket':continue
        i,a,b,j,c,n,l,r=map(int,vals)
        key=(i,a,b,j,c)
        assert 0<=a<=a+b<=20 and i in stats and n>=1 and 0<=l<=r and key not in data
        data[key]=(n,l,r)
        z=F(4,3)**(a+int(i<=1))*2**(b+j)*ETA**c/G
        sums[i][0]+=l*z
        sums[i][1]+=r*z
        sums[i][2+j]+=r*z
    assert len(stats)==6
    assert sum(x[0] for x in stats.values())==count
    for i,x in stats.items():
        assert sum(d[0] for k,d in data.items() if k[0]==i and k[3]==0)==x[0]
    return (lo,hi,count),stats,data,sums

def test(exe):
    for lo,hi in ((3,200),(3,2000),(5000,12000),(3,24000),(74000,80500),(1993000,2000000)):
        header,stats,data,sums=unpack(check_output([exe,str(lo),str(hi)],text=True))
        table=defaultdict(lambda:[0]*3)
        count=0
        pure=defaultdict(list)
        for p in fk.primes_upto(hi):
            if p<=lo or not fk.is_inert(p):continue
            a=Cell(*fk.periods(p))
            q=a.ell
            for j,b in [(0,a)]+[(1,x) for x in pure[q]]:
                V=fac(lcm(a.r,b.r))
                z=sum(d<=31 for d in V)
                k=band(q),z,len(V)-z,j,int(trans(a,b))
                l,r=raw(a,b)
                w=multiplier(q)*F(4,3)**z*2**(len(V)-z)*ETA**k[-1]/G
                assert (l*w)**2<=proposed2(a,b)<=(r*w)**2
                row=table[k]
                row[0]+=1;row[1]+=l;row[2]+=r
                count+=1
            pure[q].append(a)
        assert data=={k:tuple(v) for k,v in table.items()}
        for i,row in stats.items():
            groups=[t for q,t in pure.items() if band(q)==i]
            assert row==(sum(map(len,groups)),len(groups),
                sum(a.h//a.m!=a.g//a.n for t in groups for a in t),max(map(len,groups),default=0))
        print(lo,hi,header[-1],count)

def summary(path,old):
    header,stats,data,sums=unpack(Path(path).read_text())
    assert header==(10000000,400000000,10336320)
    assert sum(v[0] for k,v in data.items() if k[3])==5499549927
    oldcost,tab,_=bounds(path=old)
    groups={}
    for line in Path(old).read_text().splitlines():
        a=line.split()
        if a[0]=='band':groups[int(a[1])]=tuple(map(int,a[2:5]))
    total=[sum(x[i] for x in sums.values()) for i in range(4)]
    def show(x):
        return [int(x[0]*10**18)]+[ceil(y*10**18) for y in x[1:]]
    for i,s in sorted(stats.items()):
        assert (s[0],s[1],s[3])==groups[i]
        print(i,*s,*show(sums[i]))
    for i,a,b,j in tab:
        assert sum(data.get((i,a,b,j,c),(0,))[0] for c in (0,1))==tab[i,a,b,j][0]
    assert oldcost[0]<=total[0] and total[1]<=oldcost[4]
    cross=sum(v[0]*(1+k[3]) for k,v in data.items() if k[4])
    print("all",*show(total),"mixed",sum(t[2] for t in stats.values()),"transposed",cross)
    print("max radius /e12",upper(total[1]*10**24))
    print("max new hypothesis /e9",max(0,isqrt(int((F(44,1000)-oldcost[1]+total[1])*10**24))-upper(total[1]*10**24)-70106947)**2//10**15)

if __name__=='__main__':
    assert __debug__
    {"test":test,"summary":summary}[sys.argv[1]](*sys.argv[2:])

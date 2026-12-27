#!/usr/bin/env python3
"""Here: python3 -I -B -S code/psd4.py .work/raydata .work/psd4 [code/receipts/psd4.csv .work/full4.bin]"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,ceil
from pathlib import Path
from subprocess import check_call,check_output,DEVNULL
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fee,fac,divisors,inflation,multiplier
import rays_cross as rr
from rays_check import read


def group(p,c):
    y=1<<(p.bit_length()-1)
    A=(p-1)//2//c.H
    return 0 if A**8<=y else 1 if A**5<=y else 2


def E(x,y):
    if x.ell!=y.ell:return F()
    return F(multiplier(x.ell)*inflation(lcm(x.r,y.r))*gcd(x.r,y.r),x.H*y.H)


def parse(text):
    grid,*lines=text.splitlines()
    assert grid=='grid,56'
    ids=Counter();cost={}
    for line in lines:
        kind,s,*z=line.split(',')
        s=int(s);z=list(map(int,z))
        assert s in [0,1]
        if kind=='labels':
            assert s not in ids and len(z)==7 and z[0]==sum(z[-3:])
            ids[s]=z
        else:
            c,e,x,y=z
            assert kind=='cost' and s in ids and 0<=c<=e<3 and 0<=x<=y and (s,c,e) not in cost
            k=F(4,3)**(1-s)/2**112
            cost[s,c,e]=x*k,y*k
    assert len(cost)==12
    return ids,cost


def small(rd,exe):
    for lo,hi in [(20,320),(100,2000),(2000,18000),(1000,50000),(100000,150000),(1990000,2000000)]:
        with TemporaryDirectory(dir='.work') as t:
            path=Path(t)/'rows.bin'
            check_call([rd,str(lo),str(hi),path],stderr=DEVNULL)
            ids,cost=parse(check_output([exe,path],text=True,stderr=DEVNULL))
        groups=defaultdict(list)
        diag=[[0]*7 for _ in (0,1)]
        exp=Counter()
        for p in fk.inert_primes(lo+1,hi):
            x=Cell(*fk.periods(p));q=x.ell
            c=group(p,x);s=int(q>31)
            v=diag[s];v[0]+=1;v[1]+=int(q not in groups);v[3]+=len(divisors(x.r));v[4+c]+=1
            groups[q].append((p,x,c))
        for q,rows in groups.items():
            s=int(q>31);diag[s][2]+=len(rows)**2
            for p,x,c in rows:
                for w,y,e in rows:
                    z=E(x,y)
                    assert z>=fee(x,y)
                    if c<=e:exp[s,c,e]+=z
        for s in range(2):assert diag[s]==ids[s]
        for k,(x,y) in cost.items():assert x<=exp[k]<=y
        print('window',lo,hi,diag[0][2]+diag[1][2],'PASS')


def total(T):
    return sum((1 if c==e else 2)*t for (c,e),t in T.items())


def full(csv,table):
    ids,cost=parse(Path(csv).read_text())
    stats=read((Path(csv).parent/'full4.csv').read_text())[2]
    ns=[u+v for u,v in zip(*ids.values())]
    for t in range(2):
        assert ids[t][:3]==[sum(x[i] for k,x in stats.items() if int(k>=2)==t) for i in [0,1,3]]
    lo=Counter();hi=Counter()
    for (s,c,e),(x,y) in cost.items():
        lo[c,e]+=x;hi[c,e]+=y
    def summary():
        for c in range(3):
            for e in range(c,3):
                print('block x1e15',c,e,int(lo[c,e]*10**15),ceil(hi[c,e]*10**15))
        print('total x1e15',int(total(lo)*10**15),ceil(total(hi)*10**15))
    print('labels',ns)
    summary()
    rr.Y=4*10**9;N=ns[0]
    assert Path(table).stat().st_size==16*N
    with open(table,'rb') as f:
        for p,h,g in [(8705089891,178215,35643),(5415470351,295121,295121)]:
            assert fk.is_prime(p) and fk.periods(p)==(h,g)
            x=Cell(h,g);c=group(p,x)
            # Binary search lower bound, then stream all labels of the same top.
            a,b=0,N
            while a<b:
                i=(a+b)//2
                f.seek(i*16)
                if rr.unpack('=4I',f.read(16))[1]<x.ell:a=i+1
                else:b=i
            f.seek(a*16);cnt=0
            z=ceil(E(x,x)*10**30)
            lo[c,c]+=F(z-1,10**30);hi[c,c]+=F(z,10**30)
            for _ in range(a,N):
                w,q,j,k=rr.unpack('=4I',f.read(16))
                if q!=x.ell:break
                y=Cell(j,k);assert y.ell==q
                e=group(w,y)
                z=ceil(E(x,y)*10**30)*(1+(c==e))
                key=min(c,e),max(c,e)
                lo[key]+=F(z-1-(c==e),10**30);hi[key]+=F(z,10**30)
                cnt+=1
            print('extra',p,c,cnt)
    summary()
    B=F(5181480011749123,10**18)
    T=F(38818519988250877,10**18)
    K=F(7222594158758441,10**18)
    s=F(16792553561,10**12)
    assert B+T==F(11,250) and s<T and (T-s)**2>=4*s*K
    E0=F(ceil(total(hi)*10**15),10**15)
    l,r=0,44*10**9
    while r-l>1:
        m=(l+r)//2;v=F(m,10**12)
        if v<T and (T-v)**2>=4*v*E0:l=m
        else:r=m
    print('residual E x1e12',l)


if __name__=='__main__':
    small(*sys.argv[1:3])
    if len(sys.argv)>3:full(*sys.argv[3:])

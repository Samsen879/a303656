#!/usr/bin/env python3
"""Replay: python3 -I -B code/ray5.py .work/penta17.csv .work/pinned{1,2,3,4}.txt"""
from fractions import Fraction as F
from math import ceil,gcd,prod
from pathlib import Path
import csv
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from triangle import C,R,X
from pinned_check import fk,GRID,Q,SCHEDULE,CEILS

PLACES=(2,3,3,3)
RATES=(73,78,82,82)
FEES=(3,9,3,3)


def prefix(path,last):
    with path.open() as f:
        rows=csv.reader(f)
        assert next(rows)==['k','h','g','gcd','bits3','bits5']
        v=[tuple(map(int,r)) for r in rows]
    assert len(v)>=last
    for k,(j,h,g,t,bx,by) in enumerate(v,1):
        assert j==k and h==g==5*3**k
        if k<=10:
            # Use Phi_3(x^5)/Phi_3(x) directly.
            def phi(x):
                a=x**(3**(k-1))
                b=a**5
                z,r=divmod(b*b+b+1,a*a+a+1)
                assert not r
                return z
            x,y=phi(-3),phi(5)
            assert x.bit_length()==bx and y.bit_length()==by and gcd(x,y)==t
        if t>1:
            for p in fk.factorize(t):
                assert fk.periods(p)==(h,g)
                assert p%4==1 or p<=10**7
            print('signed',j,t,h)
    print('completed signed levels',len(v))


def count(n=18):
    A=sum(c/d for c,d in zip(C,PLACES))/4
    assert A<33 and sum(c/d for c,d in zip(R,PLACES))/4<6
    cost=F(0)
    y=F(29241,10000)
    assert y**3>25
    for k in range(n,100):
        d=0
        while 40*3**d<3*k:d+=1
        v=(F(8,3)+F(1,3**k)+F(4,3*k))/(2*k-d)
        assert v<1
        cost+=33*y*X**k*v
    # For k>=100 use 3^k as an upper bound for the number.
    far=33*y*X**100/(1-X)
    inv=F(150,10*3**n)*F(3,2)*(1+F(11,10)*(F(n)+F(1,2)))
    print('loss x1e12 up',n,*[ceil(t*10**12) for t in (cost,far,inv,cost+far+inv)])
    if n==18: assert cost+far+inv<F(31,1000)
    if n==17: assert cost+far+inv<F(47,1000)


def rescale(path,m):
    delta={q:F(d,100) for q,d in zip(Q,SCHEDULE[m-1])}
    I={q:1/(1-d) for q,d in delta.items()}
    direct={}
    bills=[F(0),F(0)]
    txt=path.read_text().splitlines()
    assert txt[:2]==[f'info 332397 10 77647 {m}','pairs 26671430']
    for line in txt[2:]:
        typ,*f=line.split()
        if typ=='group':
            q,_,_,cost=map(int,f)
            direct[q]=F(cost,GRID)
        else:
            q,h,w,s,c,k=map(int,f)
            assert q!=5 and h in (0,1)
            I0=I[0]**w*prod(I[j] for r,j in enumerate(Q[:-1]) if s>>r&1)
            val=F(k*(1+h),GRID)*I0/(4*(delta[q]-direct[q])*(1-delta[q]))
            bills[s&1]+=val
    assert ceil(sum(bills)*10**12)==CEILS[m-1]
    d=F(RATES[m-1],100)
    assert direct[5]+F(PLACES[m-1]-1,25)<d
    new=bills[0]+bills[1]*(1-delta[5])/(1-d)
    upper=ceil(new*10**12)
    print('m, free points, unaffected x1e12 up, new x1e12 up, allowed per mille',
         m,PLACES[m-1]-1,ceil(bills[0]*10**12),upper,FEES[m-1])
    c=F(upper,10**12)
    b=F(FEES[m-1],1000)
    assert 1-c-b>0 and (1-c-b)**2>4*c*b


if __name__=='__main__':
    assert __debug__
    path,*bills=sys.argv[1:]
    assert len(bills)==4
    prefix(Path(path),17)
    count(17)
    count(18)
    for m,path in enumerate(bills,1):
        rescale(Path(path),m)

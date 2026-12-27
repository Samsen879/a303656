#!/usr/bin/env python3
"""Replay: python3 -I -B code/primitive.py .work/pinned{1,2,3,4}.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ray5 import Q,GRID,SCHEDULE,CEILS,C,R,X,RATES,PLACES

ALLOW=(19,75,21,20)


def head():
    cap=[n-1 for n in PLACES]
    assert cap==[1,2,2,2]
    assert sum(c/u for c,u in zip(C,cap))/4<52
    assert sum(c/u for c,u in zip(R,cap))/4<12
    z=F(0)
    for k in range(18,100):
        d=0
        while 40*3**d<3*k:d+=1
        v=(F(8,3)+F(1,3**k)+F(4,3*k))/(2*k-d)
        z+=52*F(29241,10000)*X**k*v
    z+=52*F(29241,10000)*X**100/(1-X)
    z+=F(300,10*3**18)*F(3,2)*(1+F(11,10)*(18+F(1,2)))
    assert z<F(48,1000)
    print("reserved head loss x1e12 up",ceil(z*10**12))


def check(path,m):
    rates=[F(x,100) for x in SCHEDULE[m-1]]
    prior=dict(zip(Q,rates))
    current=prior.copy()
    current[5]=F(RATES[m-1],100)
    allb=[]
    for delta in (prior,current):
        inv=[F(1)]
        for q in Q[:-1]:
            inv+=[x/(1-delta[q]) for x in inv]
        last=[(1-delta[0])**(-j) for j in range(7)]
        M=dict.fromkeys(Q,F(0))
        direct={}
        contents=path.read_text().splitlines()
        assert contents[:2]==[f"info 332397 10 77647 {m}","pairs 26671430"]
        for line in contents[2:]:
            t,*r=line.split()
            if t=='group':
                q,n,total,w=map(int,r)
                direct[q]=F(w,GRID)
                if delta is current:
                    # q=0 is the block 47..5*10^6; one uniform overestimate.
                    direct[q]+=F(1,(q or 47)**2)
                    if q==5:direct[q]+=F(PLACES[m-1]-2,25)
                assert direct[q]<delta[q]
            else:
                assert t=='bin'
                q,pair,tail,mask,n,c=map(int,r)
                M[q]+=F(c*(1+pair),GRID)*inv[mask]*last[tail]
        bill=sum(M[q]/(4*(delta[q]-direct[q])*(1-delta[q])) for q in Q)
        assert M[5]==0 and isinstance(bill,F)
        allb.append(ceil(bill*10**12))
    assert allb[0]==CEILS[m-1]
    t=F(allb[1],10**12)
    y=F(ALLOW[m-1],10000)
    assert 1-t-y>0 and (1-t-y)**2>4*t*y
    print("m,bill x1e12 up,allowance",m,allb[1],y)


def kernel():
    # Cases with mandatory deleted states and overlap. Check all rational meshes.
    for N in (9,25,49,121):
        for j in (1,2,4):
            for union in range(j,N+1):
                for v in (F(1,4),F(46,100),F(1,2),F(73,100),F(82,100)):
                    p=F(j,N);a=F(union,N)
                    if p>=v:continue
                    good=1/(1-a) if a<=v else 1/(1-v)
                    bad=F(0) if a<=v else (a-v)/((1-v)*(a-p))
                    assert 0<=bad<=1/(1-v) and 0<=good<=1/(1-v)
                    assert (1-a)*good+(a-p)*bad==1
                    assert (a-p)*bad==max(F(0),a-v)/(1-v)
    print('mandatory support kernel tests pass')


if __name__=="__main__":
    assert __debug__ and len(sys.argv)==5
    head()
    kernel()
    for level,path in enumerate(sys.argv[1:],1):
        check(Path(path),level)

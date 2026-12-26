#!/usr/bin/env python3
"""Replay here: python3 -I -B -S code/bridge.py  (C++17 and Python stdlib)."""
from fractions import Fraction as F
from hashlib import sha256
from math import prod, gcd, lcm
from pathlib import Path
import os
import resource
import subprocess as sp
import sys

ROOT=Path(__file__).resolve().parents[1]
BIN=ROOT/".work.tmp"/"bridge"
RANK_SHA="79bc595d0a3bc15cbf9e95fa4eabc46961bc6ec2c3030051af6e6838d8be2280"
SCREEN_SHA="51627d0e0ea2ae9436753735f76bdcea4ac61e5449460e8a73e700bda9676065"
BASE=500000000
CUT=4000000000
PRIMES=[3,5,7,11,13,17,19,23,29]
LIMIT=250000
SCALE=1000
sys.path.insert(0,str(ROOT/"code"))
from cover import fk


def digest(path):
    bits=sha256()
    with path.open('rb') as fp:
        for part in iter(lambda:fp.read(1<<20),b''):
            bits.update(part)
    return bits.hexdigest()


def up(x,y):
    assert x>=0 and y>0
    return (x+y-1)//y


def cubic(x,y):
    # Minimal integer j >= SCALE (x/y)^(1/3).
    a=x*SCALE**3
    b=0
    top=1<<((a.bit_length()+2)//3)
    while b<top:
        j=(b+top)//2
        if j**3*y>=a:
            top=j
        else:
            b=j+1
    assert (b-1)**3*y<a<=b**3*y
    return b


def logs(x):
    t=F(x-1,x+1)
    s=sum(2*t**i/i for i in range(1,501,2))
    return s,s+2*t**501/(501*(1-t*t))


def small_checks():
    l2,h2=logs(2)
    l3,h3=logs(3)
    l5,h5=logs(5)
    assert h2<F(7,10) and l3>F(107,100) and l5>F(321,200)
    u=(l3/h5).limit_denominator(1<<64)
    d=u.denominator
    assert 2**40<d<=2**64
    assert max(abs(l3/h5-u),abs(h3/l5-u))*2**41*d<1
    assert 66*h2<47
    assert 2**22*41**2+1<2**40//100
    assert all(27*min(3**i,5**j)<=25*max(3**i,5**j)
               for i in range(1,10) for j in range(1,7))
    assert F(2,27)>F(1,14)
    assert prod(PRIMES)>BASE and prod(PRIMES+[31])>CUT
    assert prod(1+F(p*p,(p-1)**3) for p in PRIMES)<6
    assert (1+F(31**2,30**3))**5<31
    assert prod(F(p-1,p) for p in PRIMES)>F(1,4)
    assert 21*(BASE//LIMIT+1)<3*(LIMIT//4)//4
    assert F(2*2000**2*6,BASE)==F(96,1000)
    # Mean and the infinite union bound in BRIDGE.
    assert F(27,10)**21>1000000001
    assert F(27,10)**13>200000
    assert 4*2*(1+2*13)*200000*10<BASE
    assert 100**7>40**8
    assert 5*F(8,7)*F(10,27)+F(1,10)<F(23,10)
    assert 21*23<500
    assert F(27,10)**9>4000 and F(27,10)**21>513352261*F(4,3)
    assert 2**7>=F(3,2)**8
    assert 2*4000**2*19*F(3,10)**23<F(1,1000)
    assert 8*F(3,10)**11<F(1,2)
    print("log3/log5 witness",u,"elementary bounds PASS")
    # Test angular count by exact determinants on all primitive representatives.
    pts=[(i,j,2*max(i,0)+3*max(j,0) if 2*i+3*j>=0 else
              2*max(-i,0)+3*max(-j,0))
         for i in range(13) for j in range(-8,9)
         if gcd(i,j)==1 and (i or j>0)]
    cnt=0
    for d in range(1,40):
        for v in range(d):
            for t in range(1,25):
                size=sum(t>=r and (i+v*j)%d==0 for i,j,r in pts)
                assert size<=1 or 2*size*d<=t*t
                cnt+=1
    print("hexagon sublattices",cnt)


def compile_and_run():
    BIN.mkdir(parents=True,exist_ok=True)
    os.environ.update(TMPDIR=str(BIN))
    for job in ("prefix_ranks","prefix_screen"):
        sp.run(["g++","-O3","-std=c++17","-Wall","-Wextra",ROOT/"code"/(job+".cpp"),
                "-o",BIN/job],check=True,timeout=180)
    for n in (10000,10**9):
        ranks,screen=BIN/"ranks.bin",BIN/"screen.txt"
        sp.run([BIN/"prefix_ranks",str(n),ranks],check=True,timeout=1800)
        sp.run([BIN/"prefix_screen",str(n),ranks,screen],check=True,timeout=1800)
        if n==10000:
            cross_check(n,ranks,screen)
        else:
            assert digest(ranks)==RANK_SHA and digest(screen)==SCREEN_SHA
            print("ranks",RANK_SHA,"screen",SCREEN_SHA)
    return screen


def cross_check(n,ranks,screen):
    import struct
    L={}
    got=list(struct.iter_unpack("=II",ranks.read_bytes()))
    labels=[p for p in range(7,n+1,4) if fk.is_inert(p)]
    assert [p for _,p in got]==labels
    for D,p in got:
        h,g=fk.periods(p)
        assert lcm(h,g)==D
        L[D]=L.get(D,F(0))+F(7*p.bit_length(),10)
    rows=[list(map(int,line.split())) for line in screen.read_text().splitlines()]
    b=0
    for e,m,psi,xi in rows:
        used=[(D//e,l) for D,l in L.items() if D%e==0]
        assert sum(l for _,l in used)*10==m
        assert sum(l/d for d,l in used)*1000<=psi
        if e<=99:
            assert sum(x*y/lcm(d,g) for d,x in used for g,y in used)<=xi
            b+=len(used)**2
    print("fibrekit",len(labels),"rows",len(rows),"lcm pairs",b)


def bounds(path):
    phi=list(range(LIMIT+1))
    for r in range(2,LIMIT+1):
        if phi[r]==r:
            for j in range(r,LIMIT+1,r):
                phi[j]-=phi[j]//r
    cost={}
    for i,line in enumerate(path.read_text().splitlines()):
        e,m,h,x=map(int,line.split())
        assert e==2*i+1<=LIMIT
        assert 0<=m<=5133522604 and 0<=h<=81606 and 0<=x<=5718
        f=phi[e]
        if 4*m<30*max(2000,f):
            continue
        # M=m/10, Psi=h/1000. a=3f/4. C=2.
        # Low contribution: min(M/1500,(8 M^2/f^2)^(1/3)).
        low=min(up(m*SCALE,15000),cubic(8*m*m,100*f*f))
        # Mid contribution: 3 (2 M Psi / a^2)^(2/3).
        mid=cubic(1024*m*m*h*h,3*10**8*f**4)
        # High contribution: 2*(1+2*21)*Xi/a^2.
        high=up(86*16*x*SCALE,9*f*f)
        total=min(up(low+mid+high,SCALE),up(32*m*m,900*f*f))
        cost[e]=e*total
    assert i+1==LIMIT//2 and sum(cost.values())<=CUT//2
    end=max(cost)
    print("retained e",len(cost),"last",end,"total",sum(cost.values()))
    # Every e_0 obtained by prime compression has value <= e.
    tail=[0]*(end+2)
    for e in range(end,0,-1):
        tail[e]=max(tail[e+1],cost.get(e,0))
    count=0
    worst=(F(0),0,0)
    def visit(idx,t,divs):
        nonlocal count,worst
        if idx==len(PRIMES) or t*PRIMES[idx]>CUT:
            value=sum(tail[d] for d in divs)
            count+=1
            assert 20*value<13*max(t,BASE)
            worst=max(worst,(F(value,max(t,BASE)),t,value))
            return
        r=PRIMES[idx]
        visit(idx+1,t,divs)
        layer=divs
        while t*r<=CUT:
            t*=r
            layer=[d*r for d in layer if d*r<=end]
            divs=divs+layer
            visit(idx+1,t,divs)
    visit(0,1,[1])
    print("compressed",count,"worst",worst)
    return worst


if __name__=="__main__":
    assert __debug__ and len(sys.argv)<=2
    cap=4500*2**20
    resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
    small_checks()
    if len(sys.argv)==1:
        path=compile_and_run()
    else:
        path=Path(sys.argv[1])
        assert digest(path)==SCREEN_SHA
    bounds(path)

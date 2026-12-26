#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/haar_energy.py (C++17)."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,isqrt,lcm
from pathlib import Path
import os
import subprocess as sp
import sys

ROOT=Path(__file__).resolve().parents[1]
BIN=ROOT/".work.tmp"/"haar"
BASE=ROOT.parent/"n-tail-20261213"/"code"
sys.path.insert(0,str(ROOT/"code"))
sys.path.insert(1,str(BASE))
from cover import fk
from ordinary_check import read_dp,band

S=1<<56


def sq(x):
    a=x.numerator*10**34
    r=isqrt(a//x.denominator)
    assert r*r*x.denominator<=a<(r+1)**2*x.denominator
    return F(r+1,10**17)


def check_small(values):
    tops=defaultdict(list)
    for p in fk.inert_primes(7,10000):
        h,g=fk.periods(p)
        d=lcm(h,g)
        fac=fk.factorize(d)
        q=max(fac)
        H=max(h,g)
        tops[q].append((d//q**fac[q],(S+H-1)//H))
    result={q:sum(gcd(r,s)*a*b for r,a in sub for s,b in sub)
            for q,sub in tops.items()}
    assert result==values and len(result)==239
    print("fibrekit gcd matrix",sum(len(l)**2 for l in tops.values()),"PASS",flush=True)


def energy(hi):
    lines=sp.check_output([str(BIN/"energy"),str(hi)],cwd=BIN,text=True,timeout=2400).splitlines()
    v={int(q):int(a) for _,q,a in (s.split() for s in lines[:-7])}
    if hi==10000:
        check_small(v)
    else:
        assert hi==10**9 and not v
        print(*lines,sep="\n")
    x,n,k,R,t=map(int,lines[-7].split()[1:])
    assert (x,n,k)==((10000,618,239) if hi==10000 else (10**9,25424041,4777856))
    data=[]
    for i,line in enumerate(lines[-6:]):
        _,j,h=line.split()
        assert int(j)==i
        if v:
            assert int(h)==sum(a for q,a in v.items() if band(q)==i)
        data.append(F(int(h),S*S))
    return data


def old():
    path=BASE/"receipts"/"whole10.txt"
    assert sha256(path.read_bytes()).hexdigest()=="4eb85917987d3f22406d349ca610c8ea896cb90684b36f84279c6582d68a3254"
    gain=[F(0)]*6
    counts=[0,0]
    for line in path.read_text().splitlines():
        if line.startswith("bin "):
            k,i,j,t,n,b,g,_=map(int,line.split()[1:])
            counts[t]+=n
            assert g>=b
            gain[k]+=(1+t)*F(g-b-n,10**19)
    assert counts==[332397,26696714]
    path=BASE/"receipts"/"ordinary15.txt"
    assert sha256(path.read_bytes()).hexdigest()=="10f1f07dce97491701d10d6fdb7c71daa533aea3222be97f3c85fcd48d3b7e7e"
    _,v=read_dp(path)
    n0=500000000
    assert (F(9,4)+2)/n0<F(1,10**8)
    return gain,[F(4,5)*x/(F(4,3) if j<2 else F(25,16))+F(1,10**8)
                 for j,x in enumerate(v)]


def conclude(A):
    expected=list(map(int,"""1109838464088871773395769819918400
2094152529063350794431870688280715
179279892823778300839369750023421
73056396958917708738529462895359
4170232444106294672307416744864
160067933024708457652504180683""".split()))
    assert A==[F(a,S**2) for a in expected]
    gain,V=old()
    for name in ("A","C","X1"):
        k=[F(1) if name=="A" else F(4,3) if j<2 else
           (F(1) if name=="C" else F(25,16)) for j in range(6)]
        g=sum(z*(sq(x)+sq(y))**2 for z,x,y in zip(k,A,V))
        after=(sq(g)+F(1,10000)+F(1,100000))**2
        fix=sum(z*h for z,h in zip(k,gain))
        upper=after-fix+F(1,10**8)
        assert upper<{"A":F(700,1000),"C":F(877,1000),"X1":F(971,1000)}[name]
        print(name,"gcd",float(g),"with remainder",float(after),
              "gain",float(fix),"final",float(upper),flush=True)


if __name__=="__main__":
    BIN.mkdir(exist_ok=True,parents=True)
    sp.run(["g++","-std=c++17","-O3","-Wall","-Wextra",
            str(ROOT/"code"/"haar_energy.cpp"),"-o",str(BIN/"energy")],
           env=dict(os.environ,TMPDIR=str(BIN)),cwd=BIN,check=True)
    energy(10000)
    conclude(energy(10**9))

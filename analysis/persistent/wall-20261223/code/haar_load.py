#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/haar_load.py (g++ 17 mode)."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm
from pathlib import Path
import os
import subprocess as sp
import sys

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT/".work.tmp"/"haar"
sys.path.insert(0,str(ROOT/"code"))
from cover import fk
from common import natlog


def up(n,d):
    return (n+d-1)//d


def root8up(n):
    t = isqrt(isqrt(isqrt(n)))
    assert t**8 <= n < (t+1)**8
    return t+(t**8<n)


def native():
    DIR.mkdir(exist_ok=True,parents=True)
    exe = str(DIR/"load")
    sp.run(["g++","-std=c++17","-O3","-Wall","-Wextra",
            str(ROOT/"code"/"haar_load.cpp"),"-o",exe],
           cwd=DIR,env=dict(os.environ,TMPDIR=str(DIR)),check=True)
    scale=1<<44
    for hi in (10000,10**9):
        lines=sp.check_output([exe,str(hi)],cwd=DIR,text=True,timeout=1800).splitlines()
        tops={int(q):int(a) for _,q,a in (s.split() for s in lines[:-1])}
        x,n,k,pk,tail,ss,sl=map(int,lines[-1].split()[1:])
        assert x==hi and pk==tops[3]
        assert max(tops[q] for q in tops if q>3)==tops[5]>tail
        assert ss-sl==sum(a*a for q,a in tops.items() if q<=31)
        if hi<10**9:
            data=Counter()
            ps=list(fk.inert_primes(7,hi))
            for p in ps:
                h,g=fk.periods(p)
                H=max(h,g)
                q=max(fk.factorize(lcm(h,g)))
                data[q]+=up(scale*(2*H-1),2*H*(H-1))
            assert data==tops and len(ps)==n and k==len(data)
            assert sum(a*a for a in data.values())==ss
            assert tail==max(a for q,a in data.items() if q>31)
            print("fibrekit",n,k,"PASS",flush=True)
        else:
            assert n==25424041 and k==4777856
            assert pk==9723065984550 and tops[5]==6351618378117
            assert ss==168229779456739240857598629
            assert F(pk,scale)<F(553,1000) and F(tops[5],scale)<F(362,1000)
            assert F(ss,scale**2)<F(738,1000)**2
            assert F(2*ss-pk*pk,2*scale**2)<F(626,1000)**2
            print(*lines,sep="\n",flush=True)


def full_orders():
    cut=100002
    n0=500000000
    # Scale for C_j, q^(j/8-1), n0^(-j/8), S_q.
    sc=1<<60
    b=[root8up(up(sc**8,n0**j)) for j in range(5)]
    c=[sc]*5
    squares,peak=0,0
    prime=bytearray([1])*(cut+1)
    for q in range(3,cut,2):
        if not prime[q]:
            continue
        prime[q*q::2*q]=bytes(len(range(q*q,cut+1,2*q)))
        opt=sc
        for j in range(5):
            a=root8up(up(sc**8,q**(8-j)))
            assert 0<a<sc
            c[j]=up(c[j]*sc,sc-a)
            opt=min(opt,up(c[j]*a*b[j],sc**2))
        squares+=opt**2
        peak=max(peak,opt)
    print("rankin",cut,c[0],peak,squares)
    assert F(c[0],sc)<F(1026,100)
    assert F(peak,sc)<F(31,10000)
    assert F(squares,sc**2)<F(43,10000)
    assert F(1026,100)*cut/(cut-2)<F(103,10)
    norm=F(43,10000)+3*F(103,10)**2/cut
    assert norm*(1+F(1,10**8))**2<F(87,1000)**2
    assert F(31,10000)*(1+F(1,10**8))<F(32,10000)
    assert F(557,2000)<F(255,1000)*natlog(F(3))[0]
    assert F(366,1000)<F(255,1000)*natlog(F(5))[0]
    assert F(626+87,1000)+F(1,8000)+F(1,10000)<F(714,1000)
    print("support loads PASS",flush=True)


if __name__=="__main__":
    full_orders()
    native()

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/moment_floor.py test .work/moment_floor ; python3 -I -B -S code/moment_floor.py read code/receipts/mf20.txt"""
from fractions import Fraction as F
from math import isqrt,lcm
from subprocess import check_output,DEVNULL
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moment4 import fk,fac,params,band,B,I,price,kk,T,rate,parse

def read(txt):
    head,*rows=txt.splitlines()
    assert head.split()[0]=='moment_floor'
    y,lo,hi,Q,n,N,*t=map(int,head.split()[1:])
    assert t==[50,68,52,62] and y<=lo<hi and n>=N
    vals=[]
    for i,x in enumerate(rows):
        tag,j,*a=x.split()
        a=list(map(int,a))
        assert tag=='band' and i==int(j) and len(a)==7 and min(a)>=0
        assert a[1]>=a[2] and a[4]>=a[5]>=a[6]
        vals.append(a)
    assert len(vals)==6 and sum(z[0] for z in vals)==N
    return (y,lo,hi,Q,n,N),vals

def check(exe,Y,lo,hi,Q):
    header,data=read(check_output([exe,str(Y),str(lo),str(hi),str(Q)],stderr=DEVNULL,text=True))
    P=fk.inert_primes(lo+1,hi)
    ring=set(fk.primes_upto(hi))
    c=F(1);col={}
    for v in sorted(w for w in ring if 2<w<=Q):
        col[v]=c
        c=F(int(c*(1+rate(v)/(v-1))*2**50),2**50)
    out=[[0]*7 for _ in range(6)]
    for p in P:
        if max(fac(p//2))>Q:continue
        h,g,D,u,q,L,r,K=params(p);i=band(q)
        assert D==lcm(h,g)
        m=p//2//D
        t=[1+2*j*D for j in range(1,m,2) if 1+2*j*D>Y]
        ct=sum(x in ring for x in t)
        a=out[i];a[0]+=1;a[1]+=len(t);a[2]+=ct;a[3]=max(a[3],m)
        z=col[q]
        for l,e in sorted(fac(r).items()):
            z=F(int(z*price(l**e)*2**50),2**50)
        for j,mul in enumerate((m,2*len(t)+1,2*ct+1)):
            main=F(9,8)*B[i]*kk(q)*mul*z/((q-1)*D)
            rad=4*B[i]*kk(q)*T*I(r)
            v=int(rad*2**68)*2**36//(D*L)
            v=isqrt(v)*2**10
            a[j+4]+=min(v,int(main*2**62))
    assert data==out
    assert header==(Y,lo,hi,Q,len(P),sum(z[0] for z in out))
    print('exact replay',*header)
def summarize(names):
    y,z,a=parse(Path('code/receipts/moment42b.txt').read_text())
    assert (y,z)==(400000000,2000000000)
    sums=[sum(x[i] for x in a) for i in (11,13,15)]
    for name in names:
        h,vals=read(Path(name).read_text())
        assert h[0]==y and h[1]==z
        z=h[2]
        inc=[sum(x[i] for x in vals) for i in (4,5,6)]
        sums=[a+4*b for a,b in zip(sums,inc)]
        print(h,'window x10^15',*(v*10**15//2**62 for v in inc))
        print('cumulated x10^15',*(v*10**15//2**64 for v in sums))
        print('exceeds',*(F(v,2**64)>T for v in sums))
def smooth(names):
    sums=[0]*3
    z=400000000
    for name in names:
        h,vals=read(Path(name).read_text())
        assert h[0]==400000000 and h[1]==z and h[3]==10000
        z=h[2]
        inc=[sum(x[i] for x in vals) for i in (4,5,6)]
        sums=[a+b for a,b in zip(sums,inc)]
        print(h,'smooth x10^15',*(v*10**15//2**62 for v in inc))
        print('cumulated x10^15',*(v*10**15//2**62 for v in sums))
        print('times 8/9 x10^15',*(v*8*10**15//(9*2**62) for v in sums))
        print('exceeds',*(F(v,2**62)>T for v in sums))
if __name__=='__main__':
    assert __debug__
    if sys.argv[1]=='test':
        for args in ((1000,2000,20000,100),(1000,12000,120000,300),(8000,8000,72000,1000),
                     (200000,1950000,2000000,10000),(520000,1050000,1050900,65000)):
            check(sys.argv[2],*args)
    elif sys.argv[1]=='smooth':smooth(sys.argv[2:])
    else:summarize(sys.argv[2:])

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/smooth_panel.py test .work/smooth_panel ; python3 -I -B -S code/smooth_panel.py run .work/smooth_panel .work/res4.bin >.work/smooth4.csv"""
from math import gcd,lcm
from pathlib import Path
from struct import iter_unpack
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,Cell
from direct import cut
MOD=(1,3,5,7,9,15,21,105)


def root(x,a,b):
    v=x**a
    i,j=1,x
    while j-i>1:
        k=(i+j)//2
        if k**b>v:j=k
        else:i=k
    assert i**b<=v<(i+1)**b
    return i


def args(x,hi):
    return x,hi,root(x,453,1000),root(x,3867,5000),root(2*x,3867,5000)


def test(exe):
    for x,hi in [(1000,2000),(10000,20000),(10**5,10**5+20000),(2*10**9,2*10**9+40000),
                 (3*10**9,3*10**9+40000),(3999960000,4*10**9)]:
        A=args(x,hi)
        b,lo,high=A[2:]
        scores={d:[0]*11 for d in MOD}
        rec=[]
        for p in range(x+3,hi,4):
            if not fk.is_prime(p):continue
            c=Cell(*fk.periods(p))
            ff=fac((p-1)//2)
            prime=max(ff);full=max(l**i for l,i in ff.items())
            q=c.ell
            sm=int(full<=b)
            large=int(q*q>2*x and c.h%q==0 and c.g%q==0)
            rem=c.D>300001 and p>cut(q,fac(c.D)[q])
            if rem:rec.append((p,q,c.h,c.g))
            u=((p.bit_length()-1)**2<<64)//c.D
            v=[1,int(prime<=b),sm,large,sm*(c.H<=lo),sm*(c.H>high),int(rem),sm*rem,rem*(c.H>high),sm*u,rem*u]
            for d in MOD:
                if (p-1)%d==0:
                    scores[d]=[a+t for a,t in zip(scores[d],v)]
        with TemporaryDirectory(dir=Path(__file__).resolve().parents[1]/'.work') as wd:
            fname=Path(wd)/'res.bin'
            lines=check_output([exe,*map(str,A),fname],text=True).splitlines()
            assert lines[0]=='window,'+','.join(map(str,A))
            assert len(lines)==1+len(MOD)
            for d,line in zip(MOD,lines[1:]):
                assert list(map(int,line.split(',')))==[d]+scores[d]
            assert list(iter_unpack('<IIII',fname.read_bytes()))==sorted(rec,key=lambda t:(t[1],t[0]))
        print('PASS',x,scores[1][0],len(rec))


def main():
    if sys.argv[1]=='test':
        test(sys.argv[2])
    elif sys.argv[1]=='run':
        for x in [10**4,10**6,10**8,2*10**9]:
            print(check_output([sys.argv[2],*map(str,args(x,2*x)),sys.argv[3] if x==2*10**9 else '-'],text=True),end='',flush=True)
    else:raise ValueError
if __name__=='__main__':main()

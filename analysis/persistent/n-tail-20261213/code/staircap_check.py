#!/usr/bin/env python3
"""From here: python3 -I -B code/staircap_check.py .work/staircap code/receipts/cap400.txt code/receipts/ex400.txt"""
from collections import Counter
from math import ceil,gcd,lcm
from fractions import Fraction as F
from pathlib import Path
import subprocess,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,band,divisors,multiplier,inflation,fee,bounds
from ordinary_check import sq,show
from staircap import b,cap,rate,steps,integral


def grid(x,n,hi):
    v=x*2**n
    return F(ceil(v) if hi else int(v),2**n)


def parse(source):
    header,*lines=source.splitlines()
    lo,hi,count,m,n,j=map(int,header.split()[1:])
    assert (m,n,j)==(56,78,72)
    bands=[tuple(map(int,x.split()[1:])) for x in lines]
    assert len(bands)==6 and [row[0] for row in bands]==list(range(6))
    assert all(y<=x and lo<=hi and v<=u and lo<=v and hi<=u for k,p,q,x,y,lo,hi,v,u in bands)
    assert sum(row[1] for row in bands)==count
    return lo,hi,count,bands


def window(exe,lo,hi):
    data=subprocess.check_output([exe,str(lo),str(hi)], text=True)
    a,z,c,bands=parse(data)
    cells=[Cell(*fk.periods(p)) for p in fk.inert_primes(7,hi) if p>lo]
    assert (a,z,c)==(lo,hi,len(cells))
    for k,n,r,x,y,ml,mh,ol,oh in bands:
        rows=[v for v in cells if band(v.ell)==k]
        assert n==len(rows) and r==len({v.ell for v in rows})
        assert x==sum(len(divisors(v.r)) for v in rows)
        assert y==sum(rate(d,cap(v))>0 for v in rows for d in divisors(v.r))
        actual=steps([(v,1) for v in rows])
        assert ml<=actual*2**72<=mh
        # Invert the order of summation: group by common divisor rather than by prime.
        for upper,mc,oc in [(False,ml,ol),(True,mh,oh)]:
            new=old=F(0)
            for q,d in {(v.ell,d) for v in rows for d in divisors(v.r)}:
                accum=F(0)
                group=sorted([v for v in rows if v.ell==q and v.r%d==0],key=lambda v:(-cap(v),v.r,v.L))
                for v in group:
                    w=grid(F(inflation(v.r),v.H),56,upper)
                    z=grid((w+accum)**2-accum**2,78,upper)*multiplier(q)
                    new+=grid(rate(d,cap(v))*z,72,upper)
                    old+=grid(b(d)*z,72,upper)
                    accum+=w
            assert (mc,oc)==(new*2**72,old*2**72)
    print('staircap PASS',lo,hi,len(cells))


def summary(file,other):
    lo,hi,count,bands=parse(Path(file).read_text())
    assert (lo,hi,count)==(10**7,400000000,10336320)
    (B0,B,EL,EH,*_),*_=bounds(path=other)
    c0,C,e0,E=[F(sum(row[i] for row in bands),2**72) for i in (5,6,7,8)]
    assert EL<=E and e0<=EH and B<=c0<=C<=e0
    for k,n,r,x,y,ml,mh,ol,oh in bands:
        print(k,n,r,x,y,show(F(mh,2**72),15))
    print('full',sum(row[3] for row in bands),sum(row[4] for row in bands))
    print("cap",int(c0*10**15),ceil(C*10**15),"lcm",int(e0*10**15),ceil(E*10**15))
    for t in [97,110,115,120,125,126,127,128,130]:
        v=F(1,64)+F(t,1000)
        print(t,show(B+2*sq(C)*v+v*v,15))


if __name__=="__main__":
    assert __debug__
    for lo,hi in [(3,7),(3,500),(11,1500),(3,5000),(20000,26600)]:window(sys.argv[1],lo,hi)
    if len(sys.argv)>2:summary(*sys.argv[2:])

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/order_need.py"""
from collections import defaultdict
from fractions import Fraction as F
from math import log
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,fee,Cell

def test():
    count=0
    for x in (5000,10000,20000,40000,80000,160000):
        v=defaultdict(list)
        y=int(x**.453)
        while y**1000>x**453:y-=1
        while (y+1)**1000<=x**453:y+=1
        for p in fk.inert_primes(x+1,2*x):
            if max(t**i for t,i in fac(p-1).items())<=y:
                c=Cell(*fk.periods(p))
                assert c.ell<=y
                v[c.ell].append(c)
        b=F();n=0
        for rows in v.values():
            for u in rows:
                for w in rows:
                    cost=fee(u,w)
                    assert cost*u.H*w.H>=1
                    b+=cost;n+=1
        reverse=sum(F(1,u.H) for rows in v.values() for u in rows)
        assert reverse**2<=len(v)*b
        flags=sum(2*sum(l**j<=y for j in range(1,y.bit_length()+1)) for l in fk.primes_upto(y) if l!=2)
        assert len(v)<=flags<=16*y/log(x)
        print(x,sum(map(len,v.values())),len(v),flags,n,round(float(b),9))
        count+=n
    print('terms',count)
    assert F(32,5)/F(453,1000)<15
    assert F(16*44,1000)/10000**2<F(1,10000)**2
    assert F(1)-F(453,2000)-F(3867,5000)==F(1,10000)
if __name__=='__main__':test()

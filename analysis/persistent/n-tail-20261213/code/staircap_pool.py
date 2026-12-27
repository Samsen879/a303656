#!/usr/bin/env python3
"""From here: python3 -I -B code/staircap_pool.py code/receipts/native200.csv"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fac,divisors,multiplier,inflation
from native_check import read
from staircap import b,cap,rate,steps
from growth import eighth,local
from ordinary_check import sq,show


def test_local():
    for ell in fk.primes_upto(100):
        if ell<3:continue
        I=inflation(ell)
        for w in (F(1),eighth(ell,False),eighth(ell,True)):
            y=w/ell
            base=1+I*y/(1-y)
            for j in range(9):
                actual=sum(inflation(ell**i)*y**i for i in range(j,10))+I*y**10/(1-y)
                assert actual==base*(I*y**j/(1+(I-1)*y) if j>0 else 1)
            # Sum b(ell^j) times the squared row exactly, j=0; j=1; j>=2.
            val=base**2+b(ell)*(I*y/(1-y))**2+b(ell**2)*(I*y*y/(1-y))**2/(1-ell*y*y)
            assert val==local(ell,w)
    print("Euler rows and norms PASS")


def pool(cells,U):
    # Finite nonnegative rational reference, not an approximation to G12.
    ao=Counter()
    loads=defaultdict(Counter)
    ref=Counter()
    for D,u in U.items():
        x=Cell(D,D)
        for e in divisors(x.r):
            ref[x.ell,e]+=u*inflation(x.r)/D
    residual=[]
    for x in sorted(cells,key=lambda v:-cap(v)):
        a=F(x.D,x.H)
        left=max(F(0),U.get(x.D,0)-ao[x.D])
        z=1-min(a,left)/a
        ao[x.D]+=a
        residual.append((x,z))
        for e in divisors(x.r):
            t=rate(e,cap(x))
            if t:loads[x.ell,e][t]+=F(inflation(x.r),x.H)
    out=F(0)
    for (q,e),tab in loads.items():
        s=sum(tab.values())
        prev=0
        for t,a in sorted(tab.items()):
            out+=multiplier(q)*(t-prev)*max(F(0),s-ref[q,e])**2
            s-=a
            prev=t
    high=steps(residual)
    refnorm=steps([(Cell(d,d),t) for d,t in U.items()])
    actual=steps([(x,1) for x in cells])
    old=steps([(Cell(d,d),max(F(0),a-U.get(d,0))) for d,a in ao.items()])
    assert 0<=out<=high<=old
    assert actual<=(sq(refnorm)+sq(out))**2
    print("n, pooled, after D subtraction, uncapped x10^12",len(cells),*(int(x*10**12) for x in [out,high,old]))


def check(fn):
    cells=[x[0] for p,x in read(fn,200001).items() if p>400000000 and p%4==3]
    assert len(cells)==2
    z=steps([(x,1) for x in cells])
    assert z<F(5,10**9)
    print("<=200001 unpooled",show(z,18))
    # Check final bound with rounded-up printed constants, separately from raw receipts.
    x=F(1,64)+F(120,1000)
    b0=F(2790843004144,10**15)
    c0=F(6888016130113,10**15)
    total=b0+2*sq(c0)*x+x*x
    assert total<F(43697125893,10**12)
    print("printed inputs",show(total,15))


if __name__=="__main__":
    assert __debug__
    test_local()
    for hi in [500,5000]:
        cells=[Cell(*fk.periods(p)) for p in fk.inert_primes(7,hi)]
        pool(cells,{x.D:F(x.D%11+1,9) for x in cells})
    cells=[Cell(h,g) for h,g in [(45,45),(15,9),(45,15),(45,45),(15,9),(7,15),(105,5),(21,5),(105,105),(3,5),(5,3)]]
    pool(cells,{45:F(7,2),105:F(3,2),15:F(5),25:F(9)})
    check(sys.argv[1])

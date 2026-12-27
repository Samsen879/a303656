#!/usr/bin/env python3
"""Here: python3 -I -B -S code/top_cut.py"""
from fractions import Fraction as F
from collections import defaultdict
from math import lcm,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from shared_power import primepart

def check():
    # on a small panel, use b=D/H; a rational surrogate R for the total cap
    # and the integer bit length in place of the logarithmic allowance
    n=labels=0
    for j in range(3,18):
        B=defaultdict(F);Dcount=defaultdict(F)
        R=F(1,(j-1)**2)
        for p in fk.inert_primes(7,100001):
            h,g=fk.periods(p);D=lcm(h,g);b=D//max(h,g)
            q=max(fac(D));L=primepart(D,q);nu=fac(D)[q]
            C=(p-1)//(2*D)
            if C*b*(1+L.bit_length())*nu**2<=R*L:
                labels+=1
                B[(q,D//L)]+=F(b,L)
                Dcount[D]+=F(b,L)
        for D,x in Dcount.items():assert x*fac(D)[max(fac(D))]**2<=R
        for (q,r),x in B.items():
            assert x<2*R
            assert sum(B.get((q,t),0) for t in divisors(r))<=2*R*len(divisors(r))
            n+=1
    print('surrogate labels, low supports',labels,n)
    assert F('0.005181480011749123')+F('0.038818519988250877')==F('.044')
    assert F('.798137')+F('.044')/F('.219')+F(1,2**100)<F('.9991')
    assert F('.78')+F('.219')+2*F(1,2**20)<1
    print('common reserve total upper',float(F('.798137')+F('.044')/F('.219')+F(1,2**100)))

if __name__=='__main__':check()

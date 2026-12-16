#!/usr/bin/env python3
"""Here: python3 -I -B -S code/sparse_mass.py"""
from math import gcd,lcm,prod
from fractions import Fraction as F
from collections import defaultdict,Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import lift as c,log,exp

def constants():
    b=2**23
    t=c('1.035');A=1/(1-c(1)/2**21)
    assert t*A*A-1-t*log(t)+c('.0005')<'-.0001'
    assert 4*t*c('1.02')*(128+c('.55'))+4<560
    assert 560+log(6)+log(30000)+100*log(2)<c('.0001')*b
    assert 1/(1-1/exp('.0001'))<20000
    assert 1/(4*c(1)/2**23*(1-c(1)/2**21))<2048**2
    assert 1-1/c('1.00025')>c(1)/4100
    assert log(b)*2+log(4100*100)<c('.002')*b
    assert log(2048)+log(3*b)/2<log(b)*2
    assert 4+log(b)*6+10<b
    print('endpoint tests passed')
def cases():
    # Small exact base and rank checks. Any selected subset of the fibre is allowed.
    P=fk.inert_primes(5,2000)
    for axis in (0,1):
        tbl=defaultdict(int)
        for p in P:
            t=fk.periods(p)[axis]
            tbl[t]+=p.bit_length()-1
        for t,n in tbl.items():
            assert n<5*t
    stats=Counter()
    for parity,v in product(fk.CLASSES,range(3)):
        cells=[]
        for p in fk.inert_primes(5,109):
            h,g=fk.periods(p)
            z=(0,1,3**parity[0]+5**parity[1])[v]%p
            L=fk.fibre(p,parity,z)
            cells.append((h,g,L if p%3==1 else L[::2]))
        for (h,g,F1),(a,b,F2) in product(cells,repeat=2):
            for S in (3,5,7,11):
                def lo(t):return prod(q**e for q,e in fac(t).items() if q<S)
                hi=lcm(h//lo(h),g//lo(g));hj=lcm(a//lo(a),b//lo(b))
                if gcd(hi,hj)==1:continue
                x=gcd(lo(h),lo(a));u=gcd(lo(g),lo(b))
                n=sum((i-k)%x==0 and (j-r)%u==0 for i,j in F1 for k,r in F2)
                cond=F(n*x*u,h*g*a*b)
                def hist(H,G,L):
                    t,w=lo(H),lo(G)
                    counts=Counter((i%t,j%w) for i,j in L)
                    return lambda y,z:F(counts[y%t,z%w]*t*w,H*G)
                f=hist(h,g,F1);d=hist(a,b,F2)
                m=lcm(lo(h),lo(a));k=lcm(lo(g),lo(b))
                assert cond==sum(f(i,j)*d(i,j) for i in range(m) for j in range(k))/(m*k)
                assert cond<=F(len(F1)*len(F2)*x*u,h*g*a*b)
                stats['tests']+=1
                stats['positive']+=n>0
                stats['strict']+=n<len(F1)*len(F2)
    print(stats)
if __name__=='__main__':
    assert __debug__
    constants()
    cases()

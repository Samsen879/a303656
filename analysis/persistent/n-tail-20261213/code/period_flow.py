#!/usr/bin/env python3
"""Here: python3 -I -B -S code/period_flow.py"""
from math import log,exp,sqrt,ceil,floor,lcm,comb
from random import Random
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors,Cell,inflation
from batch import model

def divisors_bound():
    n=0
    for j in range(1,30):
        for m in range(1,41):
            assert (j+1)**m<=comb(j+2**m-1,j)
            n+=1
    for m in range(1,5):
        for j in range(1,8):
            S=set()
            for x in product(range(j+1),repeat=m):
                a=tuple(sum(2**i for i,v in enumerate(x) if v>=k) for k in range(1,j+1))
                assert a not in S
                S.add(a)
    print('divisor checks',n)

def cuts():
    # Logarithmic weights in units of V. No integer with log log D = b is built.
    rng=Random(303656);counts=Counter()
    for b in (1000.,1000.6,2000.,5000.,10000.,1e6):
        z=log(b);w=b/2-2*z;A=1-5*z/b;G=ceil(b);m=floor(b/4)
        nv=exp(-b/2)*sqrt(b) # V/n
        rv=(b+z)/2 # log V
        eta=2**-25/(b*b)**2/G
        assert (log(4)+rv-log(w))/(m-1)<=log(16)
        assert log(16*m/eta)<10*z
        assert 2*nv+(A+1/b)**2*b/(2*w)<1
        assert .95*w>.4*b and 2.2*w>b
        assert 1+log(5)+(0.25*b)*log(2)+log(b+15)<rv-z
        assert -14*m*z/b+1+2/b<-1
        assert (1+2/b)*(1-52*z/b)<=1-50*z/b
        print('b, cap/V, log K/b, area',b,1-50*z/b,log(16*m/eta)/b,(A+1/b)**2*b/(2*w))
        for _ in range(10000):
            T=[(rng.random()**.65*1.6,rng.random()) for i in range(18)]
            s=sum(v for x,v in T)
            # Each atom of log D/n at x=log prime/V contributes w/(bx) to the weighted tail.
            atoms=sorted((x,v/s*w/(b*x)) for x,v in T)
            t=sum(v for x,v in atoms)
            if t>=A:
                counts['first']+=1
                continue
            found=False
            for x,v in atoms:
                y=floor(x*G)/G if x<1 else 1
                if y>0 and y+t>=A:
                    found=True;break
                t-=v
            assert found
            counts['high']+=1
    print(counts)

def native():
    # Conditional probabilities initially over arbitrarily many independent high blocks.
    stat=Counter()
    for group in ((31,43,71,211),(31,43,71,127,211,631,883),(31,331)):
        for S in (3,5,7):
            cells={p:Cell(*fk.periods(p)) for p in group}
            Lo=lambda D:__import__('math').prod(h**k for h,k in fac(D).items() if h<S)
            R=lcm(*(Lo(x.D) for x in cells.values()))
            V=model(R)
            for q in (3,5,7,11):
                if q<S:continue
                A=[(p,x) for p,x in cells.items() if x.D%q==0]
                if not A:continue
                for c in fk.CLASSES:
                    B=Counter();terms=[]
                    for i,(p,x) in enumerate(A):
                        z=0 if p%3==2 else (3**c[0]+5**c[1])%p
                        sol=set(fk.fibre(p,c,z));r=Lo(x.D)
                        e=1 if not z else x.D//x.H
                        v=1+(i%3)
                        B[r]+=F(v*e*r,x.D)
                        cnt=Counter((a%r,b%r) for a in range(x.D) for b in range(x.D)
                                    if (a%x.h,b%x.g) in sol)
                        terms.append((v,r,cnt,(x.D//r)**2))
                    values=Counter(sum(F(v*cnt[a%r,b%r],size) for v,r,cnt,size in terms)
                                   for a,b in product(range(R),repeat=2))
                    K=max(B.values())
                    for m in (1,2,4,6):
                        lhs=sum(w*t**m for t,w in values.items())/R**2
                        mid=sum(y*sum(B[r] for r in divisors(t))**m for t,y in V.items())
                        rhs=K**m*sum(y*len(divisors(t))**m for t,y in V.items())
                        assert lhs<=mid<=rhs
                        stat['moments']+=1
    print(stat)

if __name__=='__main__':divisors_bound();cuts();native()

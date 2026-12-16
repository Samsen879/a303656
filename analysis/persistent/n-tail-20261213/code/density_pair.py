#!/usr/bin/env python3
"""Here: python3 -I -B -S code/density_pair.py"""
from math import gcd,lcm,prod
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors,inflation
from rms_window import log,exp,lift

def projections(st):
    # All real inert labels with small odd squarefree M | 1155.
    data={}
    for p in fk.inert_primes(5,500):
        M=(p-1)//2
        if 1155%M:continue
        h,g=fk.periods(p);D=lcm(h,g);q=max(fac(D))
        data[p]=(M,h,g,q,D//q)
    for c,z in product(fk.CLASSES,(0,1)):
        fibres={p:fk.fibre(p,c,(pow(3,c[0],p)+pow(5,c[1],p))%p if z else 0) for p in data}
        for p,(M,h,g,_,_) in data.items():
            for i,(m,s,t,q,r) in data.items():
                if M%q:continue
                d=gcd(M,r)
                x=gcd(s,d);y=gcd(t,d)
                U=Counter((a%x,b%y) for a,b in fibres[i])
                # Conditional probabilities, clearing the high denominators.
                val=0
                for a,b in fibres[p]:
                    x0=gcd(h,x);y0=gcd(g,y)
                    k=sum(v for (u,w),v in U.items() if (a-u)%x0==0 and (b-w)%y0==0)
                    val+=k*x0*y0
                assert val*max(s,t)<=d*len(fibres[p])*s*t
                st['cross']+=1
                st['positive partial']+=val>0 and 1<d<r
                st['unequal']+=s!=t
                st['self']+=p==i
                for a in U.values():
                    assert a*x*y*max(s,t)<=d*s*t
                    st['conditional']+=1
    for p,(M,h,g,q,r) in data.items():
        for i,(m,s,t,v,u) in data.items():
            if q!=v:continue
            assert inflation(lcm(r,u))**2>=inflation(r)*inflation(u)
            st['lower']+=1

def telescoping(st):
    # Local caps in arbitrary path order, with inequality measured on the product.
    for n in range(1,5):
        for a in product((F(0),F(1,7),F(1,2),F(2,3),F(1)),repeat=n):
            t=[F(j+1,25) for j in range(n)]
            g=[x/2 for x in t]
            for S in range(1<<n):
                actual=prod(min(F(3,2),1/(1-min(F(1,3),x+y))) if S>>j&1 else 2
                            for j,(x,y) in enumerate(zip(g,a)))
                plain=prod((1+x if S>>j&1 else 2) for j,x in enumerate(t))
                assert actual<=plain+2**(n+1)*sum(x for j,x in enumerate(a) if S>>j&1)
                st['path products']+=1
def constants():
    b=10**8-2
    assert 2*(F(1,2**22)+F(1,10**8)+F(1,25000000)+F(1,10**8))<F(1,10**5)
    assert log(2*10**8)+2*log(129)<128
    assert log(2)>F('.69') and log(2)<F('.7')
    assert (8*b+1+4*10**9)*log(2)+100000+2*(b+1)+log(2)+20*b+8*b*log(10)+log(128)<100*b
    assert F('.167')*F(5,4)+F('.001')<log(F('1.25'))
    assert 10**14*2**300<14*(b-1)**14
    assert log(10**11)+F(7,2)*log(127)<F(127,2)
    assert 2048**2*(127+2)**2/F('.96')<5*10**7*127**2
    assert F(1,2**22)*2048**2*4>F(3,2)
    assert log(3)*128<300
if __name__=='__main__':
    assert __debug__
    st=Counter()
    constants();projections(st);telescoping(st)
    print(st)

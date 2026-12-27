#!/usr/bin/env python3
"""Here: python3 -I -B -S code/kernel_packet.py"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from math import gcd,lcm,isqrt,prod
from fractions import Fraction as F
from collections import defaultdict,Counter
from unit_determinant import gauss,det,norm,clean,elt
from energy import fk
from rms_window import log

def lattice(ps):
    # Intersection in Hermite normal form: concatenate independent prime fields.
    h=lcm(*(fk.periods(p)[0] for p in ps))
    def solve():
        m=isqrt(h-1)+1
        baby={}
        y=tuple(1 for p in ps)
        for j in range(m):
            baby[y]=j
            y=tuple(t*9%p for t,p in zip(y,ps))
        b=tuple(pow(x,-1,p) for x,p in zip(y,ps))
        v=tuple(pow(25,-1,p) for p in ps)
        z=v
        for d in range(1,lcm(*(fk.periods(p)[1] for p in ps))+1):
            y=z
            for i in range(m):
                if y in baby:
                    return h,d,(i*m+baby[y])%h
                y=tuple(x*a%p for x,a,p in zip(y,b,ps))
            z=tuple(x*a%p for x,a,p in zip(z,v,ps))
        raise AssertionError
    h,d,t=solve()
    w,v=gauss((h,0),(t,d))
    assert abs(det(w,v))==h*d
    assert norm(w)<=2*h*d and norm(w)*norm(v)<=4*(h*d)**2
    if len(ps)==1:assert h*d==lcm(*fk.periods(ps[0]))
    return w,v

def check(ps,s):
    w,v=lattice(ps)
    A=prod(ps)
    assert all(pow(9,x,p)*pow(25,y,p)%p==1 for p in ps for x,y in (w,v))
    assert gcd(clean(elt(w)),clean(elt(v)))%A==0
    # Use binary height floor to put the packet into a dyadic interval.
    T=1<<((A.bit_length()-1).bit_length()-1)
    assert 2**T<=A<2**(2*T)
    assert (T*log(2))*(T*log(2))<36*norm(w)
    s['packets']+=1
    s['multilabel']+=len(ps)>1
    s['with extras']+=gcd(clean(elt(w)),clean(elt(v)))>A
    s['max det']=max(s['max det'],abs(det(w,v)))

def bounds():
    n=10**6
    assert (log(8*n)/(2*log(2))+1)<log(n)
    assert 2*log(2)>1
    assert 8*10**24*(144*60000*850+648*60000**2)*F(2048,2047)<10**38
    assert 12*F(5,12)==5
    assert 14*F(3,7)==6 and 14*F(1,14)==1
    assert 12*F(1,24)==F(1,2)
    assert F('.18')*12-F('1.15')>=F('.9')
    j=10000
    assert 60*log(10)+40*log(j)<F('.9')*j/log(j)
    # Aggregating threshold changes does not require recharging earlier groups.
    assert F(3,7)-F(1,14)>F(1,3)
    assert 3*2**380<29*j**29

if __name__=='__main__':
    assert __debug__
    bounds()
    s=Counter()
    L=defaultdict(list)
    for p in fk.inert_primes(5,20000):
        L[lattice([p])].append(p)
    for ps in L.values():check(ps,s)
    print('exact',s)
    s=Counter()
    groups=list(fk.inert_primes(5,700))
    for i in range(0,len(groups)-1,2):check(groups[i:i+2],s)
    print('intersections',s)

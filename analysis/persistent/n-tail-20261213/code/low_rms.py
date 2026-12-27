#!/usr/bin/env python3
"""Here: python3 -I -B -S code/low_rms.py"""
from collections import Counter
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
def check(n,stats):
    for p in fk.inert_primes(5,n):
        M=(p-1)//2;h,g=fk.periods(p);u=gcd(h,g);D=lcm(h,g)
        K=h*g;H=max(h,g)
        assert M%D==0 and D*u==K
        for c in fk.CLASSES:
            W=fk.fibre_counts(p,c)
            tables={d:(gcd(d,h),gcd(d,g)) for d in divisors(M)}
            for z,E in enumerate(W):
                pts=fk.fibre(p,c,z)
                assert len(pts)==E
                Z3=D**3 if not z else min(p**3,max(H**3,K**2))
                assert E**3*Z3<=(5*K)**3
                for d,(a,b) in tables.items():
                    r=gcd(d,D);v=gcd(r,u)
                    assert a*b==r*v
                    S=sum(t*t for t in Counter((i%a,j%b) for i,j in pts).values())
                    N=a*b*S # integral eta^2=N/K^2
                    assert N*H**2<=r*K*K
                    if not z:
                        assert N*D**2==r*K*K*(E>0)
                    elif Z3>H**3:
                        m=a*b
                        excess=S*p-2*(p+4*(K//m))*E
                        assert excess<=0 or excess**2<=400*p**2*(K//m)*E
                        assert N**3*Z3**2<=(95*r*K*K)**3 or v**3*Z3>K**3
                    if d!=r:stats['overlift']+=1
                    if z and v**3*Z3>K**3:stats['beyond']+=1
                    if not z and E:stats['zero line']+=1
                    if z and H**3<Z3<p**3:stats['middle']+=1
                    if z and Z3==p**3:stats['ambient']+=1
                    stats['tests']+=1
if __name__=='__main__':
    assert __debug__
    stats=Counter()
    check(431,stats)
    print(stats)

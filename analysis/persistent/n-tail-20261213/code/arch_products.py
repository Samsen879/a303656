#!/usr/bin/env python3
"""Here: python3 -I -B -S code/arch_products.py"""
from collections import Counter,defaultdict
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from quiet_torsion import subgroup

def verify(st):
    for p in fk.inert_primes(5,700):
        h,g=fk.periods(p)
        for f in divisors(g):
            if not 3<=f<=30 or any(q not in (3,5) for q in fk.factorize(f)):continue
            z=subgroup(p,f)
            for c,d in fk.CLASSES:
                b=5**d
                E=[pow(z,i,p) for i in range(f)]
                # Normalize by b, preserving the same target under all rotations.
                W={3**c*pow(9,j,p)*pow(b,-1,p)%p for j in range(h)}
                B=defaultdict(set)
                for y in E:
                    for x in W:
                        if (x+y)%p:B[(x+y)%p].add(y)
                t=max(B,key=lambda a:len(B[a]))
                S=B[t]
                if len(S)<2:continue
                V={(t-y)%p for y in S}
                A={1}
                for k in (1,2,3,4):
                    A={x*y%p for x in A for y in V}
                    assert len(A)<=h
                    if len(A)<h:st['proper']+=1
                    ts=set()
                    for u in E:
                        w=pow(u,-1,p)
                        r=t*w%p
                        ts.add(r)
                        U={y*w%p for y in S}
                        assert 0 not in {(r-y)%p for y in U}
                        assert {x*w%p for x in V}=={(r-y)%p for y in U}
                        assert len({x*pow(w,k,p)%p for x in A})==len(A)
                        st['rotations']+=1
                    assert len(ts)==f
                    st['power sets']+=1
                st['targets']+=1
def constants(st):
    # K=ceiling(ln H), f>=K^1024.
    for j in (0,1,2,16,64):
        K=2**(32+j)
        assert 2*3000000<K and 12*4<K
        assert 4*K+2<K**2
        assert 20*10<1024
        assert 48*20<1024
        assert 32*5*2**230<2**(64*4)
        # 10 ln K <= .003 ln H at the chosen start, with ln H>K-1
        assert 10000*(32+j)<3*(K-1)
        assert 100*(K-1)>=99*K
        st['constants']+=1
if __name__=='__main__':
    assert __debug__
    st=Counter()
    verify(st)
    constants(st)
    print(st)

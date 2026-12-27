#!/usr/bin/env python3
"""Here: python3 -I -B -S code/low_orbit.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from index_mod import run
from rms_window import log

def windows():
    b=10**8-5
    assert log(200)+log(b)<F(b,3)
    # e^.00000001*n dominates (100n)^10, using n >= exp(b).
    assert 10*(b+log(100))<F('.00000001')*2**100
    assert F('.249')*F('.0000002')<F('.000001')-F('.00000001')
    for v in (F('.9999'),F('1.000001')):
        w=(1+v+F('.000001'))/3
        assert w+F('.000001')<F('.6667')
        assert F('.499998')+v-F('.249')*F('.6667002')-F('.000001')>v+F('.33398')
        assert 2*w+F('.000004')+F('.0004') < v+F('.33398')
        assert w+F('.500004')+F('.0004') < v+F('.33398')
    assert F('.9999')+3*F('.0000001')+F('.00000003') < F('.99991')

def reductions():
    st=Counter()
    for p in fk.inert_primes(5,230):
        h,g=fk.periods(p)
        H,f=max(h,g),min(h,g)
        m=(p-1)//H
        B,Y=(9,25) if h==H else (25,9)
        for c0 in fk.CLASSES:
            first,second=3**c0[0],5**c0[1]
            if h!=H:first,second=second,first
            for z in [1,2,first+second,p-1]:
                if z%p==0: continue
                pts=fk.fibre(p,c0,z%p)
                if h!=H:pts=[(v,u) for u,v in pts]
                for d in divisors((p-1)//2):
                    a,c=gcd(H,d),gcd(f,d)
                    size=H//a
                    assert p==m*a*size+1
                    A={pow(B,a*i,p) for i in range(size)}
                    W={pow(Y,c*j,p) for j in range(f//c)}
                    assert len(A)==size and len(W)==f//c
                    cnt=Counter((i%a,j%c) for i,j in pts)
                    for i in range(a):
                        for j in range(c):
                            t=pow(second*pow(Y,j,p),-1,p)
                            u=z*t%p
                            L=first*pow(B,i,p)*t%p
                            U={w for w in W if pow((u-w)*pow(L,-1,p),size,p)==1}
                            assert len(U)==cnt[i,j]
                            assert F(len(U),size*len(W))==F(a,H)*F(cnt[i,j],len(W))
                            st["cells"]+=1
                            st["nontrivial and live"]+=a*c>1 and bool(U)
                            st["powered and live"]+=c>1 and bool(U)
    print(st)
    T=Counter()
    for m in (2,6):
        P=[p for p in fk.inert_primes(17,107) if (p-1)%m==0]
        for c in (2,3,5):
            for Y in (9,25):
                for J in combinations(range(5),3):
                    run(P,m,Y**c,J,T)
    print(T)
if __name__=='__main__':
    assert __debug__
    windows();reductions()

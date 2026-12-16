#!/usr/bin/env python3
"""Here: python3 -I -B -S code/parity_caps.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,Cell,divisors,strip,fac,fee

def residual():
    empty=Counter()
    st=Counter()
    for p in fk.inert_primes(5,310):
        x=Cell(*fk.periods(p));M=(p-1)//2
        r=strip(M,max(fac(M)))
        for cls in fk.CLASSES:
            signs=pow(3,cls[0]*x.h,p),pow(5,cls[1]*x.g,p)
            assert all(w in (1,p-1) for w in signs)
            hit=signs[0]!=signs[1]
            assert len(fk.fibre(p,cls,0))==(gcd(x.h,x.g) if hit else 0)
            if not hit:empty[cls]+=1
            for z in (0,1,2,3,(3**cls[0]+5**cls[1])%p):
                pts=fk.fibre(p,cls,z)
                if not pts:continue
                W=F(M*len(pts),x.h*x.g);R=0
                for d in divisors(r):
                    a,b=gcd(d,x.h),gcd(d,x.g)
                    P=Counter((i%a,j%b) for i,j in pts)
                    R=max(R,F(M*max(P.values())*a*b,d*x.h*x.g))
                assert W<=R<=F(M,x.H)
                if not z:assert W==R==F(M,x.D)
                st['nonempty']+=1;st['cap>mean']+=R>W
    print('empty zero fibres',empty,'projections',st)
    A=F('0.798137')+F('.044')/F('.219')+F('.000017')+F('.089')/256+F('.00019')+F(1,2**89)
    assert A<F('0.99961')
    assert F('.005181480011749123')+F('.038818519988250877')==F('.044')
    assert 200001**2<10**12
    assert 3*F(1,10**8)+F(1,2**22)+F(1,25*10**6)+F(1,10**8)<F(1,10**6)
    print('sum',A,float(A))
if __name__=='__main__':
    assert __debug__
    residual()

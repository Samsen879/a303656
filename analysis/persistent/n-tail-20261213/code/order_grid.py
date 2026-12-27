#!/usr/bin/env python3
"""Here: python3 -I -B -S code/order_grid.py"""
from math import gcd,lcm
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unit_determinant import basis,clean,elt,det,norm
from rms_window import log
from energy import fk

def bounds():
    assert 144*60000*34000+1944*60000**2*6<10**14
    assert F(11,26)*13==F(11,2)
    assert F(13,30)*15==F(13,2)
    assert 13*F(1,26)==F(1,2)
    j=10000;z=log(j)
    assert z>9
    assert F('1.65')*(z-log(10)+log(F('1.65'))-1)>z
    assert F('1.65')*log(2)<F('1.15')
    assert F('.16')*13-F('1.15')>F('.90')
    assert 60*log(10)+39*z<F('.9')*j/z
    assert 29*j**29>2**386
    assert 3*2**380<2**386
    assert F(11,30)*(j-1)>log(100*(j+5))
    assert 640000*5**6==10**10
def small(st):
    # For these tiny orders the large-height threshold is absent.
    for p in fk.inert_primes(5,10000):
        w,v=basis(p);h,g=fk.periods(p)
        D=lcm(h,g);u=gcd(h,g)
        G=gcd(clean(elt(w)),clean(elt(v)))
        assert G%p==0 and h*g==D*u
        assert gcd(clean(F(9)**D),clean(F(25)**D))%G==0
        t=1
        while (2*t)**2<=norm(w):t*=2
        U=t*2
        assert (U//2)**2<=norm(w)<U**2 and norm(v)*U**2<=16*D**2
        st['lattices']+=1;st['nontrivial beyond 8p']+=G>8*p
        if p<=127:
            for c in fk.CLASSES:
                a=fk.fibre_counts(p,c)
                assert a[0] in (0,u)
                st['lines']+=a[0]>0
                for z,r in enumerate(a):
                    assert r*max(h,g)<=D*u
                    if z and r:
                        assert r*p.bit_length()**2<=640000*(2*max(h,g).bit_length())**6*D
                        st['nonzero']+=1
if __name__=='__main__':
    assert __debug__
    bounds()
    s=Counter()
    small(s)
    print(s)

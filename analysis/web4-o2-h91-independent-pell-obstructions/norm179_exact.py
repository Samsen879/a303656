#!/usr/bin/env python3
"""Finite arithmetic for the all-rational odd-v_179(H(c)) obstruction."""
from math import isqrt
p=179
H=lambda c:250*c*c+20*c-1214
assert all(p%d for d in range(2,isqrt(p)+1))
assert isqrt(759)**2!=759  # disc(H)=1600*759, so H has no rational zero.
assert [r for r in range(p) if H(r)%p==0]==[10,83]
assert all(pow((5-r*r)%p,(p-1)//2,p)==p-1 for r in (10,83))
assert [(500*r+20)%p for r in (10,83)]==[8,171]  # simple roots
assert [r for r in range(p*p) if H(r)%(p*p)==0]==[5022,23174]
classes=[r for r in range(p*p) if H(r)%p==0 and H(r)%(p*p)]
assert len(classes)==356
assert classes==sorted([10+p*j for j in range(p) if j!=28]+[83+p*j for j in range(p) if j!=129])
assert 262%(p*p) in classes
assert H(262)==17165026==2*179*47947 and H(262)%(p*p)!=0
# Actual norm control from k=264 (c=k-2), not a Pell witness.
z=5108;a=10*z*z-262;b=371025
assert a==260916378 and a*a+b*b==100*z**4+36*z*z+5
assert b*b-(20*262+36)*z*z==5-262**2
q=1+250*z*z
assert isqrt(q)**2!=q
print('Roots mod179: 10,83; lifts mod32041: 5022,23174; first-layer excluded classes:356.')
print('c262 lies in the excluded family. Z5108 is an actual norm point, but not a Pell point.')
print('With the valuation proof: every rational c with odd v179(H(c)) has no rational simultaneous-Pell point.')

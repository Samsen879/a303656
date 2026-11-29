"""Exact ordinary-window lower bound: U >= ceil(35*Binner/13), 33<=H<=90.
All subset images below are actual integer sums, never cyclic collisions.
No local survivor is declared an actual norm. Actual norms necessarily lie
in one listed source mask; proving every subset suffices for every actual A.
"""
from fractions import Fraction
T=(1,2,3,4,5,7,13,14,17)
sq={n*n%64 for n in range(64)};N64={(a+b)%64 for a in sq for b in sq}
assert len(N64)==33
# J has <=58 integers: even-source half-span<=28; odd1mod4 span<=14.
EVEN={tuple(i for i in range(29) if (p+i)%64 in N64 and (p+i)%9 not in(3,6)) for p in range(576)}
ODD={tuple(4*i+1 for i in range(15) if (4*(p+i)+1)%9 not in(3,6)) for p in range(9)}
def audit(patterns,shifts,a,b):
    count=0;best=None;example=None
    for R in sorted(patterns):
        E=[sum(1<<(r+s) for s in shifts) for r in R]
        images=[0]*(1<<len(R))
        for mask in range(1,1<<len(R)):
            bit=mask&-mask;i=bit.bit_length()-1
            images[mask]=images[mask^bit]|E[i]
            A=mask.bit_count();U=images[mask].bit_count();count+=1
            assert b*U>=a*A,(R,mask,A,U)
            if best is None or U*best.denominator<best.numerator*A:
                best=Fraction(U,A);example=[r for j,r in enumerate(R) if mask>>j&1]
    assert best==Fraction(a,b)
    return len(patterns),count,str(best),example
print('EVEN',audit(EVEN,T,35,13))
print('ODD',audit(ODD,tuple(2*t for t in T),7,2))
# At the next half-span29 the relaxation cannot retain coefficient35/13.
A=(0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29)
U={r+s for r in A for s in T}
assert len(A)==16 and len(U)==43 and 13*len(U)<35*len(A)
# This final control is genuinely a finite norm set, not just a local mask.
from math import isqrt
assert all(any(isqrt(r-x*x)**2==r-x*x for x in range(isqrt(r)+1)) for r in A)
print('PASS H<=90: combine parity-disjoint images; actual boundary sources can only add targets.')
print('NEXT FINITE CONTROL half-span29,16 true norm sources ->43 targets; ordinary H91 still requires actual boundary analysis.')

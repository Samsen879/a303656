"""Use prime-factor enumeration and then test the original divisor sum."""
from itertools import product
from math import isqrt, prod
from sympy import factorint

def divisors(n):
    factors=tuple((int(p),int(k)) for p,k in factorint(n).items())
    return [prod(p**j for (p,_),j in zip(factors,exps))
            for exps in product(*(range(k+1) for _,k in factors))]

def g(s):
    return 4*s**4+198*s*s-1331

def decode(e,s):
    k,r=divmod(25*e*e-11,s)
    if r or k<22 or k%4!=2 or k%25 not in (3,22):
        return None
    c=(k*k-9)//5
    M=(c*c-5)//4
    return (k,c,M) if e*e<=M else None

B=25*11**5
assert isqrt(B)**2!=B and 11*(B+1)<7000**2 and 25*42000**2<8**12
assert g(137)%11==3 and (25*11**2-11)//22==137

candidates=[]
for s in range(1,201):
    if s%50 not in (13,37): continue
    for e in divisors(g(s)):
        row=decode(e,s)
        if row:
            k,c,M=row
            candidates.append((s,e,k,M%e))
assert candidates==[(37,25,422,5)]
print("small s preliminary and original factor remainder",candidates)

hits=[]
for h in range(1,101):
    for s in divisors(abs(11*(B-h*h))):
        if s%50 not in (13,37): continue
        e,r=divmod(g(s),h)
        if r: continue
        row=decode(e,s)
        if not row: continue
        k,c,M=row
        f,r=divmod(M,e)
        if r: continue
        z,r=divmod(e+f,2*k)
        if r or not z: continue
        y=f-e
        assert e<=f and e*f==M and e+f==2*k*z
        assert (10*z*z-c)**2+y*y==100*z**4+36*z*z+5
        hits.append((h,s,e,k,z,y))
assert len(hits)==1
h,s,e,k,z,y=hits[0]
assert (h,s,e,k)==(25,80513,6723323725049111855,14035957519844082764523409798511278)
assert z%10==6 and isqrt(250*z*z+1)**2!=250*z*z+1
print("small h exact off-orbit hit",hits[0])

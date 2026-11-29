"""Exact posterior of the ORIGINAL c=108254,d=202023 label pair.

Standard library only.  No factoring, no probabilistic primality, no scanning.
The optional native construction materializes two huge integer targets without
printing them; its identities and original height window are checked exactly.
"""
from math import gcd, isqrt
import hashlib
import json
import sys

c, d, h = 108254, 202023, 43
M = 9 * 2**h
a = (-2*pow(3,c,M)-4*pow(5,d,M)) % M
assert (M,a) == (79164837199872,34766974256602)
assert a % 16 == 10 and a % 3 != 0

for j,p in enumerate((7,11,83,227,19,8179)):
    assert p%4 == 3
    assert all(p%f for f in range(2,isqrt(p)+1))
    n = a+j*M
    assert n%p == 0 and n%(p*p) != 0

coordinates = ((-9018675,20698297),(-244545,24266459),
               (15201637,20904447))
for j,(u,v),g in zip((6,7,8),coordinates,(31,7,1)):
    assert u*u+v*v == a+j*M and gcd(u,v) == g
assert (a+6*M) % 31**2 == 0
assert (a+7*M) % 7**2 == 0
assert (2*pow(3,c,31)+4*pow(5,d,31)) % 31 == 24
assert (2*pow(3,c,49)+4*pow(5,d,49)) % 49 == 42
# An algebraic explanation for the unavailable first ordinary norm:
# c is even, while (3/31)=-1, (5/31)=1, (-2/31)=-1.
assert c%2 == 0 and pow(3,15,31)==30
assert pow(5,15,31)==1 and pow(-2,15,31)==30

# Every representation of a+6M has content divisible by31, so it is
# unavailable to this D.  The displayed a+7M representation has content7
# dividing D and hence meets the exact linear Diophantine condition.
y, G, z = (a+j*M for j in (6,7,8))
assert y < G < z
print(json.dumps({'h':h,'a':a,'M':M,'y':y,'G':G,'z':z,
                  'ranks':[6,7,8],'contents':[31,7,1]}))

# A later actual address itself is primitive; the original labels are fixed.
h47 = 47
M47 = 9*2**h47
a47 = (-2*pow(3,c,M47)-4*pow(5,d,M47)) % M47
u47,v47 = -17503927,20996739
assert a47 == 747250509055450 == u47*u47+v47*v47
assert gcd(u47,v47) == 1
print('PASS h47: y=G=z=a, rank=0')

if '--native' in sys.argv:
    def bezout(x,y):
        old_r,r,old_s,s,old_t,t=x,y,1,0,0,1
        while r:
            q=old_r//r
            old_r,r=r,old_r-q*r
            old_s,s=s,old_s-q*s
            old_t,t=t,old_t-q*t
        assert old_r==1 and old_s*x+old_t*y==1
        return old_s,old_t
    def digest(n):
        return hashlib.sha256(n.to_bytes((n.bit_length()+7)//8,'big')).hexdigest()
    L = 3**c + 5**d
    U = 3**(c+1) + 5**(d+1)
    D = U-L
    X = 5**(2*d+2)
    S,Q=9*2**(h-1),27*2**(2*h-2)
    u,v=coordinates[1]
    g=gcd(u,v)
    r,s=u//g,v//g
    B=r*r+s*s
    alpha,beta=bezout(r,s)
    H=(D+G)//2
    assert H%(g*S)==0
    T=H//(g*S)
    R=B*(X-L)-(H//g)**2
    assert R>0
    b=r*beta-s*alpha
    t=(isqrt(R)//S+1-b*T+B-1)//B
    x,y0=S*(alpha*T-s*t),S*(beta*T+r*t)
    N=L+x*x+y0*y0
    assert u*x+v*y0==H
    assert N==U+(x-u)**2+(y0-v)**2
    assert X<N<2*X and (N-L)%Q==0
    q=isqrt(X-L)//S+1
    q+=(-q)%7
    Nbad=L+(S*q)**2
    assert X<Nbad<2*X and (Nbad-L)%Q==0
    assert (Nbad-U)%7==0 and (Nbad-U)%49!=0
    assert all(3**(4*cc)<=X<=3**(8*cc) and
               5**(2*dd)<=X<=5**(3*dd)
               for cc,dd in ((c,d),(c+1,d+1)))
    print(json.dumps({'positive_target_bits':N.bit_length(),
                      'positive_target_sha256_big_endian':digest(N),
                      'negative_target_bits':Nbad.bit_length(),
                      'negative_target_sha256_big_endian':digest(Nbad),
                      'D_mod_49':D%49,
                      'negative_upper_residual_mod_49':(Nbad-U)%49}))
    print('PASS: same original labels, same original ordinary height, h43 native positive/negative targets')

"""Exact short arithmetic for INERT_SIGNED_PROJECTION.md; stdlib only."""
from fractions import Fraction as Q
from math import isqrt,prod

def log_bounds(x,n=32):
    u=(x-1)/(x+1)
    v=2*sum((u**(2*j+1)/Q(2*j+1) for j in range(n)),Q(0))
    return v,v+2*u**(2*n+1)/(Q(2*n+1)*(1-u*u))
a,b=log_bounds(Q(2));c,d=log_bounds(Q(5,4))
assert 6*(3*a+c)>13 and 6*(3*b+d)<Q(691,50)
assert Q(1884,691)>Q(87,32)>Q(163,60)+Q(7,4320)
eps=Q(3,125)*(Q(1,13)+Q(3,2*13**2)+Q(1,37)+Q(3,2*37**2))
assert eps<Q(3,1000)
assert Q(423,50)*Q(1497,1000)>Q(63,5)

p5=prod((1-Q(1,p*p) for p in (3,7,11,19,23)),start=Q(1))
assert p5==Q(88473600,102932291)
cI=Q(891,500)*Q(11,14)*prod((1-Q(1,p*p) for p in (5,13,17)),start=Q(1))
e0=Q(1,420*32)+Q(1,280*32**2)
assert cI/(1-e0)<Q(4,3)
assert Q(25,9)**2*p5*p5*Q(4,3)<Q(761,100)
assert 1+Q(4,4)+Q(4,8)==Q(5,2)
assert sum((Q(1,3**j) for j in range(4)),Q(0))==Q(40,27)
assert sum((Q(j+j*j,3**j) for j in range(4)),Q(0))/Q(40,27)==Q(6,5)
assert 2*Q(6,5)*Q(100,81)==Q(80,27)

D=10**6;G=10**12
prime=bytearray(b'\x01')*(D+1);prime[:2]=b'\x00\x00'
for p in range(2,isqrt(D)+1):
    if prime[p]:prime[p*p:D+1:p]=b'\x00'*((D-p*p)//p+1)
good=bytearray(b'\x01')*(D+1);good[0]=0
for p in range(5,D+1,4):
    if prime[p]:good[p:D+1:p]=b'\x00'*(D//p)
for p in range(7,isqrt(D)+1,4):
    if prime[p]:good[p*p:D+1:p*p]=b'\x00'*(D//(p*p))
for m in (16,81):good[m:D+1:m]=b'\x00'*(D//m)
ticks=0;count=0
for n,valid in enumerate(good):
    if valid:
        w=1 if n%2 else (4 if n%4==0 else 0)
        if w:ticks+=G*w//n;count+=1
assert ticks==8462460465035 and count==177500
assert Q(ticks,G)>Q(423,50)
print('PASS: W_D >',str(Q(ticks,G)),'; D=',D,'; positive terms=',count)
print('PASS: C_inert^2 < (4/3) log Z, W^2 < (761/100) log Z; log Z>=32.')
print('PASS: expanded W_low >63/5 for log Z>=103/2; no larger sieve needed.')

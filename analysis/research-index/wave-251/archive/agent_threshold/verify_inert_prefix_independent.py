"""Independent literal certificate for inert-prefix Phi constants.
The mask deletes split-prime multiples and forbidden prime powers rather
than enumerating divisors recursively. Every surviving n<=10^6 divides
q_I=216*product_{7<=p<=Z,p=3 mod4}p when Z>=10^6.
"""
from fractions import Fraction as F
from math import isqrt

D=10**6
isprime=bytearray(b'\1')*(D+1)
isprime[0:2]=b'\0\0'
for p in range(2,isqrt(D)+1):
    if isprime[p]:
        isprime[p*p::p]=b'\0'*((D-p*p)//p+1)
valid=bytearray(b'\1')*(D+1);valid[0]=0
for p in range(5,D+1,2):
    if not isprime[p]: continue
    if p%4==1:
        valid[p::p]=b'\0'*(D//p)
    elif p*p<=D:
        valid[p*p::p*p]=b'\0'*(D//(p*p))
valid[16::16]=b'\0'*(D//16)
valid[81::81]=b'\0'*(D//81)
grid=10**15; ticks=count=0
for n in range(1,D+1):
    if not valid[n]: continue
    w=1 if n%2 else (4 if n%4==0 else 0)
    ticks+=(grid*w)//n
    if w: count+=1
assert F(ticks,grid)>F(423,50)
print('literal floor-sum lower ticks',ticks,'/',grid,'nonzero terms',count)

# Inert Euler constant from split primes 5,13,17 and BMOR's finite error.
cI=F(891,500)*F(22,7)/4*F(24,25)*F(168,169)*F(288,289)
x=F(1,420*32)+F(1,280*32**2)
assert cI/(1-x)<F(4,3)
# q_I's 2-,3-primary factors and the retained squarefree inert factors.
assert (1+F(4,4)+F(4,8))*(1+F(1,3)+F(1,9)+F(1,27))==F(100,27)
P5=F(88473600,102932291)
Wcoef=F(200,81)*F(9,8)*P5
assert Wcoef**2*F(4,3)<F(761,100)
# Cor 1.7 reciprocal prime interval: log D in (13,13.82), log U>37.68.
def log_bounds(x,n=20):
    y=(x-1)/(x+1)
    v=2*sum((y**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    return v,v+2*y**(2*n+1)/(F(2*n+1)*(1-y*y))
l2,u2=log_bounds(F(2)); l54,u54=log_bounds(F(5,4))
assert 6*(3*l2+l54)>13 and 6*(3*u2+u54)<F(691,50)
assert F(103,2)-F(691,50)==F(942,25)
# e<2.72<1884/691; exp(1)<2.72 from its Taylor series and geometric tail.
epartial=sum((F(1,__import__('math').factorial(j)) for j in range(10)),F(0))
etail=F(1,__import__('math').factorial(10))*F(11,10)
assert epartial+etail<F(68,25)<F(1884,691)
err=F(3,125)*(F(1,13)+F(3,2*13**2)+F(25,942)+F(3,2)*F(25,942)**2)
assert err<F(3,1000)
assert F(423,50)*(1+F(497,1000))>F(63,5)
# Truncated v3 expectation E(e+e^2)=6/5; v5=0 on q_I.
assert (F(2,3)+F(6,9)+F(12,27))/(1+F(1,3)+F(1,9)+F(1,27))==F(6,5)
assert 2*F(100,81)*F(6,5)==F(80,27)
print('PASS: W_D>8.46, W_I^2<7.61 log Z, low-conductor mass>12.6 for log Z>=51.5.')

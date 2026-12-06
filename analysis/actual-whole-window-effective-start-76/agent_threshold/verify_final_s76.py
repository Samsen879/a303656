"""Final independent exact scalar gate; Python standard library only.

Run with: python -I -B verify_final_s76.py
Analytic inputs and precise real-integer quantifiers: ../FINAL_WINDOW_THEOREM.md.
No enormous X or modulus is constructed. All roots/logs round outward.
"""
from fractions import Fraction as Q
from math import isqrt

scale=10**18
base=224201585006408
base_exact=Q(155939737338825054521745,695533608*scale)
assert base_exact<Q(base,scale)
c,d,e=(Q(n,10**24) for n in
    (271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-e);alpha=A-1;beta=(c-d)*A
k0=Q(8,225);K10=Q(2869,600);w=Q(149,1000)
s=76;Z=21*2**70;C=Q(693147,10**6)*2**s

def ceil(x): return -(-x.numerator//x.denominator)
def sqrt_up(x,grid):
    return Q(isqrt(x.numerator*grid*grid//x.denominator)+1,grid)
def log_bounds(x):
    u=(x-1)/(x+1)
    low=2*sum((u**(2*j+1)/Q(2*j+1) for j in range(16)),Q(0))
    return low,low+2*u**33/(33*(1-u*u))
l2,u2=log_bounds(Q(2));l21,u21=log_bounds(Q(21,16))
l21+=4*l2;u21+=4*u2
assert Q(693147,10**6)<l2<u2<Q(693148,10**6)
assert Q(3044522,10**6)<l21<u21<Q(3044523,10**6)
lo=Q(3044522+70*693147,10**6)
hi=Q(3044523+70*693148,10**6)
assert lo>Q(103,2) and Z>=3**31 and C>=2*Z and C>=140
assert Q(104,69)*Z+230<2**(s-1)
assert 2**(s-5)>10*2**33+320
assert 1000*(1+Q(1,2**230))<1024

r34=isqrt(isqrt(Z**3));r78=isqrt(isqrt(isqrt(Z**7)))
B=Q(12,r34)+Q(168,r78)+(6019+10*hi+Q(37)/lo)/Z
Rtail=Q(101,100)*(24*B+Q(3936,25*Z))*Q(2500,24649)
Rbridge=(20000*(1+Q(25,18)*s)+512)/C
S=Q(891,500)*(hi+Q(1,2)/lo)
Phi=Q(50,9)/C*(Q(3,2)*(S-lo)+Q(8,5)) \
    +Q(325,108)*Z/C**2+Q(775,72)*S/C**2
W=sqrt_up(Q(761,100)*hi,10**12)
PhiI=Q(50,9)/C*(W-Q(63,5))+Q(325,108)*Z/C**2+Q(80,27)*W/C**2
assert 0<PhiI<Phi<Q(1,16)
cstar=sqrt_up(Q(301,500)*hi,10**6)
t=k0*w/cstar
assert cstar==Q(5571541,10**6) and t==Q(47680,50143869)
h10=Q(4*10**10,12**12)
delta=K10*h10*(w-beta)**12/(A**11*w*w)
Dtest=cstar*cstar/(k0*k0*A**3)*(alpha*Q(7,20)+beta*Q(31,100))+delta/t**2
eps=Q(1,2**220);f=1+Q(1,scale)
payments=dict(head=delta,tail=f*Rtail/t**2,finite_rectangle=f*Rbridge/t**2,
    full_prefix_square=f*Phi/t**2,signed_mixed=2*f*sqrt_up(PhiI*Dtest,2**300),
    endpoints=3*f*eps/t**2+6*f*eps/t)
total=sum(payments.values(),Q(0))
payment_ticks=ceil(scale*total)
cap=base+payment_ticks+2
assert payment_ticks==773686264
assert cap==224202358692674<224202369437801
print('s=76; Z=21*2^70; w=149/1000; t=47680/50143869')
print('component ceilings at probability scale 10^-18:',
      {k:ceil(scale*v) for k,v in payments.items()})
print('payment_ticks =',payment_ticks)
print('cap = 224.202358692674 ppm')
print('PASS: every real X>=2^(2^76); genuine full integer window.')

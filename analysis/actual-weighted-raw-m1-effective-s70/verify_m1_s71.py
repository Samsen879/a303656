"""M1 weighted actual-window arithmetic certificate; standard library only.

The infinite AP, marked-tail, and low-history moment proofs accompany this
script. This verifies their numerical assembly, not those proofs by testing.
Run: python -I -B verify_m1_s71.py
"""
from fractions import Fraction as Q
from math import isqrt

def up(x): return -(-x.numerator//x.denominator)
def sq(x, grid=2**256):
    return Q(isqrt(x.numerator*grid*grid//x.denominator)+1,grid)
def logbox(x):
    k=0
    while x>2: x/=2; k+=1
    while x<1: x*=2; k-=1
    def core(v):
        z=(v-1)/(v+1)
        t=2*sum((z**(2*j+1)/Q(2*j+1) for j in range(40)),Q(0))
        return t,t+2*z**81/(81*(1-z*z))
    a,b=core(x); c,d=core(Q(2))
    return (a+k*c,b+k*d) if k>=0 else (a+k*d,b+k*c)

# Independent small Euler certificate: every inert prime at most 35801.
Y0=35801
pr=bytearray([1])*(Y0+1);pr[:2]=bytes(2)
for p in range(2,isqrt(Y0)+1):
    if pr[p]:
        for j in range(p*p,Y0+1,p):pr[j]=0
P=[p for p in range(3,Y0+1,4) if pr[p]]
Klow=Q(2); lowEuler=Q(2)
for p in P: Klow*=Q(p+1,p);lowEuler*=Q(p,p-1)
assert len(P)==1914 and Klow*Klow<41
assert Q(37,5)<lowEuler<Q(15,2)

Z=21*2**65; C=Q(693147,10**6)*2**71; v=Q(4,5)*C
L0,L1=logbox(Q(Z)); u0,u1=logbox(v)
assert logbox(Q(2))[0]>Q(693147,10**6)
assert 48<L0<L1<52 and Z>2**69 and v>Z/2 and v>2*L1+140 and v*v>9*Z
assert Q(104,69)*Z+230<2**70
assert 2**61>4*60001+400
assert Q(3,4)+Q(13,44)*Q(4,5)+Q(2,256)+Q(2,2048)<Q(1023,1024)
assert 1-Q(1,256)+Q(1,2048)<Q(1023,1024)
assert 10**25*2048**2+288*2048<10**33
assert 144**5<10**11
assert Q(104,100)*Y0<Q(69,100)*60000
assert 1000*(1+Q(1,2**230))<1024

# Short inert divisor mass; all logarithms here have certified series tails.
d0,d1=logbox(Q(10**6)); zeta=L0-d1
err=lambda x:Q(3,125)*(1/x+Q(3,2)/x**2)
prime_lo=logbox(zeta/d1)[0]/2-err(d0)-err(zeta)
assert Q(423,50)*(1+prime_lo)>Q(61,5)

ip2=Q(2500,24649)
G=Q(891,500)*(2*u1+1/(4*u0))
Sm=Q(89,50)*(L0-1/(2*L0))*(1-Q(3,isqrt(Z)))
MH=5*G/37-2*Sm/15
EH=50*MH/(9*v)+125*G/(444*v*v)
RH=26*(1+2*u1)/v
EL=Q(50,9)/v*(8*ip2*G*Q(1917,Z))+Q(1915*2950,81)*ip2*G/v**2
RL=Q(208*1915,3)*(1+2*u1)/(Z*v)
BH=Q(609,148*isqrt(isqrt(Z**3)))+Q(168,isqrt(isqrt(isqrt(Z**7))))+(7400+10*L1+19/L0)/Z
high=BH+EH+2*sq(BH*EH)+RH
low=Q(6000,Z)+EL+2*sq(Q(6000,Z)*EL)+RL
assert MH>0

S=Q(891,500)*(L1+1/(2*L0)); WI=sq(Q(761,100)*L1,10**12)
Phi=Q(50,9)/v*(Q(3,2)*(S-L0)+Q(8,5))+Q(325,108)*Z/v**2+Q(775,72)*S/v**2
PhiI=Q(50,9)/v*(WI-Q(61,5))+Q(325,108)*Z/v**2+Q(80,27)*WI/v**2
assert 0<PhiI<Phi<Q(1,16)

c0,d0,e0=(Q(n,10**24) for n in (271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-e0); beta=(c0-d0)*A; alpha=A-1
k0=Q(8,225);w=Q(13,100); cs=sq(Q(301,500)*L1,10**6);t=k0*w/cs
delta=Q(1123,200)*Q(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
assert Q(471,200)*Q(403,5000)<Q(19,100)
assert Q(19,100)*41**2<Q(137,20)**3
V=Q(137,20)*cs*cs/(k0*k0*A*A)
D=cs*cs/(k0*k0*A**3)*(Q(7,20)*alpha+Q(31,100)*beta)+delta/t**2
f=1+Q(1,10**18);ep=Q(1,2**220)
payments=[delta,f*V*high,2*f*low/t**2,f*512*C/(v*v*t*t),f*Phi/t**2,2*f*sq(D*PhiI),3*f*ep/t**2+6*f*ep/t]
ticks=up(10**18*sum(payments,Q(0)))
base=224201585006408
assert Q(155939737338825054521745,695533608*10**18)<Q(base,10**18)
cap=base+ticks+2
assert ticks==669716908 and cap==224202254723318
assert cap<224202358692674
print('component ceilings:',[up(10**18*x) for x in payments])
print('total payment ticks:',ticks,'; strict cap / 10^18:',cap)
print('cstar =',cs,'; t =',t)
print('PASS: every real X >= 2^(2^71), actual integer denominator.')

"""M1 weighted actual-window arithmetic certificate; standard library only.

The infinite AP, marked-tail, and low-history moment proofs accompany this
script. This verifies their numerical assembly, not those proofs by testing.
Run: python -I -B verify_m1_s70.py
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

Z=19*2**64; C=Q(693147,10**6)*2**70; v=Q(99,100)*C
H3=96000**2;H5=88000**2
AA=(Q(167,500),Q(49,100));CC=(Q(28,9),Q(16,7));HH=(H3,H5)
L0,L1=logbox(Q(Z)); u0,u1=logbox(v)
assert logbox(Q(2))[0]>Q(693147,10**6)
assert 40<L0<L1<52 and Z>2**67 and v>Z/2 and v>2*L1+140 and v*v>9*Z
cost=sum((a*h*h for a,h in zip(AA,HH)),Q())
assert Q(1,420)/L0+Q(1,Z)<Q(1,10000)
assert Q(51,50)*(Q(1,2**33)+Q(76,2**44))<Q(9,10000)
assert Q(1001,1000)*Z+cost+230*logbox(Q(2))[1]<C/2
assert 2**57>4*60001+400
assert Q(3,4)+Q(1003,4004)*Q(99,100)+Q(2,4096)+Q(2,16384)<Q(8191,8192)
assert 1-Q(1,4096)+Q(1,16384)<Q(8191,8192)
assert 10**27*16384**2+288*16384<10**37
assert 4*501**2==1002**2 and 2*1002<2048
assert Q(104,100)*Y0<Q(69,100)*60000
assert 1000*(1+Q(1,2**230))<1024

# The 21 binned masses are certified independently by a complete 1e6 sieve.
bins=(1000000000000,0,1333333333333,642857142857,535353535353,522547798511,398650241512,443012403679,388704915205,306359144720,338823572597,308985705512,280782127378,280135575227,266013955166,256634341613,250320454481,241607710162,233784547227,228041621920,206512338582)
assert sum(bins)==8462460465035
d0,d1=logbox(Q(10**6));mass=Q()
err=lambda x:Q(3,125)*(1/x+Q(3,2)/x**2)
for j,m in enumerate(bins):
    zeta=L0-logbox(Q(min(2**j,10**6)))[1]
    weight=1+logbox(zeta/d1)[0]/2-err(d0)-err(zeta)
    assert weight>0
    mass+=Q(m,10**12)*weight
assert mass>Q(657,50)
assert Q(609,1000)+Q(6,2**13)<Q(61,100)

ip2=Q(2500,24649)
G=Q(891,500)*(2*u1+1/(4*u0))
Sm=Q(89,50)*(L0-1/(2*L0))*(1-Q(3,isqrt(Z)))
MH=5*G/37-2*Sm/15
EH=50*MH/(9*v)+125*G/(444*v*v)
RH=26*(1+2*u1)/v
TL=(360000*L1+4500000)*ip2/(Z*Z)
EL=Q(50,9)/v*(8*ip2*G*Q(1917,Z))+Q(1915*2950,81)*ip2*G/v**2
RL=Q(208*1915,3)*(1+2*u1)/(Z*v)
def atanbox(x):
    z=sum(((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(32)),Q())
    return z,z+x**65/65
p0,p1=atanbox(Q(1,5));p2,p3=atanbox(Q(1,239))
pi0,pi1=16*p0-4*p3,16*p1-4*p2
assert Q(314159,100000)<pi0<pi1<Q(3141593,10**6)
a=Q(297,250);b=Q(86,125);al=Q(3,2)
BH=Q(3,Z)+Q(168,isqrt(isqrt(isqrt(Z**7))))+(6016+10*L1)/Z
BH+=(Q(12,isqrt(isqrt(Z**3)))+(3+37/L0)/Z)/Z
for Aj,cj,H in zip(AA,CC,HH):
    D=Aj/(Q(9999,10000)*Z);z=D*H*H
    assert 0<z<Q(1,10) and H>=10**6 and isqrt(H)**2==H
    assert Q(H*isqrt(H))/cj>35801
    dl,du=logbox(1/D);cl,cu=logbox(cj);hl,hu=logbox(Q(H))
    bracket=3*a*du/4+b-a*cl-3*a*pi0/4
    full=cj*pi1*sq(Q(2))*sq(sq(D**3))*bracket
    A0=al*al*a*hl+al*(b-a*cu-a)
    A1=al*al*a*hu+al*(b-a*cl-a);B0=al*al*a
    assert A0>4*B0 and bracket>0
    lower=Q()
    for m in range(1,17):
        rr=2*m-al
        part=z**m/m*((A0 if m%2 else A1)/rr-B0/(rr*rr))
        lower+=part if m%2 else -part
    lower*=Q(cj,H*isqrt(H))
    assert full>lower
    BH+=Q(15,37)*Q(Z,Z-1)*Q(10001,10000)/L0*(full-lower)
high=BH+EH+2*sq(BH*EH)+RH
low=TL+EL+2*sq(TL*EL)+RL
assert MH>0

infl=cost/((Z-1)*L0)
assert 0<infl<Q(1,100)
S=Q(891,500)*(L1+1/(2*L0))/(1-infl)
WI=sq(Q(761,100)*L1,10**12)/(1-infl)
Phi=Q(50,9)/v*(Q(3,2)*(S-L0)+Q(8,5))+Q(325,108)*Z/v**2+Q(775,72)*S/v**2
PhiI=Q(50,9)/v*(WI-Q(657,50))+Q(793,648)*Z/v**2+Q(80,27)*WI/v**2
assert 0<PhiI<Phi<Q(1,16)

c0,d0,e0=(Q(n,10**24) for n in (271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-e0); beta=(c0-d0)*A; alpha=A-1
k0=Q(8,225);w=Q(53,500); cs=sq(Q(301,500)*L1/(1-2*infl),10**6);t=k0*w/cs
delta=Q(1123,200)*Q(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
assert Q(471,200)*Q(403,5000)<Q(19,100)
assert Q(19,100)*41**2<Q(137,20)**3
V=Q(137,20)*cs*cs/(k0*k0*A*A)
D=cs*cs/(k0*k0*A**3)*(Q(7,20)*alpha+Q(31,100)*beta)+delta/t**2
f=1+Q(1,10**18);ep=Q(1,2**220)
payments=[delta,f*V*high,2*f*low/t**2,f*512*C/(v*v*t*t),f*Phi/t**2,2*f*sq(D*PhiI),10*f*ep/t**2+10*f*ep/t]
ticks=up(10**18*sum(payments,Q(0)))
base=224201585006408
assert Q(155939737338825054521745,695533608*10**18)<Q(base,10**18)
cap=base+ticks+2
assert ticks==765185499 and cap<=224202350191918<224202358692674
print('component ceilings:',[up(10**18*x) for x in payments])
print('total payment ticks:',ticks,'; strict cap / 10^18:',cap)
print('cstar =',cs,'; t =',t)
print('Frozen conservative strict cap / 10^18:',224202350191918)
print('PASS: every real X >= 2^(2^70), actual integer denominator.')

"""O1 whole-window rational gate with the proved factor-3/2 convolution theorem.
Companion infinite proofs, preperiod interface, and finite credit/moment certificates are required.
"""
from fractions import Fraction as Q
from math import isqrt

def up(x):return -(-x.numerator//x.denominator)
def rootbox(x,n,grid=2**256):
    x=Q(x);v=x.numerator*grid**n//x.denominator
    for _ in range(n.bit_length()-1):v=isqrt(v)
    return Q(v,grid),Q(v+1,grid)
def sq(x,grid=2**256):return rootbox(x,2,grid)[1]
def logbox(x):
    x=Q(x);k=0
    while x>2:x/=2;k+=1
    while x<1:x*=2;k-=1
    def core(v):
        z=(v-1)/(v+1)
        a=2*sum((z**(2*j+1)/Q(2*j+1) for j in range(48)),Q())
        return a,a+2*z**97/(97*(1-z*z))
    a,b=core(x);c,d=core(Q(2))
    return (a+k*c,b+k*d) if k>=0 else (a+k*d,b+k*c)
def atanbox(x):
    a=sum(((-1)**j*x**(2*j+1)/Q(2*j+1) for j in range(40)),Q())
    return a,a+x**81/81
p0,p1=atanbox(Q(1,5));p2,p3=atanbox(Q(1,239));pi0,pi1=16*p0-4*p3,16*p1-4*p2
assert Q(314159,100000)<pi0<pi1<Q(3141593,10**6)

Z=9*2**64;H3=87000**2;H5=79100**2;C=Q(693147,10**6)*2**69;c=Q(99,100)*C
A3,A5=Q(167,500),Q(49,100);B3,B5=Q(3339,10000),Q(4891,10000)
L0,L1=logbox(Z);u0,u1=logbox(c);l20,l21=logbox(2)
assert 46<L0<L1<47 and l20>Q(693147,10**6)
assert c>3*10**6 and c>Z/2 and c>2*L1+140 and c*c>9*Z
assert logbox(3)[1]<Q(1098613,10**6)
assert logbox(5)[1]<Q(1609438,10**6) and logbox(4)[1]<Q(7,5)
for j,den in ((3,Q(1098614,10**6)),(5,Q(1609439,10**6))):
    assert c*(den-logbox(j)[1])>den*logbox(4)[1]
assert Q(1,420)/L0+Q(1,Z)<Q(1,10000)
assert Q(51,50)*(Q(1,2**33)+Q(76,2**44))<Q(9,10000)
cost=A3*H3**2+A5*H5**2
assert Q(1001,1000)*Z+cost+230*l21<C/2
assert 2**56>4*60001+400
assert Q(3,4)+Q(1003,4004)*Q(99,100)+Q(2,4096)+Q(2,16384)<Q(8191,8192)
assert 1-Q(1,4096)+Q(1,16384)<Q(8191,8192)
assert 10**27*16384**2+288*16384<10**37
assert Q(104,100)*35801<Q(69,100)*60000
assert 1000*(1+Q(1,2**230))<1024

# Joint centered energy, quotientLCM, full nonlinear cofactor.
a,b,al=Q(297,250),Q(86,125),Q(3,2)
h2=min(A3*H3**2,A5*H5**2);K=min(B3*H3**2,B5*H5**2);E=Q(9999,10000)*Z;D=1/(E-K)
rlo,rhi=rootbox((A3*A5)**3,8);clo,chi=Q(16,3)*rlo,Q(16,3)*rhi
l30,l31=logbox(A3);l50,l51=logbox(A5);c00,c01=logbox(Q(16,3))
logclo=c00+Q(3,8)*(l30+l50);logchi=c01+Q(3,8)*(l31+l51)
h0,h1=logbox(h2);hpowlo,hpowhi=rootbox(h2**3,4)
d0,d1=logbox(1/D)
bracket=Q(3,4)*a*d1+b-a*logclo-Q(3,4)*a*pi0
full=chi*pi1*sq(2)*rootbox(D**3,4)[1]*bracket
Alo=al*al*a*h0/2+al*(b-a*logchi-a);Ahi=al*al*a*h1/2+al*(b-a*logclo-a);BB=al*al*a
z=D*h2
assert 0<K<h2<E/4 and 0<z<Q(1,3) and Alo>4*BB and bracket>0
lower=Q()
for m in range(1,25):
    rr=2*m-al
    term=z**m/m*((Alo if m%2 else Ahi)/rr-BB/rr**2)
    lower+=term if m%2 else -term
assert lower>0
lower*=clo/hpowhi
negloghi=logbox(1-K/E)[1]
ghlo=clo/hpowhi*(Q(3,4)*a*h0+b-a*logchi)
assert negloghi<0 and ghlo>0
joint_upper=full-lower+negloghi*ghlo
assert joint_upper>0
BH=Q(3,Z)+Q(15,37)*Q(Z,Z-1)*Q(10001,10000)/L0*joint_upper
BH+=Q(53,10)*Q(15,37)*(a*logbox(H3)[1]+b)/(H3*rootbox(Z,2)[0]*L0)

# The old complete finite bridge, full rawprefix, diagonal, and lowmarked terms.
ip2=Q(2500,24649);G=Q(891,500)*(2*u1+1/(4*u0))
Sm=Q(89,50)*(L0-1/(2*L0))*(1-Q(3,isqrt(Z)));MH=5*G/37-2*Sm/15
EH=50*MH/(9*c)+125*G/(444*c*c);RH=26*(1+2*u1)/c
TL=(360000*L1+4500000)*ip2/(Z*Z)
EL=Q(50,9)/c*(8*ip2*G*Q(1917,Z))+Q(1915*2950,81)*ip2*G/c**2
RL=Q(208*1915,3)*(1+2*u1)/(Z*c)
high=BH+EH+2*sq(BH*EH)+RH;low=TL+EL+2*sq(TL*EL)+RL
infl=cost/((Z-1)*L0);assert 0<infl<Q(1,100) and MH>0
S=Q(891,500)*(L1+1/(2*L0))/(1-infl);WI=sq(Q(761,100)*L1)/(1-infl)
Phi=Q(50,9)/c*(Q(3,2)*(S-L0)+Q(8,5))+Q(325,108)*Z/c**2+Q(775,72)*S/c**2

# Independentlycertified positive common-order credits; no cutoff atZ.
C3,C5=Q(65,4),Q(809,50);ell3=c/Q(1098614,10**6);ell5=c/Q(1609439,10**6)
assert C3<WI and C5<WI
EI3=(WI-C3)/ell3+Q(33,20)*WI/ell3**2;EI5=(WI-C5)/ell5
newmain=Q(3,2)*(EI3+EI5)
newtrans=Q(3,2)*WI/ell3**2
PhiI=newmain+newtrans+2*sq(newmain*newtrans)
assert 0<PhiI<Phi<Q(1,16)

c0,d0,e0=(Q(n,10**24) for n in (271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-e0);alpha=A-1;beta=(c0-d0)*A;k0=Q(8,225)
w=Q(557,5000);cs=sq(Q(301,500)*L1/(1-2*infl),10**6);t=k0*w/cs
assert Q(1,2**11)<t<1 and cs<6
Delta=Q(1123,200)*Q(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
assert Q(19,100)*41**2<Q(137,20)**3
V=Q(137,20)*cs*cs/(k0*k0*A*A)
Dtest=cs*cs/(k0*k0*A**3)*(Q(341,1000)*alpha+Q(3,10)*beta)+Delta/t**2
f=1+Q(1,10**18);ep=Q(1,2**220)
payments=[Delta,f*V*high,2*f*low/t**2,f*512*C/(c*c*t*t),f*Phi/t**2,2*f*sq(Dtest*PhiI),10*f*ep/t**2+10*f*ep/t]
ticks=up(10**18*sum(payments,Q()))
base=224201585006408
assert Q(155939737338825054521745,695533608*10**18)<Q(base,10**18)
cap=base+ticks+2
assert cap<224202274000000<224202350191918
print('component ceilings',[up(10**18*x) for x in payments])
print('totalticks',ticks,'exact strict cap numerator',cap)
print('frozen conservative strict cap',224202274000000,'/10^18')
print('cstar',cs,'t',t)
print('PASS all real X>=2^(2^69), literal integer denominator; complete proofs required.')

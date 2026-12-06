from fractions import Fraction as F
from math import isqrt, lcm, factorial
from collections import Counter

def introot(n,k):
    lo=0; hi=1<<((n.bit_length()+k-1)//k)
    while lo+1<hi:
        m=(lo+hi)//2
        if m**k<=n: lo=m
        else: hi=m
    return lo

def exp_lo(x):
    return sum(x**n/factorial(n) for n in range(12))

assert all(exp_lo(x)>n for x,n in [(F(347,500),2),(F(11,10),3),
           (F(17,10),5),(F(11,4),15),(F(31,10),21),(F(3),16)])
L=1
for h in range(1,100):
    L=lcm(L,3**h-1)
    if h>=71:
        assert L.bit_length()*F(347,500)<F(7,20)*h*h
factor=F(1000001,1000000)
assert F(1024,1023)**3 < F(101,100)**2
assert F(7,5)*F(101,100)*F(9,4)+11*F(101,100)*F(8,27)<8
assert 16**2>3**5
assert factor*(F(28,5)*(F(18,35)+F(4,70))
               +F(50,3)*(F(18,35)+F(7,70)))<14
assert factor*F(51,50)*F(12,5)<F(5,2) and 2560*75<2**30
assert F(33,4)*(F(6,5)*F(31,10)+F(8,5))/21<F(9,4)
assert 22*(F(10,9)+F(5,3))<62 and F(8,3)*(62*13+26)<2300

def orbit(x,p):
    ways=[1]
    y=x%p
    while y!=1:
        ways.append(y); y=y*x%p
    return ways

checked=0
for p in range(7,300):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):
        continue
    a,b=orbit(3,p),orbit(5,p)
    n,m=len(a),len(b)
    R=Counter((x+y)%p for x in a for y in b)
    collision=F(sum(c*c for c in R.values()),n*n*m*m)
    assert collision<=min(F(1,n),F(1,m),F(1,p)+F(p,lcm(n,m)*n*m))
    if p==271:
        assert collision==F(256,54675)
    checked+=1
print("direct two-base subgroup collision controls",checked)
SCALE=10**18
ceil=lambda y: -((-y.numerator*SCALE)//y.denominator)
beta=F(271772074279126736580-759407019371064967,10**24-291803558458345998)
E=F(291803558458345998,SCALE)/10**6
AA=1/(1-E)
K=F(5599846886281208898725427468173385767431556053,
    5417061162504744415522843213079608981933593750)
u=F(7,4)
bound=K*(1+F(926977884,10**12))
theta=(u-1)/(u*bound-1)
m_min=F(1095,1575)/F(2268000,3220063)
r=beta/(AA*m_min)
lam=F(23,4)
d=(lam-1)*r
assert 0<d<theta<u
assert ((lam-1)**2/(4*lam))**2 < (u-d)/(u+r)*((theta-d)/(theta+r))**2
for s,h,tail,prefix,payment,cap in (
    (127,224201493278458,24,2300,849650482,224202342928942),
    (129,224201827084073,24,2300,399451544,224202226535619),
):
    x=2**s
    Z=21*2**(s-6)
    C=F(2*x,3)
    t=F(80,2**24)
    Csp=F(23,2)
    assert Z>=3**70 and F(225,8)*t*Csp<=lam*beta
    lg_lo=F(69,100)*(s-2)
    lg_hi=max(F(128),F(25,36)*(s-1))
    assert Csp*Csp>=F(51,50)*lg_hi
    B=F(33,2*introot(Z**4,7))+F(9,4*isqrt(Z)*lg_lo)+F(5*3**20,4*Z)
    R=(tail*B+F(3936,25*Z))*F(2500,24649)
    R+=(prefix*(1+F(25,18)*s)+512)/C
    Phi=F(135,8)*lg_hi/C
    assert Phi<F(1,16)
    logmod=F(104,69)*Z
    assert F(x,32)>100+10*2**33+220 and F(x,2)>logmod+230
    assert x>2*logmod+230 and x>logmod+70
    eps=F(1,2**220)
    den=1+F(1,SCALE)
    a=F(225,10**6)*Phi
    p=2**300
    root=F(isqrt(a.numerator*p*p//a.denominator)+1,p)
    sq_err=den*(R+Phi+3*eps)/t**2
    signed=2*den*(root+3*eps)/t
    assert ceil(sq_err+signed)==payment and h+payment+2==cap<224202369437801
    print(s, "error components", ceil(sq_err),ceil(signed),"charge",payment,"cap",cap)

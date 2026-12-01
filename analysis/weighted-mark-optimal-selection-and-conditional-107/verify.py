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

assert all(exp_lo(x)>n for x,n in [(F(347,500),2),(F(11,10),3),(F(163,100),5)])
L=1
for h in range(1,100):
    L=lcm(L,3**h-1)
    if h>=71:
        assert F(347,500)*L.bit_length()<F(7,20)*h*h
assert F(61,200)*F(163,100)+F(5,16*40000)<F(1,2)
assert (F(163,100)+F(2,3)*F(11,10))*F(201,200)*F(101,100)<F(12,5)
assert F(1024,1023)**3 < F(101,100)**2
assert F(17,20)*F(49,25)+F(12,5)*F(101,100)*F(125,343)<F(64,25)
assert 8**2*7**5>16**5
pref=F(1000001,1000000)
integral=pref*(F(14,5)*(F(18,35)+F(43,25*82))
               +7*(F(18,35)+F(148,25*82)))
assert integral+F(1,100)<F(113,20)
assert (2560*75+1)*100<2**30
assert F(11,10)*F(113,20)==F(1243,200)
assert F(8,3)*(62*13+26)<2300

z0=3**70
assert 7**10*z0**3 > 5**10*40001**10
assert 2**5*101**10 < z0**2  # (1/2)(yt)^(2/5) > 101^2
u=F(1000001,78*1000000)
split_correction=F(101293,100000)
assert 1+u+u*u/(2*(1-u)) < split_correction
assert F(9,5)*split_correction<F(15,8)
assert F(128,25)**5<16**3 and (17*512)**2<38**5
assert pref*16*38*(F(4,5)+F(17,5*78))+F(1,100)<517
assert 2560*83*100<2**26
assert 202*(F(10,9)+F(5,3))<562
assert F(8,3)*(562*13+26)<20000

assert 10**2 < F(47,10)**3
assert pref*F(32,5)*F(47,10)*(F(4,5)+F(23,5*70))+F(1,10)<F(263,10)
assert pref*1024*F(6,5)<1300
assert 10*1300*73*7<2**23
E_s=F(512,125)*pref/70
assert 1/(1-2*E_s)<F(8,7) and F(9,5)/(1-E_s)<2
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
    (107,224201493278458,24,20000,873848143,224202367126603),
):
    x=2**s
    Z=x//16
    assert 1024**3*x**5<10**5*Z**6
    # For the global packing proof, at H=M the low-order and joint cuts have
    # integer floors far above 40000 and 100 respectively; all H>=M improve.
    assert 7**10*x**5>5**10*10**5*40001**10
    assert x*x>10**2*2**3*101**6
    C=F(2*x,3)
    t=F(75,2**24)
    Csp=F(49,4)
    assert Z>=2**100 and F(225,8)*t*Csp<=lam*beta
    lg_lo=F(69,100)*(s-4)
    lg_hi=max(F(128),F(25,36)*(s-1))
    assert Csp*Csp>=F(51,50)*F(8,7)*lg_hi
    W=introot(Z**3,4)
    assert lg_lo>=70 and W>=isqrt(Z)
    B=F(20503,1000*introot(x*x,3))+F(5,W)+F(5,4*Z)
    R=(tail*B+F(3936,25*Z))*F(2500,24649)
    R+=(prefix*(1+F(25,18)*s)+512)/C
    Phi=18*lg_hi/C
    assert Phi<F(1,16)
    logmod=F(104,69)*(Z+W)+F(128,345)*x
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

# Exact fractional-knapsack control and its layer-cake identity.
items=((F(2), F(1)),(F(4), F(3)),(F(7), F(4)),(F(9),F(1)))
budget=F(6)
order=sorted((c/w,c,w) for c,w in items)
selected=F(0); residual=F(0); A=F(0); integral=F(0)
for i,(h,c,w) in enumerate(order):
    spent=min(c,budget-selected)
    selected+=spent
    residual+=(c-spent)/h
    A+=c
    endpoint=1/order[i+1][0] if i+1<len(order) else F(0)
    integral+=max(0,A-budget)*(1/h-endpoint)
assert selected==budget and residual==integral
print("layer cake = fractional residual",residual)

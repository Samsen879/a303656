from fractions import Fraction as F
from math import isqrt, lcm, factorial

A=F(343,1000)
L=1
for h in range(1,100):
    L=lcm(L,3**h-1)
    if h>=81:
        assert L.bit_length()*F(347,500)<A*h*h
exp9=lambda v: sum(v**k/factorial(k) for k in range(9))
assert exp9(F(347,500))>2
eta=F(49,50)
c=F(51,50)
pref=F(1000001,1000000)*c
d=A/eta
assert F(74,125)**2>d and exp9(F(53,50))>1/d
uniform=pref*F(22,7)*F(74,125)
assert uniform*F(3,5)<F(23,20)
assert uniform*(F(3,5)*F(53,50)+F(8,5))+F(99,80)<6
assert pref*F(6,5)*d<1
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
    (135,224201493278458,16,205,801478393,224202294756853),
    (138,224201827084073,24,139,398573362,224202225657437),
):
    x=2**s
    Z=21*2**(s-6)
    C=F(2*x,3)
    t=F(80,2**24)
    Csp=F(23,2)
    assert Z>=3**80 and F(225,8)*t*Csp<=lam*beta
    lg_lo=F(69,100)*(s-2)
    lg_hi=max(F(128),F(25,36)*(s-1))
    assert Csp*Csp>=F(51,50)*lg_hi
    B=(F(23,20)+6/lg_lo)/isqrt(Z)+1/(Z*lg_lo)+F(5*3**40,4*Z)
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

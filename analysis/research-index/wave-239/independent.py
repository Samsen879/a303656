"""Independent finite gates, Euler kernel and D=1 modular phase checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def root(n,k):
    x=1<<((n.bit_length()+k-1)//k)
    while True:
        y=((k-1)*x+n//x**(k-1))//k
        if y>=x:
            assert x**k<=n<(x+1)**k
            return x
        x=y

# Independent coefficient budgets from the selected-prime mass and
# the antiderivative of t^(-7/5)((6/5)log(t)+2/5).
z0=3**70
assert 7**10*z0**3>(5*40001)**10
assert z0**2>2**5*101**10
assert F(128,25)**5<16**3
assert (8704)**2<38**5
near=F(1000001,1000000)*16*38*(F(4,5)+F(17,390))+F(1,100)
assert near<517
assert 2560*83*100<2**26 and F(1,3)>F(1,83)
u=F(1000001,78000000)
euler=F(101293,100000)
assert 1+u+u*u/(2*(1-u))<euler and F(9,5)*euler<F(15,8)
assert 202*(F(10,9)+F(5,3))<562 and F(8,3)*(562*13+26)<20000
print("selected-prime packing and Euler budgets",near,euler)

joint=-(-155939673538953189365634//695533608)
for s,head,ticks,cap in ((117,joint,818669863,224202311948323),
                        (118,224201827084073,529051570,224202356135645)):
    n=2**s
    Z=7*2**(s-5)
    W=root(Z**3,4)
    Y=512*Z
    T=root(Z**2,3)//8192
    assert Z>3**70 and Y>3**76
    assert 1024*T<=Z and (8704*T)**3>=Z*Z
    assert (Y*T)**3*128**5<= (25*Z)**5
    # The product of the two LCMs gives both exponent contributions.
    h=isqrt(Z)
    assert F(5*h*(h+1),8*Z*W)+F(5,8*h*h)+F(1,W)<F(5,W)
    # Even summing every integer p>Z gives a deep-power allowance.
    assert F(1,Z)<F(5,4*Z)
    logq=F(104,69)*(Z+W)+F(50,69)*Z
    assert logq+230<F(n,2) and 2*logq+230<n and logq+70<n
    assert F(n,32)>320+10*2**33
    assert 1000*(1+F(1,2**230))<1024
    t=F(5,2**20)
    beta=F(271012667259755671613,10**24-291803558458345998)
    assert F(225,8)*t*F(23,2)<F(23,4)*beta
    assert F(69,100)*(s-3)>=78 and F(69,100)*(s+6)>82
    h=max(128,F(25*(s-1),36))
    assert F(51,50)*h*euler<=F(23,2)**2
    C=F(2*n,3)
    tail=F(101,100)*(F(517,root(Z**2,3))+F(113,20*root(Y**4,7)))+F(5,W)+F(5,4*Z)
    R=(24*tail+F(3936,25*Z))/F(157,50)**2
    R+=(20000*(1+F(25*s,18))+512)/C
    phi=F(135,8)*h/C
    e=F(1,2**220)
    f=1+F(1,10**18)
    lin=f*((R+phi+3*e)/t**2+6*e/t)
    sq=(2*f/t)**2*phi*F(225,10**6)
    def passes(k):
        v=F(k,10**18)-lin
        return v>0 and v*v>sq
    assert not passes(ticks-1) and passes(ticks)
    assert head+ticks+2==cap
    print("exact gate",s,ticks,cap,224202369437801-cap)
assert 224202311948323<224202356135645

# Enumerate local kernels independently on several primes and
# valuations. Check the shell formula at depths beyond each split.
def w(z,p,e):
    x=z%(p**e)
    if not x:
        return 1 if e%2 else p
    j=0
    while x%p==0:
        j+=1
        x//=p
    return (p+1) if j%2==0 else 0
for p in (3,7,11):
    for v in (0,1,2):
        for e in (v+1,v+2):
            q=p**e
            row=[w(z,p,e) for z in range(q)]
            assert sum(row)==p*q
            for a in (1,p-1):
                cross=F(sum(b*row[(z+a*p**v)%q] for z,b in enumerate(row)),p*p*q)
                assert cross==(1-F(1,p*p))*sum(F(1,p**j) for j in range(v+1))
print("independent prime-adic kernel shells passed")

# Exhaust all residue pairs of the literal dyadic types modulo 128.
i3=pow(3,-1,128)
A,S=(3**92378-3**22610)//2,(3**92378+3**22610)//2
minus={}
plus=set()
for x,y in product(range(128),repeat=2):
    increment=((3*x)**2+(i3*y)**2-x*x-y*y)%128
    if x%2 and y%2 and x*y%16==S%16:
        plus.add(increment)
    if x*y%32==A%32 and x%2==y%2==0:
        if x%4==2:
            minus.setdefault((1,3),set()).add(increment)
        elif y%4==2:
            minus.setdefault((3,1),set()).add(increment)
        else:
            assert (x*x+y*y)%16==0
assert plus=={64} and minus=={(1,3):{32},(3,1):{96}}
for inc in (32,96):
    assert len({0,inc,64,(inc+64)%128})==4
assert all((2*V-2*q)*4<17*p for p,q in ((A,S),(S,A))
           for V in (isqrt(2*3**(2*92378)+25),))
print("independent exhaustive two-axis dyadic increments and height cut passed")

"""Independent Ramanujan-conductor, exact stop, and Fano marker controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import loads
from math import gcd, factorial
from pathlib import Path

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    odd=0
    for p in range(2,n+1):
        if p*p>n:
            break
        if n%p==0:
            n//=p
            odd+=1
            if n%p==0:
                return 0
    return (-1)**(odd+(n>1))
def orbit(base,mod):
    seen={}
    x=1%mod
    while x not in seen:
        seen[x]=len(seen)
        x=x*base%mod
    return tuple(seen)[seen[x]:]
def laws(d):
    return Counter((a+b)%d for a,b in product(orbit(3,d),orbit(5,d)))

def gauss_square(d,a):
    val=0
    for h in range(d):
        if (2*h)%d==0:
            exponent=F(a*h*h,d)%1
            assert exponent in (0,F(1,2))
            val+=(1 if exponent==0 else -1)
    return d*val
for d in range(1,91):
    for a in range(d):
        if gcd(a,d)==1:
            assert F(gauss_square(d,a)**2,d*d)==(1 if d%2 else 0 if d%4 else 4)

# Compute primitive energies directly by a closed Mobius sum over collision
# masses, rather than recursively subtracting earlier conductors.
powers=divisors(2520)
mass={}
for d in powers:
    law=laws(d)
    mass[d]=F(d*sum(x*x for x in law.values()),sum(law.values())**2)
layers=[F(0)]*4
for d in powers:
    if 120%d==0:
        continue
    E=sum(mu(d//v)*mass[v] for v in divisors(d))
    assert E>=0
    a=(d&-d).bit_length()-1
    layers[a]+=F(gauss_square(d,1)**2,d**4)*E
assert layers==[F(629,1786050),F(0),F(3293,3572100),F(5777,7144200)]
print("1625 exact primitive Gauss multipliers and independent Mobius layer sum",*(str(x) for x in layers))

def log_range(x,terms=19):
    z=(x-1)/(x+1)
    low=2*sum(z**(2*i+1)/(2*i+1) for i in range(terms))
    return low,low+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
lo2,hi2=log_range(F(2))
lo54,_=log_range(F(5,4))
g=sum(F(1,j) for j in range(1,101))-6*lo2-2*lo54
assert g<F(7,12)
x=F(7,12)
assert sum(x**i/factorial(i) for i in range(13))+x**13/factorial(13)/(1-x/14)<F(9,5)
assert 2+734*hi2<512 and 2*(1+364)*lo2>100
assert F(9,15)*(1+F(1,20000))*F(50,49)<F(5,8)
assert 4*F(1,2)*35*(3+2*hi2)<400
w=3*2**364
assert 2**365<=w<2**366
# Independently test the LTE growth recurrence without materializing 3^w.
for j in range(1,18):
    assert pow(3,2**j,2**(j+3))==1+2**(j+2)
assert F(3,2)*F(5,8)*512*(3+F(1,2**365))+F(400,2**400)<1441
assert 3**400>400*2**400 and w>=400
# 3^w/w is increasing, so 400*w/3^w < 400/2^400 once w>=400:
assert 3**400>400*2**400

# Reuse only the fixed reference #1616's actual budget and first-moment allowance.
U=2**512
C,expo=2**1208,2**1209
qlog=2*w*w
Jdiff=F(900000*w*U*U,C*C)+F(14416,U)*(5+2*512*hi2)+F(16384*w,C)
assert Jdiff<F(1,2**486)
assert max(10+qlog-expo//2,10+2*qlog-expo)<-500
assert 217*(F(1,2**243)+2*F(1,2**500))<F(1,2**234)
U0=2**427
raw=F(18480+160000*U0*(1+2*1208*hi2)+25000*w*U0,C)+F(50000,U0)*(5+2*427*hi2)
assert raw+3*F(1,2**500)<F(1,2**400)
assert max(100+10*2**257-expo//32,7+2*qlog-expo//2,6+3*qlog-expo)<-500
z=F(6,5)*2**114
assert z**16>w**5
A=2*F(11,10)*216*12*z
tau=F(7,2**160)
D=217*(F(1441,w)+F(1,2**400))
delta=F(35,10**11)
assert A*tau/3+D/tau**2+2*F(1,2**234)/tau<delta
assert qlog+217-expo<-60
scores=loads(Path("sources/1592/slice-totals.json").read_text())
assert [(x["slice"],x["addresses"]) for x in scores]==[(j,3220063) for j in range(216)]
v=[int(x["score"]) for x in scores]
assert sum(v)==155940044968311763172 and [j for j,x in enumerate(v) if x==max(v)]==[71,179]
den=3220063*10**15
eps=F(1,10**18)
caps=[F(x,den)+eps+delta for x in v]
ceil18=lambda x:-(-x.numerator*10**18//x.denominator)
assert tuple(map(ceil18,(max(caps[::2]),max(caps[1::2]),sum(caps)/216+eps)))==(
    225002196400802,226887315867680,224202377299180)
print("1625 independently checked inherited raw/cross budget and rounded all 216 scores")

# Exact unmarked double at native exponent; construct via finite geometric product.
W=3**323
B=W**143
label=W**70
AA=W**70*(W-1)*(W**72-W**36+1)
QQ=(W**36+1)*sum(W**i for i in range(108))
assert AA*QQ==B*B-label
k,L=F(2*AA-QQ,4),F(2*AA+QQ,4)
assert k.denominator==L.denominator==1
k,L=int(k),int(L)
U=B*B+2*k*k
assert U-label==2*L*L and U+label==2*(L*L+label)
H,n=25+B**4,25+U*U
assert H<n<2*H and n-H==(2*k*B)**2+(2*k*k)**2
assert n-(25+label*label)==(2*L*L)**2+(2*L*W**35)**2
p=53
assert (U%p,pow(B,2,p),label%p)==(26,52,38)
assert (U*U-B**4)%p!=0
assert all((z*z-8)%p for z in range(p))
assert (1-38)*pow(2,-1,p)%p==8
for k0 in range(p*p):
    u0=(B*B+2*k0*k0)%(p*p)
    diff=(u0*u0-pow(B,4,p*p))%(p*p)
    if diff%p==0 and diff:
        assert u0%p==1 and (u0-label)*pow(2,-1,p)%p==8
print("1623 exact two norms and exhaustive marker residue p53^2 across all k classes")

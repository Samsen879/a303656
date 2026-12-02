"""Independent Euler fractions, signed clocks, and relative H91 norm."""
from fractions import Fraction as F
from itertools import chain
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def log(x):
    x=F(x)
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:
        e-=1
    assert e>=0

    def atanh(y):
        t=(y-1)/(y+1)
        assert 0<=t<=F(1,3)
        b=2*sum(t**k/k for k in range(1,81,2))
        return b,b+2*t**81/(81*(1-t*t))

    lo,hi=atanh(x/F(2)**e)
    l,u=atanh(F(2))
    return lo+e*l,hi+e*u


def linear_totients(n):
    phi=[0]*(n+1)
    least=[0]*(n+1)
    primes=[]
    phi[1]=1
    for j in range(2,n+1):
        if not least[j]:
            least[j]=j
            primes.append(j)
            phi[j]=j-1
        for p in primes:
            q=p*j
            if q>n:
                break
            least[q]=p
            if least[j]==p:
                phi[q]=p*phi[j]
                break
            phi[q]=(p-1)*phi[j]
    return phi,least


l2,u2=log(2)
lD,uD=log(8*10**9)
assert lD>22 and log(105)[1]<5 and F(693147,10**6)<l2
PiI=prod(1-F(1,p*p) for p in (3,7,11,19,23))
PiS=prod(1-F(1,p*p) for p in (5,13,17))
assert PiI==F(88473600,102932291)
S=F(891,500)*F(11,28)*PiI
I=F(891,500)*F(11,14)*PiS
assert S==F(197074944,327511835)
# Use the actual lower log of the common validity-domain endpoint.
u=F(1,420)/lD+F(1,280)/lD**2
base=(S/(1-u),I/(1-u),F(25,9)**2*PiI**2*I/(1-u))
assert all(x<y for x,y in zip(base,(F(301,500),F(4,3),F(38,5))))
print("base squared Euler coefficient upper millionths",*(int(x*10**6)+1 for x in base))
assert sum(F(w,2**j) for j,w in enumerate((1,0,4,4)))*sum(F(1,3**j) for j in range(4))==F(25,9)*F(4,3)

H=10**6
phi,spf=linear_totients(H)
totals=sum(phi),sum(phi[n] for n in range(1,H+1) if n%4)
assert totals==(303963552392,253302793426)
assert log(3)[1]+log(5)[1]<F(2709,1000)
K0,KI=(F(2709,1000)*x+2*H for x in totals)
assert (K0,KI)==(F(102929907928741,125),F(343099633695517,500))
print("linear-sieve totient sums and two support budgets",totals,K0,KI)

def valuation(n,p):
    j=0
    while n%p==0:
        n//=p
        j+=1
    return j


q=lcm(*range(1,38))
r3=lcm(*(3**j-1 for j in range(1,36)))
r5=lcm(*(5**j-1 for j in range(1,36)))
joined=lcm(q,r3,r5)
for p,want in ((41,(8,20)),(71,(35,5))):
    orders=tuple(next(j for j in range(1,p) if pow(b,j,p)==1) for b in (3,5))
    assert orders==want
    assert [valuation(v,p) for v in (q,r3,r5,joined)]==[0,1,1,1]
assert joined==q*(r3//gcd(r3,q))*(r5//gcd(r5,q))//gcd(r3//gcd(r3,q),r5//gcd(r5,q))
print("native overlapping split/inert support: 41 and 71 counted once")

def measure(K,d,eps,z,zl):
    s=d+eps
    # This is an integral of the deliberately enlarged support envelope.
    return F(z,z-1)*(2*eps+s*log(1+K/(s*z))[1])/zl


def first_missing(p,z):
    e=1
    while p**e<=z:
        e+=1
    return e


def odd_order(p,b):
    k,n=p-1,p-1
    while n>1:
        d=spf[n]
        while n%d==0:
            n//=d
        while k%d==0 and pow(b,k//d,p)==1:
            k//=d
    v=1
    while pow(b,k,p**(v+1))==1:
        v+=1
    return k,v

low=[p for p in range(7,35802,4) if spf[p]==p]
assert len(low)==1913
for L,Z,term,K,slack_floor,depth,prior in (
    (F(1,256),2**39,39,K0,150501539223,(16,9),41),
    (F(11,1024),3*2**40,41,F(824*10**9),65844106046,(17,10),42),
):
    zl,zu=log(Z)
    logfloor=27 if L==F(1,256) else 28
    assert logfloor<zl<zu<logfloor+1
    assert F(2,840*logfloor)+F(5,Z)<F(1,10000)
    assert F(1,1152)-1/(840*zl)>0
    C=F(693147,10**6)*L*2**50
    c=F(99,100)*C
    assert C/2-F(1001,1000)*Z-K-230*u2>slack_floor
    assert c>=2**prior and c>2*zu+140 and c*c>9*Z
    assert F(621,1000)*c>Z and L*2**37>4*60011+400
    j,k=(19,26) if term==39 else (20,27)
    assert F(10001,10000)+(logfloor+1)*(F(1,2**j)+F(60,2**k))<F(1001,1000)
    assert F(891,1850)*(2-zl)+F(89,375)*zl<0
    assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125*22))*F(10003,10000)<F(1,2)
    assert (1+F(20*37**2,9*2**prior))*(32+F(240,2**prior))*F(50,27)*F(50,157)**2<F(61,10)
    for b,v,pad in ((3,F(91,100),4),(5,F(621,1000),2)):
        assert (v*c+pad)*log(b)[1]+2*u2<c
    for p in chain((5,17),low):
        for b in (3,5):
            if p!=b:
                k,v=odd_order(p,b)
                assert k*p**max(0,first_missing(p,Z)-v)>H
    assert (first_missing(5,Z)-1,first_missing(17,Z)-1)==depth
    assert 2**(first_missing(2,Z)-2)>H and 2*3**(first_missing(3,Z)-1)>H
    tags=tuple((v**32).bit_length()-1 for v in ((Z-1)//2,H,H))
    assert all(x<=y for x,y in zip(tags,(1887,960,904)))
    assert 2**24<2**28<2**term<=Z<2**50
    if term==39:
        e=1/(840*zl)
        packed=tuple(measure(total,d,eps,Z,zl) for total,d,eps in
                     ((K0,F(1),F(1,10000)),(K0,F(1,2),e),(KI,F(1,2),e)))
        assert all(a<b for a,b in zip(packed,(F(339,10000),F(257,10000),F(232,10000))))
        assert packed[2]<F(47,500)
        short=F(1001,1000)*8*10**9+K0+230*l2-2**40*u2
        assert short>69322977660
        print("support packing upper millionths",*((x*10**6).__ceil__() for x in packed),
              "L<=1/512 separate lattice excess floor",int(short))
    else:
        inflation=K/((Z-1)*zl)
        assert inflation<F(1,100)
        ell=41*l2
        err=(F(3,2)/ell**2+F(1,2)/zl**2+1/ell-1/zu)/840
        grid=10**25
        ratio=F((grid*zu/(41*u2)).__ceil__(),grid)
        tail=log(ratio)[1]/2+err+K/(Z*zl)
        assert err<F(4,10**5) and tail<F(47,500)
        zm=F(82400000000000,29)
        assert F(1001,1000)*zm+K+230*l2>9*2**39*u2
        assert F(9999,10000)*zm>7*2**39*u2
        print("ordinary inflated mass upper millionths",(inflation*10**6).__ceil__(),
              "terminal mass upper millionths",(tail*10**6).__ceil__())
    print("L",L,"terminal",term,"actual marker depths",depth,"tags",tags,
          "lattice slack floor",int(C/2-F(1001,1000)*Z-K-230*u2))

for X in map(F,("401/4","403/4","1000003/8","1189/8","10401/2")):
    N=(2*X).__floor__()-X.__floor__()
    labels=[3**a+5**b for a in range(4) for b in range(3)]
    assert labels.count(28)==2 and abs(X-N)<=F(1,2)
    assert all((2*X-s).__floor__()-(X-s).__floor__()==N for s in labels)
assert (2*F(401,4)).__floor__()-F(401,4).__floor__()==100
print("both literal shifted floors and repeated labels pass")

# Independent J_h: evaluate the square-resultant identity using Dickson doubling.
def mul(x,y):
    zz=x[1]*y[1]
    return (x[0]*y[0]-28164*zz,x[0]*y[1]+x[1]*y[0]+49284*zz)



def dickson_G(n):
    a,b=(2,0),(0,1)
    for bit in f"{n:b}":
        u,v=mul(a,b)
        q=(u,v-1)
        if bit=="0":
            x,y=mul(a,a)
            a,b=(x-2,y),q
        else:
            x,y=mul(b,b)
            a,b=q,(x-2,y)
    return a


def Krel(n):
    x,y=dickson_G(n)
    x-=2
    resultant=x*x+49284*x*y+28164*y*y
    square,rem=divmod(abs(resultant),70400)
    root=isqrt(square)
    assert rem==0 and root*root==square
    return root


def signed_trace(exponent,m):
    def times(u,v):
        a,b=u
        c,d=v
        return ((a*c-b*d)%m,(a*d+b*c+38*b*d)%m)
    value,power=(1,0),(0,1)
    while exponent:
        if exponent&1:
            value=times(value,power)
        exponent//=2
        if exponent:
            power=times(power,power)
    return (2*value[0]+38*value[1])%m-1

assert (-356)**2-2*49284-4==28164
assert 2**2-49284*2+28164==-70400
E,S=map(int,re.findall(r'const Z [ES]\("([0-9]+)"',(ROOT/"sources/2492/verify.cpp").read_text()))
g=gcd(E,S)
C=S//(657*g)
d=C//275
assert g==600836544 and S==657*g*C and C==275*d and gcd(330,d)==1
n=15*g*d
guard=2*3*5*7*11*19*23*31*C
assert gcd(guard,signed_trace(275*n,guard))==1
for h,bits in ((1,16838),(13,218865)):
    assert d%h==0
    J,r=divmod(Krel(2475*h)*Krel(9*h),Krel(225*h)*Krel(99*h))
    assert r==0 and J.bit_length()==bits
    if len(sys.argv)==2:
        proc=subprocess.run([sys.argv[1]],input=f"{n:x} {J:x}",text=True,
                            check=True,capture_output=True)
        assert not proc.stderr
        result=tuple(map(int,proc.stdout.split()))
    else:
        result=(gcd(J,signed_trace(n,J)),gcd(J,signed_trace(275*n,J)))
    assert result==(1,1)
    print("independent J",h,bits,*result)
stock=[p for p in range(2,17924) if spf[p]==p and d%p==0]
assert len(stock)==89 and prod(stock)==d
N=2475*d

def crt(rs):
    return sum(r*(N//m)*pow(N//m,-1,m) for r,m in rs)%N

def exp(u,t):
    return crt([(1,9),(int(u==1),25),(int(u==2),11),*((t,p) for p in stock)])

order=lambda v:N//gcd(N,v)
a=exp(1,1)
for b,want in ((exp(2,-1),(1,d)),(exp(2,2),(d,d))):
    assert (order(a),order(b))==(225*d,99*d)
    assert (gcd(d,order(a+b)),gcd(d,order(a-b)))==want
print("abstract all-top cyclic controls: one can hit, both can miss; no native existence assertion")

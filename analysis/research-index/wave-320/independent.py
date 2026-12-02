"""Independent directed arithmetic for Wave 320 and exact native controls."""
from array import array
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent


def log(x):
    x=F(x)
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:
        e-=1
    assert e>=0

    def box(t):
        u=(t-1)/(t+1)
        lo=2*sum(u**j/j for j in range(1,113,2))
        return lo,lo+2*u**113/(113*(1-u*u))

    lo,hi=box(x/F(2)**e)
    a,b=box(F(2))
    return lo+e*a,hi+e*b


def totients(n):
    phi=array("I",[0])*(n+1)
    composite=bytearray(n+1)
    mobius=array("b",[0])*(n+1)
    primes=[]
    phi[1]=mobius[1]=1
    for j in range(2,n+1):
        if not composite[j]:
            primes.append(j)
            phi[j]=j-1
            mobius[j]=-1
        for p in primes:
            q=p*j
            if q>n:
                break
            composite[q]=1
            if j%p==0:
                phi[q]=p*phi[j]
                break
            phi[q]=(p-1)*phi[j]
            mobius[q]=-mobius[j]
    return phi,mobius,primes


def prime_divisors(n):
    q=2
    while q*q<=n:
        if n%q==0:
            yield q
            while n%q==0:
                n//=q
        q+=1+(q&1)
    if n>1:
        yield n


def ordprime(b,p):
    k=p-1
    for r in prime_divisors(k):
        while k%r==0 and pow(b,k//r,p)==1:
            k//=r
    return k


def lift(b,p):
    k=ordprime(b,p)
    j=1
    while pow(b,k,p**(j+1))==1:
        j+=1
    return k,j


def missing(p,Z):
    d=1
    while p**d<=Z:
        d+=1
    return d


H3,H5=10**6,40000
phi,mu,primes=totients(H3)
loo,luo=log(2)
hl,hu=log(H3)
l3,u3=log(3)
l5,u5=log(5)
assert 13<hl<hu<14 and F(109,100)<l3<u3<F(1099,1000) and u5<F(161,100)
tot=tuple(sum(phi[:h+1]) for h in (H3,H5))
toti=tuple(sum(phi[j] for j in range(1,h+1) if j%4) for h in (H3,H5))
assert tot==(303963552392,486345716)
assert toti==(253302793426,405282438)
K0=F(1099,1000)*tot[0]+F(161,100)*tot[1]+H3+H5
KI=F(1099,1000)*toti[0]+F(161,100)*toti[1]+H3+H5
assert (K0,KI)==(F(41855000085196,125),F(139516657350177,500))
assert F(1099,1000)*(3/F(157,50)**2+(hu+F(3,2))/H3+F(1,2*H3**2))+F(1,H3)<F(17,50)
P0=[2,*[p for p in primes if p<=35801 and p%4==3]]
assert len(P0)==1915
assert prod(F(p,p-1) for p in P0)>F(37,5)
assert prod(P0).bit_length()*luo<37000
assert F(1099,1000)+F(37001,H3)<F(6,5) and F(9,100)*H3>luo
assert F(11,5)+F(251,1300)/F(891,500)<F(7,3)
assert 1/(F(7999,10000)*F(15999,10000))+F(4,5)/(F(15999,10000)*10**4)+F(8,5)/F(992,1000)<F(12,5)
print("asymmetric totient sums, full support budgets, finite low product and sparse-degree gates",tot,toti,K0,KI)

def orbit(g,n):
    seen={}
    x=1
    while x not in seen:
        seen[x]=len(seen)
        x=x*g%n
    return tuple(seen)[seen[x]:]


def rho(n):
    a,b=orbit(3,n),orbit(5,n)
    v=Counter((x+y)%n for x in a for y in b)
    return F(sum(q*q for q in v.values()),len(a)**2*len(b)**2)


a,k=ordprime(3,13),len(orbit(3,25))
for nu in (1,2):
    assert rho(13**nu*25)<=rho(13)*F(gcd(a,k),k)
assert rho(13*25)==F(1,160)
print("shared actual clock control at 13*25",a,k,rho(13*25))

Z=2**35
zl,zu=35*loo,35*luo
u=F(10001,10000)
assert 24<zl<zu<25 and F(2,840*24)+F(5,Z)<F(1,10000)
assert F(1,1152)-1/(840*zl)>0
assert F(10001,10000)+25*(F(1,2**17)+F(60,2**23))<F(1001,1000)
B0=F(2,10000)+u*log(1+F(34,100)*4*H3**2/(u*Z))[1]
B1=2*u*luo
F0=hu+F(7,3)
# An independent finite Abel calculation on a linear cumulative envelope,
# then add its exact geometric remainder after the first 90 layers.
def sum_abel(t):
    n=90
    first=sum((F0+j*luo)*t**j for j in range(1,n))
    rest=t**n*((F0+n*luo)/(1-t)+luo*t/(1-t)**2)
    seq=[(F0+j*luo)*t**j for j in range(n+1)]
    assert all(x>y>0 for x,y in zip(seq,seq[1:]))
    finite=sum((B0+B1*j)*(seq[j]-seq[j+1]) for j in range(n))
    remainder=(B0+B1*(n-1))*seq[n]+B1*rest
    assert finite+remainder==B0*F0+B1*(first+rest)
    return finite+remainder

assert F(2,5)**3>F(1,16)
main=F(891,3700)*F(Z,Z-1)/zl*(sum_abel(F(1,2))/(H3*H5)+F(12,5*10**8)*sum_abel(F(2,5)))
assert F(15,37)*F(Z,Z-1)*(F(297,250)+F(86,125)/24)*F(10003,10000)<F(1,2)
W=isqrt(Z)
assert W>=7481 and F(63,20)+F(53,25)*F(W,W-1)<F(53,10)
power=F(53,10)*F(15,37)*(F(297,250)*hu+F(86,125))/(W*zl*H3)
third=F(3,2*Z)
ceilings=tuple((v*10**24).__ceil__() for v in (main,power,third,main+power+third))
assert all(t<=s for t,s in zip(ceilings,(18079954913690184,8170825797391,43655745685101,18131781485172676)))
print("independent asymmetric Abel, retained power, 3/p, total ceilings",ceilings)

def pack(K,d,e):
    v=d+e
    return F(Z,Z-1)*(2*e+v*log(1+K/(v*Z))[1])/zl


eps=1/(840*zl)
bounds=tuple(pack(K,d,e) for K,d,e in ((K0,F(1),F(1,10000)),(K0,F(1,2),eps),(KI,F(1,2),eps)))
assert all(x<y for x,y in zip(bounds,(F(979,10000),F(623,10000),F(587,10000))))
C=F(693147,10**6)*2**40
c=F(99,100)*C
slack=C/2-F(1001,1000)*Z-K0-230*luo
assert slack>11827494180 and 2**27>4*60011+400
assert c>=2**39 and c>2*zu+140 and c*c>9*Z and F(621,1000)*c>Z
assert F(891,1850)*(2-zl)+F(89,375)*zl<0
assert (1+F(20*37**2,9*2**39))*(32+F(240,2**39))*F(50,27)*F(50,157)**2<F(61,10)
for b,v,pad in ((3,F(91,100),4),(5,F(621,1000),2)):
    assert (v*c+pad)*log(b)[1]+2*luo<c
for p in (5,17,*P0[2:]):
    for b,h in ((3,H3),(5,H5)):
        if p!=b:
            k,v=lift(b,p)
            assert k*p**max(0,missing(p,Z)-v)>h
assert 2**(missing(2,Z)-2)>H3 and 2*3**(missing(3,Z)-1)>H5
assert (missing(5,Z)-1,missing(17,Z)-1)==(15,8)
tags=tuple((v**32).bit_length()-1 for v in ((Z-1)//2,H3,H5))
assert all(x<y for x,y in zip(tags,(1887,960,904)))
assert bounds[2]<F(47,500) and 2**24<2**28<2**35==Z<2**50
assert tot[0]*l3-H3>331*10**9 and 2**38*luo<193*10**9
labels=[3**a+5**b for a in range(4) for b in range(3)]
assert labels.count(28)==2
for X in map(F,("401/4","403/4","1000003/8","1189/8","10401/2")):
    N=(2*X).__floor__()-X.__floor__()
    assert abs(X-N)<=F(1,2)
    assert all((2*X-s).__floor__()-(X-s).__floor__()==N for s in labels)
print("physical slack floor",int(slack),"Euler support millionths",
      *((x*10**6).__ceil__() for x in bounds),"tags",tags,"marker depths 15 8")

# #2498: exact Möbius identity, separate necessary and sufficient accounting.
M=[0]
for x in mu[1:]:
    M.append(M[-1]+x)


def reservoir(a):
    low,high=(tot[0]*x for x in log(a))
    for d in range(1,34):
        q=F(1,a**d)
        s=sum(q**j/j for j in range(1,56))
        hi=s+q**56/(56*(1-q))
        x,y=sorted((-M[H3//d]*s,-M[H3//d]*hi))
        low+=x
        high+=y
    q=F(1,a**34)
    error=H3*q/((1-F(1,a))*(1-q))
    return low-error,high+error


rlo,rhi=(sum(v) for v in zip(reservoir(3),reservoir(5)))
assert 823148559056<rlo<rhi<823148559057
Z2=2**33
psi=F(100007,100000)*Z2
assert F(2,2000*22)+F(7,10*Z2)+F(51,50)*(F(1,2**16)+34*F(1,2**22))<F(7,100000)
actual=rlo-2**40*luo
fixed=actual-psi
assert actual>61025174270 and fixed>52434638382
p0=12927091321
assert p0>Z2 and all(p0%p for p in primes if p<=isqrt(p0))
assert (ordprime(3,p0),ordprime(5,p0))==(558020,725426)
assert all(pow(b,k,p0*p0)!=1 for b,k in ((3,558020),(5,725426)))
assert lcm(558020,725426)==7254260 and log(p0)[0]>F(2328,100)


def vander(T,r,s):
    n=r*s
    def avg(t):
        return F((t-1)*(4*t+1),6*t)
    return F(n*T,n-T)*(F(1099,1000)*avg(r)+F(161,100)*avg(s))


m4=vander(4*10**6,4192,2863)
m5=vander(5*10**6,4688,3199)
assert m4<36855020123
assert fixed-m4>15579618260 and fixed-m4-log(p0)[1]>15579618237
assert ((fixed-m4)/1099000).__ceil__()==14177
assert fixed-m5>926985108
for a,K in ((3,10),(5,7)):
    assert (a**K-1)**2<Z2
assert all(q*q<Z2 for q in (5**4-1,5**4+1,5**3-1,5**6+5**3+1,5**5-1,5**5+1))
known=F(1627629090585491+1606771779141290,10**9)
suff=psi+rhi+(230-2**40)*loo-known-log(p0)[0]
assert suff.__ceil__()==69612475893
print("symmetric real overlap floors",int(actual),int(fixed),int(fixed-m4),int(fixed-m4-log(p0)[1]),
      int(fixed-m5),"sufficient invoice ceiling",suff.__ceil__())

# #2501: independent reconstruction and Gaussian content bounds of both native stocks.
B,C=3**92378,3**22610
A,S=(B-C)//2,(B+C)//2


@cache
def cyclo(n):
    q=3**n-1
    for j in range(1,n):
        if n%j==0:
            q,r=divmod(q,cyclo(j))
            assert r==0
    return q


def gaussian(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])


def norm(x):
    return x[0]**2+x[1]**2


def divg(x,y):
    a,b=gaussian(x,(y[0],-y[1]))
    q,r=divmod(a,norm(y))
    s,t=divmod(b,norm(y))
    return None if r or t else (q,s)


for f,e_want,r_want in zip(json.loads((ROOT/"sources/2501/axes.json").read_text()),
                             ((1,0),(0,0)),((13,34),(17,2))):
    a=int(f["a_hex"],16)
    d=f["q"]*3**f["ell"]*prod(cyclo(j) for j in f["J"])
    assert A%a==S%d==0
    b,t=A//a,S//d
    minus,plus=(b-13*a,t-13*d),(b+13*a,t+13*d)
    W=[divg(x,(6,4)) for x in (minus,plus)]
    assert all(x is not None for x in W)
    N=[norm(x) for x in W]
    assert N[1]-N[0]==B and gcd(*N)==1 and minus[0]%13 and minus[1]%13
    U=N[0]+N[1]
    assert sha256(f"{U:x}".encode()).hexdigest()==f["expected_U_hex_sha256"]
    caps=[]
    e=[]
    for x in W:
        assert divg(x,(3,-2)) is None
        n=0
        while (y:=divg(x,(3,2))) is not None:
            n+=1
            x=y
        e.append(n)
        D=norm(x)//gcd(*x)
        D//=D&-D
        caps.append(D)
    assert tuple(e)==e_want and tuple(x//y for x,y in zip(N,caps))==r_want
    assert 13**(2*19782)+1<=2*min(caps)<13**(2*19783)+1
    if e[0]:
        flip=gaussian(divg(W[0],(3,2)),(3,-2))
        assert norm(flip)==N[0] and all(x%13==0 for x in gaussian((6,4),flip))
    print("native nonunit denominator stock",U%2**32,tuple(e),r_want,"excluded depths from 19783")

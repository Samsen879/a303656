from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
o = base/"verify.py"
n = base/"verify_nine.py"
assert sha256(o.read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(n.read_bytes()).hexdigest()=="17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d=run_path(str(o))
R,M,K,T,pell=(d[k] for k in ("R","M","K","T","powring"))
run_path(str(n))
ell=2*(R+M*K)
assert all(pell(ell,p)[1]==0 and pell(2*M*T,p)==(1,0) for p in (3,7))

def factor(a):
    p=2
    while p*p<=a:
        e=0
        while a%p==0:
            a//=p;e+=1
        if e:
            yield p,e
        p+=1
    if a>1:
        yield a,1

def norms(B,fac):
    powers={p:2*e for p,e in fac.items()}
    for p in (2,5):
        powers[p]=powers.get(p,0)+2
    ds=[1]
    for p,e in powers.items():
        ds=[g*p**i for g in ds for i in range(e+1)]
    for g in ds:
        b=100*B*B//g
        for a in range(isqrt((25*B*B-1)//g)+1,isqrt(50*B*B//g)+1):
            if gcd(a,b)>1:
                continue
            v=11*a*a+b
            c=isqrt(v)
            if c*c==v:
                yield g*a*a,g*a*c

@lru_cache(None)
def passW(p,e):
    m=p**e
    start=pell(ell,m)
    u,v=pell(2*M*T,m)
    x,z=start
    while True:
        z2=z*z%m
        if (100*z2*z2+36*z2+5)%m==0:
            return True
        x,z=(x*u+250*z*v)%m,(x*v+z*u)%m
        if (x,z)==start:
            return False

def packet(B,A,C,L,z,x,w):
    n0,n1,N=A*A+C*C,2*(A*x+C*w),x*x+w*w
    E=100*z*z+18+11*N
    e0,e1=11*n0+100*B*B,11*n1+200*B*z
    g1=F(n0*e1+n1*e0,2*L)
    G=(n0*E+n1*e1+N*e0-g1*g1)/(2*L)
    return N*E-4,G

hist=Counter()
left=[]
for B in range(1,4097):
    fac=dict(factor(B))
    for n0,L in norms(B,fac):
        for A in range(5*B,isqrt(n0)+1):
            C=isqrt(n0-A*A)
            if A*A+C*C!=n0 or gcd(A,C,B)!=1:
                continue
            hist["all"]+=1
            assert B%2
            if any(p%4==3 for p in fac):
                hist["inert"]+=1
                continue
            gates=[]
            for p,r in fac.items():
                s=0
                while n0%p**(s+1)==0:
                    s+=1
                e=2*r-s if s<=r else int(p!=5 and s<2*r and s%2)
                if e:
                    gates.append((p,e))
            if any(not passW(p,e) for p,e in gates):
                hist["W"]+=1
            elif n0%3 and L%3==0:
                hist["3"]+=1
            elif L%7 and not any(
                (f-G*G).numerator%7==0 for x in range(7) for w in range(7) if x or w
                for f,G in [packet(B,A,C,L,0,x,w)]):
                hist["7"]+=1
            else:
                left.append((B,A,C))
assert hist=={"all":2818,"inert":1572,"W":1227,"3":6,"7":5}
assert sorted(left)==[(2017,10228,5576),(2017,11252,3016),(2017,11528,1676),
              (2017,11596,1112),(2297,11704,5054),(2297,12768,1710),
              (2297,12882,0),(3061,16472,6106)]
print(hist,left)

B,A,C,L,z0=2297,12768,1710,624880056,2144
X,Y=8023246991182750815275863657068321681197073409,3610928766665609721354328038376828982176962114
det,den=abs(A*Y-C*X),8*L**3
q=lcm(B*det,B*den,B**5,B*961147000,4259**2,B*7*31*43*13)
rest,period=q,1
for p in (2,3,5,7,11,13,19,23,29,31,43,67,113,131,181,2273,2297,
          4259,1972451746508543,770402157891213241943):
    pe=1
    while rest%p==0:
        rest//=p;pe*=p
    period=lcm(period,pe*(p*p-1))
assert rest==1 and pell(2*M*T*period,q)==(1,0)
e=2*(R+M*(K+67434*T))
z=pell(e,q)[1]
assert z%B==z0 and (2*(500*z**4+180*z*z)+73)%4259**2==4259*4017
V=(z-z0)//B
x,w=A*V+X,C*V+Y
assert gcd(x,w)==1 and x%5==0 and (x*x+w*w)%20==1
assert e>100 and A>5*B
assert 2*((F(A,B)+F(X,10**100))**2+(F(C,B)+F(Y,10**100))**2)<100

f,G=packet(B,A,C,L,z,x,w)
assert G.denominator==1 and f%25==0
assert [f//25%p for p in (8,5,11,29)]==[1,1,9,7]
assert (f%23,f%131)==(16,107)
assert (x%(B*B),w%(B*B),f%B,int(G)%B)==(663804,0,1723,1148)
assert all((f-G*G)%p==0 for p in (7,11,13,23,29,31,43,131,B**4))
f,G=packet(B,A,C,L,z,x+10*B,w)
r=f-G*G
assert gcd(r.denominator,B)==1
assert (r.numerator*pow(r.denominator,-1,B**4))%B**4==8507855355246
assert r.numerator%B**3==0
print("2297: matched through p^4, adjacent carry fails at p^4")


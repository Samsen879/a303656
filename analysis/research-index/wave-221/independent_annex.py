"""Independent exact scan, central trace norm, and modular carry checks."""
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path

raw=Path("sources/1943/h91_crossphase.py").read_bytes()
assert sha256(raw).hexdigest()=="5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
values=dict(l.split(" = ") for l in raw.decode().splitlines() if l.startswith(("E = ","S = ")))
E,S=(int(values[k]) for k in "ES")

def pell(n,m):
    x,y=1%m,0
    for digit in bin(n)[2:]:
        x,y=(x*x+250*y*y)%m,2*x*y%m
        if digit=="1":
            x,y=(39480499*x+250*2496966*y)%m,(2496966*x+39480499*y)%m
    return x,y

def W(z):
    return 100*z**4+36*z*z+5

def chi(a,p):
    a=pow(a%p,(p-1)//2,p)
    return -1 if a==p-1 else a

upper=65000
prime=bytearray([1])*(upper+1)
prime[:2]=b'\0\0'
for p in range(2,isqrt(upper)+1):
    if prime[p]: prime[p*p::p]=bytes((upper-p*p)//p+1)
eligible=[]
for p in range(7,upper+1,4):
    if prime[p] and S%p and chi(-11,p)==1:
        m=p-chi(250,p)
        eligible.append((p,m,pell(m,p*p)))
assert len(eligible)==1599
assert [(p,m) for p,m,t in eligible if t==(1,0)]==[(191,190)]
assert sha256(repr(eligible).encode()).hexdigest()=="d0a9d32087c56940baf1edca21e18ca14b8040165d2a6f473c96c9fec11f115f"

def branch(p,s):
    assert s*s%p==(-11)%p
    return [(chi(-44+10*x,p),chi((-45+10*x)*pow(250,-1,p),p)) for x in (s,-s)]

assert branch(191,84)==[(1,-1),(-1,-1)]
assert pell(190,191**3)==(1,129*191**2)
assert pell(E,191)==pell(S,191)==(1,0) and S%191==89
assert branch(1439,621)==[(1,1),(1,1)]
assert pell(S*719,1439**2)==(1,1188614)
assert W(pell(E+S*205,1439**2)[1])%1439**2==276*1439
assert W(pell(E+S*1010400,1439**3)[1])%1439**3==757*1439**2
assert pell(S,719)==(1,0) and W(pell(E,719)[1])%719==408
print("complete numerical panel: 1599, singleton Wieferich 191 inactive; 1439 repair passes")

g=gcd(E,S)
N=S//g
assert g==gcd(2*E,S)==600836544 and N%2
factors={}
r=S
for p in range(2,17924):
    if not prime[p] or r%p: continue
    e=0
    while r%p==0:
        e+=1
        r//=p
    factors[p]=e
assert len(factors)==98 and r==1
small={j for j in range(1,129) if N%j==0}
powers={p**i for p,e in factors.items() for i in range(1,e+1) if N%p**i==0}
assert (len(small),len(powers),len(small|powers))==(43,95,110)

def full_norm(x):
    a,b=x
    return a*a-356*a*b+49284*b*b

def central(j):
    """C_(2k+1) recurrence using multiplication by the quadratic trace."""
    k=(j-1)//2
    u,v=1,0
    a,b=1,1
    for _ in range(1,k):
        u,v,a,b=a,b,-49284*b-u,a-356*b-v
    return (a,b) if k else (u,v)

def mul(x,y):
    a,b=x
    c,d=y
    return a*c-49284*b*d,a*d+b*c-356*b*d

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def exact_trace(j):
    a,b=(2,0),(0,1)
    for digit in bin(j)[2:]:
        u,v,w=sub(mul(a,a),(2,0)),sub(mul(a,b),(0,1)),sub(mul(b,b),(2,0))
        a,b=(u,v) if digit=="0" else (v,w)
    return a

assert full_norm((2,-1))==50000
rows=[]
for j in sorted(small|powers):
    C=central(j)
    R=full_norm(C)
    assert R>0 and mul((2,-1),mul(C,C))==sub((2,0),exact_trace(j))
    M=R
    while (q:=gcd(M,110*S))>1:
        M//=q
    x,z=pell(g*j,M)
    left=gcd(M,gcd(x-1,z))
    actual=gcd(left,W(pell(E,left)[1]))
    assert actual==1
    rows.append((j,R.bit_length(),left,actual))
assert sum(q>1 for _,_,q,_ in rows)==29 and max(b for _,b,_,_ in rows)==139692
assert sha256(repr(rows).encode()).hexdigest()=="36c1e2b19e210dc3d0762323ad3b8e81eb3f3c030984b6c18346aac488d77802"
assert next(q for j,_,q,_ in rows if j==103)==823
assert pell(S,823)==(1,0) and W(pell(E,823)[1])%823==283
assert W(pell(64,823**2)[1])%823**2==274*823
assert pell(128*103,823)==(1,0) and pell(128,823)!=(1,0)
p,d,r,j=5483,2741,1790,2741
n=E+S*r
L=j*gcd(S*d,2*n)
assert L==1646892967104 and pell(L,p*p)==(1,29262771)
assert pell(S*d,p)==(1,0) and pell(S,p)!=(1,0)
assert pell(2*n*j,p)==(1,0) and pell(2*n,p)!=(1,0)
assert full_norm(sub((2,0),exact_trace(j)))%p==0
assert W(pell(n,p*p)[1])%(p*p)==2806*p
print("all 110 projected orders, 29 pre-address gcds, 139692 bits; 823 and 5483 controls pass")

def val(n,p):
    assert n
    e=0
    while n%p==0:
        e+=1
        n//=p
    return e

a,b=1,0
for i in range(10):
    a,b=3*a+10*b,a+3*b
assert (a,b)==(39480499,5*2496966)
assert val(E,2)==val(S,2)==6
assert gcd(E,N)==99 and (val(E,3),val(E,5),val(E,11))==(2,0,1)

def order(n,p,j,qs):
    assert all(q>1 and all(q%d for d in range(2,isqrt(q)+1)) for q in qs)
    assert pell(n*j,p)==(1,0)
    for q in qs:
        assert j%q==0 and pell(n*(j//q),p)!=(1,0)
    x=j
    for q in qs:
        while x%q==0: x//=q
    assert x==1

p=967
order(1,p,968,(2,11))
order(2*E,p,11,(11,))
assert p%4==3 and S%p==35 and pell(S,p)==(1,0)
assert chi(250,p)==chi(-11,p)==-1 and W(pell(E,p)[1])%p==849

def dickson(j,x,m):
    # Use the companion matrix for D_(k+2)=x D_(k+1)-D_k.
    def mm(a,b):
        return tuple(sum(a[2*i+q]*b[2*q+k] for q in range(2))%m
                     for i in range(2) for k in range(2))
    A=(x%m,m-1,1,0)
    B=(1,0,0,1)
    while j:
        if j&1: B=mm(B,A)
        A=mm(A,A)
        j//=2
    return (B[2]*x+2*B[3])%m

def carry(n,p,j,qs,depth):
    order(2*n,p,j,qs)
    x=2*pell(2*n,p)[0]%p
    F=lambda a:a*a+356*a+49284
    assert F(x)%p==0 and dickson(j,x,p)==2
    assert all(dickson(j//q,x,p)!=2 for q in qs)
    m=p**depth
    # Newton on the trace at full precision, independent of digit-at-a-time lift.
    for _ in range(depth):
        x=(x-F(x)*pow(2*x+356,-1,m))%m
    assert F(x)%m==0
    return (2-dickson(j,x,m))%m

assert carry(64,823,103,(103,),4)==77519626721
p,t=20493839,146563283902348
assert all(p%i for i in range(2,isqrt(p)+1))
n,j=E+S*t,157*65267
order(S,p,j,(157,65267))
assert pell(S*j,p*p)==(1,328100255225978)
assert W(pell(n,p**3)[1])%p**3==13841146*p*p
v=carry(n,p,j,(157,65267),3)
assert v==20370391*p*p and val(v,p)==2
assert (2-dickson(j,2*pell(2*n,p*p)[0],p*p))%(p*p)==0
print("nonsplit j=11 at 967 inactive; native composite j=10246919 has b=h=1 and literal valuation 2")

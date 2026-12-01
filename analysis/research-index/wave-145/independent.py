"""Independent integers for the capacity, denominator and alternating weights."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt,prod
from pathlib import Path
from decimal import Decimal,localcontext

def primes_to(n):
    mark=bytearray(b'\x01')*(n+1)
    mark[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if mark[p]:
            mark[p*p::p]=b'\x00'*((n-p*p)//p+1)
    return [i for i,p in enumerate(mark) if p]
def factors(n,known):
    out={}
    for p in known:
        if p*p>n:
            break
        while n%p==0:
            out[p]=out.get(p,0)+1
            n//=p
    if n>1:
        assert n<=(known[-1]+1)**2
        assert all(n%p for p in known if p*p<=n)
        out[n]=1
    return out
known=primes_to(45000)
batch=prod(25**e-1 for e in range(1,1002,2))
union=set()
max_cofactor=0
for d in range(1,1002,2):
    n=gcd(9**d-1,batch)
    fac=factors(n,known)
    assert n==prod(p**e for p,e in fac.items())
    union.update(fac)
    tail=n
    for p in known:
        if p>10000 or p*p>tail:
            break
        if p in fac:
            tail//=p**fac[p]
    max_cofactor=max(max_cofactor,tail)
assert len(union)==246 and max_cofactor==1432940671
def cycle(a,p):
    r=1
    out=[]
    while True:
        out.append(r)
        r=r*a%p
        if r==1:
            return out
        if len(out)>1001:
            return None
E=0
Q=10**9
positive=0
pan=[]
for p in sorted(union):
    if p<7 or p%4!=3:
        continue
    a,b=cycle(9,p),cycle(25,p)
    if a is None or b is None:
        continue
    n=len(a)*len(b)
    bins=Counter((x+y)%p for x in a for y in b)
    h=max(bins.values())
    top=max(0,-(-(1003*h-n)*Q//n))
    E+=top
    positive+=bool(top)
    p2=p*p
    assert pow(3,p-1,p2)!=1 or pow(5,p-1,p2)!=1
    pan.append((p,len(a),len(b),h,top))
assert (len(pan),positive,E)==(192,97,831517184916)
margin=1003*Q-171*Q-E
m=(1003*Q-E-1)//Q
small=[p for p in known if 7<=p<=m and p%4==3]
assert (m,len(small),m-len(small),margin)==(171,20,151,482815084)
assert (m+1)*Q+E>=1003*Q
print('1694 independent factorization and exact capacity',len(union),max_cofactor,len(pan),positive,E,m,len(small),margin)

# Independent left-to-right modular Pell powering with frozen literal coefficients.
def get_literals(path,names):
    return {k.id:literal_eval(a.value)
            for a in parse(Path(path).read_text()).body if isinstance(a,Assign)
            for k in a.targets if isinstance(k,Name) and k.id in names}

def mod_pell(e,m):
    a,b=1,0
    for bit in bin(e)[2:]:
        a,b=(a*a+250*b*b)%m,2*a*b%m
        if bit=='1':
            a,b=(39480499*a+250*2496966*b)%m,(2496966*a+39480499*b)%m
    return a,b
v=get_literals('sources/1693/verify.py',{'R','M','K','T'})
R,M,K,T=[v[k] for k in ('R','M','K','T')]
ell=2*(R+M*K)
assert mod_pell(2*M*T,4259**2)==(1,0)
z=mod_pell(ell,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2==4259*4017

def conv(f,g):
    a=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            a[i+j]+=x*y
    return a

def rem(a,m):
    a=Fraction(a)
    return a.numerator*pow(a.denominator,-1,m)%m

def W(z):
    return 100*z**4+36*z*z+5

def direct(B,A,C,L,z,x,y,p):
    n=[x*x+y*y,2*(A*x+C*y),A*A+C*C]
    c=100*z*z+18
    adj=[11*n[0]+c,11*n[1]+200*B*z,11*n[2]+100*B*B]
    f=conv(n,adj)
    f[0]-=4
    assert f[4]==L*L
    t=Fraction(f[3],2*L)
    G=Fraction(f[2]-t*t,2*L)
    R=f[0]-G*G
    factor=-Fraction(25,11)*W(z)+Fraction(100*B*B,n[2])*(
           300*z*z+18-Fraction(200*B*z*n[1],n[2]))*(Fraction(n[0],22)+Fraction(c,484))
    assert rem(R-factor,p**4)==0
    assert pow(f[0]%p,(p-1)//2,p)==1
    return f[0]%p,rem(G,p),*(rem(R,p**h) for h in (2,3,4))

for B,z0,A,C,L,x0,y0,p,w in (
    (119,0,600,320,1734000,642651922246840,95232996819,7,5),
    (901,782,5130,2736,123745176,1509241678565230807268500577701466910,
     1448714210346302573535916870300023073,53,30)):
    assert mod_pell(2*M*T,p*p)==(1,0) and gcd(110*(A*A+C*C),p)==1
    z=mod_pell(ell,B*p**4)[1]
    assert z%B==z0 and W(z)%p==w
    x,y=A*((z-z0)//B)+x0,C*((z-z0)//B)+y0
    f,G,rr,*tail=direct(B,A,C,L,z,x,y,p)
    assert (f,G,rr%p)==((4,3,2) if p==7 else (29,7,33))
    print('1693 frozen side',p,W(z)%p,(f,G,rr,*tail))
for x,y,want in ((1070,1,(36,6,0,89888,6789353)),
                 (1220,171,(10,40,0,0,6103957)),
                 (15530,171,(10,40,0,0,0))):
    assert gcd(x,y)==1 and W(214)%53**2==0
    actual=direct(901,5130,2736,123745176,214,x,y,53)
    assert actual==want
    print('1693 off-orbit full residual controls',x,y,actual)

# Independently verify both adjoint weight recurrences in Q(sqrt(2)).
def plus(a,b):
    return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
    return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(t,a):
    return tuple(x*t for x in a)
def inv(a):
    n=a[0]*a[0]-2*a[1]*a[1]
    return (Fraction(a[0],n),-Fraction(a[1],n))
def power(a,k):
    return prod_q([a]*k) if k>=0 else prod_q([inv(a)]*(-k))
def prod_q(seq):
    out=(1,0)
    for a in seq:
        out=mul(out,a)
    return out
lam=(3,2)
for k in range(1,9):
    E=[mul(plus(power(lam,-j),scale(-1,power(lam,j-2*k))),
           inv(plus((1,0),scale(-1,power(lam,-2*k)))))
       for j in range(k+1)]
    O=[scale(Fraction(1,4),plus(a,b)) for a,b in zip(E,E[1:])]
    w=[x for a,b in zip(E,O) for x in (a,b)]
    assert E[0]==(1,0) and E[-1]==(0,0)
    for j in range(2,2*k):
        assert plus(w[j],w[j-2])==scale(4 if j%2==0 else 2,w[j-1])
    assert w[-2]==scale(4,w[-1])
with localcontext() as ctx:
    ctx.prec=40
    lo,hi=Decimal(8),Decimal(9)
    for _ in range(110):
        mid=(lo+hi)/2
        if mid-2/mid+1/mid**3<8:
            lo=mid
        else:
            hi=mid
    r=(lo+hi)/2
    L=3+2*Decimal(2).sqrt()
    theta=(r/L).ln()/(r*L).ln()
    assert Decimal('0.0894565')<theta<Decimal('0.0894566')
    print('1689 independent algebraic weight cancellation and theta',round(theta,12))

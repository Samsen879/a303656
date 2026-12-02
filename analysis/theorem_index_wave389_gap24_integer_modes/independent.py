"""Independent finite tests for gap-24 adverse pairs and integer modes."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, prod

SEED={73:(3,2,654,438),181:(11,8,2,2)}
NATIVE={73:{(1,1):-8,(1,-1):-7,(2,-1):-2},181:{(1,1):-5,(1,-1):-4,(2,-1):-8}}
D=1080

def root(g,s,t):
    n=6//g
    c=(-n*pow(t,-1,abs(s)))%abs(s)
    c+=abs(s)*(c%2)
    b=(n+t*c)//s
    assert s*b-t*c==n and b%2==c%2==0
    return g,s,t,c,b

def lift(alpha,delta):
    S,T,C,B=SEED[alpha]
    s,t=S+D*10003,T+D*(10003+delta)
    k,rem=divmod(6-s*B+t*C,D)
    assert rem==0 and gcd(s,t)==1
    w=-k*pow(t,-1,s)%s
    u=(k+t*w)//s
    assert s*u-t*w==k
    return 1,s,t,C+D*w,B+D*u

def invariants(row):
    g,s,t,c,b=row
    A=s*s+t*t
    n=6//g
    x=F(s*c+t*b,A)
    a=g*g*A+F(n*n,A)-12
    assert s*b-t*c==n and gcd(s,t)==1 and s%2==1 and (t|c|b)%2==0
    return A,x,a

def literal(row,k):
    g,s,t,c,b=row
    C,B=c+k*s,b+k*t
    m=g*g*(s*s+t*t)+C*C+B*B-12
    return m, (g*s-B)**2+(g*t+C)**2, (g*s+B)**2+(g*t-C)**2

def hit(row,k,Y):
    A,x,a=invariants(row)
    return a+A*(x+k)**2<=Y

def countrow(row,p):
    one,two=set(),set()
    for k in range(p):
        m,*_=literal(row,k)
        if m%p==0:one.add(k)
        if (m+24)%p==0:two.add(k)
    assert one.isdisjoint(two)
    return len(one|two)

def gates(row,alpha,d):
    Q=108*d
    seen=[]
    for k in range(Q):
        a,m,n=literal(row,k)
        assert (m,n)==(a,a+24)
        if a%216==alpha and m*n%d==0:
            seen.append(k)
            assert literal(row,k+Q)[0]%(216*d)==a%(216*d)
    return seen

def cuceil(n):
    a,b=0,2**((n.bit_length()+2)//3)
    while b-a>1:
        m=(a+b)//2
        if m**3>=n:b=m
        else:a=m
    return b

def turn(row,Y0,Y1):
    A,x,a=invariants(row)
    return max(F(0),(Y0-a)/A),max(F(0),(Y1-a)/A)

for alpha in SEED:
    for (xi,sgn),delta in NATIVE[alpha].items():
        row=lift(alpha,delta)
        A,x,a=invariants(row)
        assert literal(row,0)[0]%216==alpha and literal(row,0)[0]%5==1
        Z=F(100000*A,99855)
        c=cuceil(Z.__ceil__())
        X,H=c**3,c*c
        assert F(X,3)<=Z<=X and H/Z<=F(1,1000)
        assert all(F(706,1000)**2*Z<=w*w<=F(707,1000)**2*Z for w in row[1:3])
        left,right=turn(row,Z,Z+H)
        assert 0<left<right<F(1,144)
        w=min(x%1,(-x)%1)
        if (xi,sgn)==(1,1):assert w<F(1,6)
        if (xi,sgn)==(1,-1):assert w>F(1,3)
        if (xi,sgn)==(2,-1):assert F(1,6)<w<F(1,3)
        d=5 if sgn>0 else 1
        assert len(gates(row,alpha,d))>=1
        m0=literal(row,0)[0]
        assert not hit(row,0,m0-F(1,3)) and hit(row,0,m0)
        assert int(hit(row,0,m0))-int(hit(row,0,m0-H))==1
        assert int(hit(row,0,m0+H))-int(hit(row,0,m0))==0
        deltaY=F(1,3)
        assert turn(row,a,a+H)==(0,F(H,A))
        assert turn(row,a-H,a)==(0,0)
        assert turn(row,a-H+deltaY,a+deltaY)==(0,deltaY/A)
        assert turn(row,a-deltaY,a+H-deltaY)==(0,(H-deltaY)/A)
        assert turn(row,a+deltaY,a+H+deltaY)==(deltaY/A,(H+deltaY)/A)
        print("phase",alpha,"cosine case",xi,sgn,"adverse divisor",d,"actual start and two turns PASS")
    row=lift(alpha,NATIVE[alpha][(1,1)])
    DSET=(1,5,65,65*17)
    gset={d:gates(row,alpha,d) for d in DSET}
    for b,d,df in ((20,5,65),(108,1,65),(540,5,65),(260,65,65*17)):
        assert b//gcd(b,108)==d and (108*df)%b==0
        extra=[p for p in (5,13,17) if (df//d)%p==0]
        expected=prod(countrow(row,p) for p in extra)
        assert Counter(k%b for k in gset[df])=={z:n*expected for z,n in Counter(k%b for k in gset[d]).items()}
    assert countrow(row,5)=={73:4,181:2}[alpha]
    assert F(1)-F(2,15)*countrow(row,5)=={73:F(7,15),181:F(11,15)}[alpha]
    assert len(set(k%5 for k in gset[5]))<5

# Shared pivot and exceptional root strata, including nonunit residue
# at the base-216 modulus. Signed pivots are checked modulo 1.
samples=[root(g,s,t) for g in (1,3) for s,t in ((15,2),(-15,2),(3,20),(3,-20),(1,0),(1,2),(3,10))]
for row in samples:
    g,s,t,c,b=row
    A,x,_=invariants(row)
    n=6//g
    if abs(s)>=abs(t):
        q,u=abs(s),t
        Ai,delta= -n*(1 if s>0 else -1),F(n*t,s*A)
    else:
        q,u=abs(t),s
        Ai,delta=n*(1 if t>0 else -1),-F(n*s,t*A)
    for xi in (-2,-1,1,2):
        if q>1: assert (xi*(x-delta-F(Ai*pow(u,-1,q),q))).denominator==1
    for p in (5,13,17,29):
        z=A%p
        formula=4-2*(z==0)-((g*z-n)%p==0)-((g*z+n)%p==0)
        assert countrow(row,p)==formula
        # Bound the Fourier norm by separating the constant and every
        # individual indicator in each polynomial fibre.
        fibres=[sum((q*q+w*w-a0)%p==0 for w in range(p)) for a0 in (0,n*pow(g,-1,p)%p,-n*pow(g,-1,p)%p)]
        assert all(v<=2 for v in fibres)
        assert 4+2*fibres[0]+fibres[1]+fibres[2]<=12
print("signed pivots, q shared with split prime, local root-count and L1 majorant PASS")

# Exact polynomial reduction for root-of-unity sums by monic division.
def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def divide(a,b):
    a=a.copy()
    q=[0]*max(0,len(a)-len(b)+1)
    while a and len(a)>=len(b):
        v=a[-1]
        shift=len(a)-len(b)
        q[shift]=v
        for j,c in enumerate(b):a[j+shift]-=v*c
        trim(a)
    return q,a
@cache
def cyclo(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            a,r=divide(a,cyclo(d));assert not r
    return a

q,den=60,180
assert den%q==0 and F(7,den)*q%1
I=tuple(range(-29,28))
assert len(I)<q
units=[v for v in range(q) if gcd(v,q)==1]
for N in (-12,-6,6,12):
    a=[0]*den
    for u in I:
        if gcd(u,q)==1:a[(3*N*pow(u,-1,q)+7*u)%den]-=q
    for u,v,j in product(I,units,range(q)):
        a[(3*N*pow(v,-1,q)+3*j*(v-u)+7*u)%den]+=1
    assert not divide(trim(a),cyclo(den))[1]
assert gcd(12,q)==12 and gcd(den,q)==60
print("non-grid exact cyclotomic completion, q=60 and shared denominator 180, PASS")

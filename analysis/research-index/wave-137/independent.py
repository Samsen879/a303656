"""Wave 137 independent integer and Boolean replay."""
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

@cache
def cyclotomic(g, n):
    primes = []
    rem = n
    for p in range(2, isqrt(n) + 1):
        if rem % p == 0:
            primes.append(p)
            while rem % p == 0:
                rem //= p
    if rem > 1:
        primes.append(rem)
    positive, negative = [], []
    for select in product((0,1), repeat=len(primes)):
        divisor = prod(p for p, use in zip(primes,select) if use)
        term = 3**(g*(n//divisor))-1
        (negative if sum(select)%2 else positive).append(term)
    value, rem = divmod(prod(positive), prod(negative))
    assert rem == 0
    return value

def odd_part(a):
    return a // (a & -a)

def mult(g,h):
    a,b = g
    c,d = h
    return (a*c-b*d,a*d+b*c)

def conj(g):
    return g[0],-g[1]

def norm(g):
    return sum(x*x for x in g)

def gadd(g,h):
    return tuple(x+y for x,y in zip(g,h))

def scale(k,g):
    return tuple(k*x for x in g)

def valuation(r,p):
    assert r
    j=0
    while r%p==0:
        j+=1
        r//=p
    return j

from ast import Assign, Name, literal_eval, parse
from hashlib import sha256

from collections import Counter

b,a=3**46189,3**22610
A,B=(b*b-a)//2,(b*b+a)//2
H=25+b**4
labels=(20748,45220,13260,184756,15708,20020,12540)
panel=(73,1181,29,5501,53,956353,5301533)
inerts=(7,11,19,23,31,101399)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (*panel,*inerts,13,97))
assert all(p%4==3 for p in inerts)
old=(73,1181,29,53)
five=(73,1181,29,5501,53)
def blocks(base,ids):
    return prod(odd_part(cyclotomic(base,k)) for k in ids)

def literal(u,v,g):
    D=norm(g)
    s,r=divmod(A,u)
    t,q=divmod(B,v)
    assert gcd(*g)==1 and r==q==0
    rotated=mult((s,t),g)
    assert all(x%D==0 for x in rotated)
    twice=gadd(tuple(x//D for x in rotated),scale(-1,mult(g,(u,v))))
    assert all(x%2==0 for x in twice)
    Z=tuple(x//2 for x in twice)
    west,east=gadd(Z,scale(u,g)),gadd(Z,mult((0,v),g))
    far=gadd(west,mult((0,v),g))
    assert (norm(west)-norm(Z),norm(east)-norm(Z))==(A,B)
    U=b*b+2*norm(Z)
    n=25+U*U
    assert H<n<2*H and (U%3,U%64)==(2,27)
    assert norm(scale(2,mult(Z,far)))==n-H
    assert norm(scale(2,mult(west,east)))==n-25-a*a
    assert 2*D*U==s*s+t*t+D*D*(u*u+v*v)
    return U

def reads(U,p):
    return tuple((U*U-pow(3,c,p*p))%(p*p) for c in labels)

def good(U,p):
    row=panel.index(p)+1
    pattern=[sum(bool(row & j & bit) for bit in (1,2,4))%2 for j in range(1,8)]
    return all(x and valuation(x,p)==v for x,v in zip(reads(U,p),pattern))

def iced(U):
    return tuple(p for p in inerts if any(r%p==0 for r in reads(U,p)))

for idx,(um,us,h,vs,move,low) in enumerate((
    (2,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672),951,
     (432,816,912,2448,5168,139536),97,174009051),
    (8,(2,3,6,9,17,18,24,54,68,102,108,153,204,306,612,918,1224,3672),21945,
     (144,272,816,2448,5168,7344,15504,46512),17,2682968731),
)):
    u0=um*blocks(19,us)
    v0=3**h*blocks(1,vs)
    assert A%u0==B%v0==u0%7==0 and (B//v0)%move==0
    U=literal(u0//7,move*v0,(3,-2))
    assert U%2**32==low
    assert tuple(p for p in panel if good(U,p))==five
    assert iced(U)==((23,) if idx else ())
    if idx:
        assert reads(U,23)[2]==460 and valuation(U*U-3**labels[2],23)==1
    else:
        assert tuple(U%(p*p) for p in five)==(4965,183054,523,20243681,531)
    print('1661 literal targets',low,'split p^2',[(p,reads(U,p)) for p in panel],
          'inert p^2',[(p,reads(U,p)) for p in inerts])

u=2*blocks(17,(2,3,4,12,24,38,54,108,342,456,1368,2052,4104))
assert A%u==0
s=A//u
v=3**18508*blocks(1,(48,304,816,2448,2736,5168,7344,8208,15504,46512))
old_U=literal(u,v,(3,2))
assert old_U%2**32==608661275 and iced(old_U)==() and tuple(p for p in panel if good(old_U,p))==old
assert 4*u>b and 100*s>199*b and s%3==0 and u%3
cap=Fraction(1417,1000)
assert 2*b**4+25<(cap*b*b)**2
assert Fraction(1,2)+Fraction(30,32)>cap
assert Fraction(1,2)+Fraction(199,100)**2/2>cap
assert Fraction(1,4)/Fraction(55,1000)**2 > 2*29*cap
assert 5*Fraction(753,1000)**2>2*cap
assert Fraction(1,4)/Fraction(59,1000)**2 > 2*25*cap
assert 13*Fraction(467,1000)**2>2*cap
directions=sorted({r*r+j*j for r,j in product(range(6),repeat=2)
                   if gcd(r,j)==1 and (r*r+j*j)%2 and 5<=r*r+j*j<=29})
assert directions==[5,13,17,25,29]
assert [D for D in directions if D%3==1]==[13,25]
assert (1-Fraction(1,3**8-1))**16>Fraction(99,100)
def offsets(lo,hi,v2):
    return [k for k in range(-8,9)
            if Fraction(99,100)*Fraction(3)**k/2**v2<hi
            and Fraction(100,99)*Fraction(3)**k/2**v2>lo]
assert sorted(set(offsets(Fraction(55,1000),Fraction(753,1000),0)+
                  offsets(Fraction(55,1000),Fraction(753,1000),1)))==[-2,-1,0]
for k in (-2,-1,0):
    assert (46189+k)%8 not in (0,22610%8)
assert offsets(Fraction(59,1000),Fraction(467,1000),0)==[-2,-1]
assert offsets(Fraction(59,1000),Fraction(467,1000),1)==[-1]
ids=[16*k for k in range(1,8722) if 8721%k==0]
fs=[cyclotomic(1,k) for k in ids]
twos=[valuation(z,2) for z in fs]
odd=[odd_part(z) for z in fs]
deg=[sum(gcd(i,k)==1 for i in range(1,k+1)) for k in ids]
assert prod(odd)*3**22610==B and sum(twos)==1 and all(k%8==0 for k in deg)
for p in old:
    row=panel.index(p)+1
    assert any((row&j).bit_count()%2 and pow(3,c,p)==1 for j,c in enumerate(labels,1))
for D,expected in ((13,[11748,1476,2,1,0]),(25,[11748,1564,0,0,0])):
    mod=2*D*prod(p*p for p in five)
    reduced=[z%mod for z in odd]
    X=(s*s+D*D*u*u)%mod
    counts=[0]*5
    for mask in range(1<<16):
        ins=[i for i in range(16) if mask&(1<<i)]
        outs=[i for i in range(16) if not mask&(1<<i)]
        degree=sum(deg[i] for i in ins)
        for off in ((-1,) if any(twos[i] for i in ins) else (-2,-1)):
            h=46189+off-degree
            if not 0<=h<=22610:
                continue
            assert 0<h<22610
            counts[0]+=1
            f=pow(3,h,mod)*prod(reduced[i] for i in ins)%mod
            g=pow(3,22610-h,mod)*prod(reduced[i] for i in outs)%mod
            sig=(X+g*g+D*D*f*f)%mod
            if sig%(2*D):
                continue
            counts[1]+=1
            U=sig//(2*D)
            if any((U*U-1)%p for p in old):
                continue
            counts[2]+=1
            if not all(good(U,p) for p in old):
                continue
            counts[3]+=1
            full_v=3**h*prod(odd[i] for i in ins)
            assert D==13 and full_v==v
            counts[4]+=good(U,5501)
    assert counts==expected
    print('1661 independent fixed-u',D,counts)

# Independent real-window moment replay via the exact Boolean valuation rule.
Y=65537
def primes_to(n):
    vals=bytearray(b'\x01')*(n+1)
    vals[:2]=b'\x00\x00'
    for k in range(2,isqrt(n)+1):
        if vals[k]:
            vals[k*k::k]=b'\x00'*((n-k*k)//k+1)
    return [k for k,val in enumerate(vals) if val]
actual=bytearray(b'\x01')*(Y+1)
for p in primes_to(Y):
    if p%4==3:
        for m in range(p,Y+1,p):
            if valuation(m,p)%2:
                actual[m]=0
def powers(p):
    v=1
    while v<Y:
        yield v
        v*=p
wants={
    (3,5,71):(122903525680147,8777384890449,8777384890449),
    (3,5,179):(120745686675163,8691657621345,8691657621345),
    (3,5,29):(159148250894823,10807085513305,10051148200361),
    (7,13,71):(6068973995397,1876957987253,1876957987253),
    (7,13,179):(5983072028017,1868367790515,1868367790515)}
for (a,b,r),wanted in wants.items():
    tags=Counter(x+y for x,y in product(powers(a),powers(b)) if x+y<=Y)
    count={}
    for value,weight in tags.items():
        w=min(Y,2*(Y-value))
        for m in range(1,Y-value+1):
            n=m+value
            if 2*n>Y and n%216==r and actual[m]:
                total,eq,di=count.get(n,(0,0,0))
                count[n]=(total+weight*w,eq+(weight*w)**2,di+weight*w*w)
    totals=tuple(sum((s*s,e,d)[i] for s,e,d in count.values()) for i in range(3))
    assert totals==wanted
    print('1660 Boolean moment',a,b,r,totals)
q={j*j%11 for j in range(1,11)}
N=[sum((x+y)%11==t for x,y in product(q,repeat=2)) for t in range(11)]
assert sum((Fraction(1,11)-Fraction(z,25))**2 for z in N)/11==Fraction(18,15125)

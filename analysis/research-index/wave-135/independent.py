"""Wave 135 independent enumeration and coefficient controls."""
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

b,a=3**46189,3**22610
A,B=(b*b-a)//2,(b*b+a)//2
H=25+b**4
labels=(20748,45220,13260,184756,15708,20020,12540)
primes=(73,1181,29,5501,53,956353,5301533)
inerts=(7,11,19,23,31,101399)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (*primes,*inerts,13))
assert all(p%4==3 for p in inerts)
minus=(2,3,4,12,24,38,54,108,342,456,1368,2052,4104)
u=2*prod(odd_part(cyclotomic(17,d)) for d in minus)
assert A%u==0
s=A//u
plus=tuple(16*k for k in range(1,8722) if 8721%k==0)
blocks=[cyclotomic(1,d) for d in plus]
odd_blocks=[odd_part(v) for v in blocks]
degrees=[sum(gcd(i,d)==1 for i in range(1,d+1)) for d in plus]
parity=[valuation(v,2) for v in blocks]
assert len(plus)==16 and sum(parity)==1 and all(d%8==0 for d in degrees)
assert prod(odd_blocks)*3**22610==B

norm_cap=Fraction(1417,1000)
assert 2*b**4+25 < (norm_cap*b*b)**2
assert Fraction(1,4)/Fraction(8,100)**2>26*norm_cap
assert 169*Fraction(47,100)**2>26*norm_cap
assert (1-Fraction(1,3**8-1))**16>Fraction(99,100)
for oddness,allowed in ((0,[-2,-1]),(1,[-1])):
    assert [r for r in range(-10,11)
            if Fraction(99,100)*Fraction(3)**r/2**oddness < Fraction(47,100)
            and Fraction(100,99)*Fraction(3)**r/2**oddness > Fraction(8,100)]==allowed

# Shallow signature only, then reconstruct all seven actual divisor pairs
# and compute each deeper residue from its exact integer coordinates.
ports=(73,1181,53)
mod=13*prod(ports)
X=(s*s+169*u*u)%mod
short=[]
envelope=0
for mask in range(1<<len(plus)):
    selected=[i for i in range(16) if mask & (1<<i)]
    complement=[i for i in range(16) if not mask & (1<<i)]
    deg=sum(degrees[i] for i in selected)
    twos=sum(parity[i] for i in selected)
    for offset in ((-1,) if twos else (-2,-1)):
        h=46189+offset-deg
        if not 0<=h<=22610:
            continue
        assert 0<h<22610
        envelope+=1
        v=pow(3,h,mod)*prod(odd_blocks[i]%mod for i in selected)%mod
        t=pow(3,22610-h,mod)*prod(odd_blocks[i]%mod for i in complement)%mod
        total=(X+t*t+169*v*v)%mod
        if total%13==0 and all(total%p in (26%p,-26%p) for p in ports):
            short.append((h,selected))

def reads(U,p):
    return tuple((U*U-pow(3,c,p*p))%(p*p) for c in labels)

def good(U,p):
    row=primes.index(p)+1
    pattern=[sum(bool(row & j & z) for z in (1,2,4))%2 for j in range(1,8)]
    return all(x and valuation(x,p)==v for x,v in zip(reads(U,p),pattern))

for p in ports:
    assert any((primes.index(p)+1 & j).bit_count()%2 and pow(3,c,p)==1
               for j,c in enumerate(labels,1))
counts=[envelope,len(short),0,0,0,0]
winner=None
negative=False
for h,selected in short:
    v=3**h*prod(odd_blocks[i] for i in selected)
    t,rest=divmod(B,v)
    assert not rest
    pair=mult((s,t),(3,2))
    assert all(x%13==0 for x in pair)
    twice=gadd(tuple(x//13 for x in pair),scale(-1,mult((3,2),(u,v))))
    assert all(x%2==0 for x in twice)
    z=tuple(x//2 for x in twice)
    left,right=gadd(z,(3*u,2*u)),gadd(z,(-2*v,3*v))
    far=gadd(left,(-2*v,3*v))
    assert (norm(left)-norm(z),norm(right)-norm(z))==(A,B)
    U=b*b+2*norm(z)
    n=25+U*U
    assert H<n<2*H
    assert norm(scale(2,mult(z,far)))==n-H
    assert norm(scale(2,mult(left,right)))==n-25-a*a
    signature=tuple(p for p in primes if good(U,p))
    low=U%2**32
    if low==4242056219:
        assert tuple(p for p in ports if p not in signature)==(53,)
        assert reads(U,53)[0]==0
        negative=True
    if all(p in signature for p in ports):
        counts[2]+=1
        if (U%3,U%64)==(2,27):
            counts[3]+=1
            if all(r%p for p in inerts for r in reads(U,p)):
                counts[4]+=1
                if 29 in signature:
                    counts[5]+=1
                    assert signature==(73,1181,29,53)
                    assert low==608661275
                    assert tuple(U%(p*p) for p in signature)==(1607,1328626,88,953)
                    winner=(h,tuple(plus[i] for i in selected))
                    for p in primes:
                        print('1654',p,reads(U,p))
    print('shortlisted',h,tuple(plus[i] for i in selected),low,signature)
assert counts==[11748,7,5,5,2,1] and negative
assert winner==(18508,(48,304,816,2448,2736,5168,7344,8208,15504,46512))
print('1654 counts',counts,'53 negative',negative)

# Read literal data only, with an implementation independent of the pinned script.
def coeffs(path):
    return {target.id:literal_eval(row.value)
            for row in parse(Path(path).read_text()).body if isinstance(row,Assign)
            for target in row.targets if isinstance(target,Name) and target.id in 'UVWZ'
            and len(target.id)==1}

fixed=coeffs('sources/1651/check.py')
assert fixed==coeffs('sources/1642/verify.py')
U,V,W,Z=(fixed[c] for c in 'UVWZ')
J=[0]*7
for vec,shift in ((U,0),(V,0),(W,1),(Z,1)):
    for i,x in enumerate(vec):
        for j,y in enumerate(vec):
            J[i+j+shift]+=x*y
assert sha256(','.join(map(str,J)).encode()).hexdigest()=='49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a'
K=isqrt(J[-1])
assert K*K==J[-1]
t=5**10
G0=3**540-3**113+7986363
N=t**27-t**20+G0
der=t**19*(27*t**7-20)
C,rest=divmod(N,441*39929)
assert rest==0 and C.bit_length()==832 and gcd(N,der)==1
assert gcd(C,2*3*5*7*39929*J[0]*K)==1
assert gcd(U[0],V[0])==2*21**8 and gcd(U[3],V[3])==4*863
assert 39929==100**2+173**2 and gcd(100,173)==1
for p in (3,7):
    sqs={i*i%p for i in range(1,p)}
    assert valuation(N,p)==2 and (N//p**2)%p in sqs
    assert der%p and K%p
    assert der*(U[2]**2+V[2]**2)%p in sqs
    assert all(f[0]%p**8==f[1]%p**5==0 for f in (U,V))
    assert (J[0]//p**16)%p in sqs
    assert all(c%p**4==0 for f in (W,Z) for c in f)
    assert ((W[0]**2+Z[0]**2)//p**8)%p in sqs
p=863
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert N%p and valuation(K,p)==1
assert J[5]%p==(W[2]**2+Z[2]**2)%p!=0
assert (49+5*7+7**3)//7%7==5 not in {i*i%7 for i in range(7)}
critical=27**27*G0**7-20**20*7**7
assert gcd(C,G0*critical)==1
print('1651 matched J, checked 3/7/863 coefficients, checked normalized Picard repair gcd = 1')

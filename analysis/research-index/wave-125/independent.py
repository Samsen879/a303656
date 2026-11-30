"""Independent exact checks. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path

primes=(5,13,17,41)
M=prod(primes)
T=10**18
rho=F(9333,10000)

def order(base,p):
    return next(i for i in range(1,p) if pow(base,i,p)==1)

assert lcm(*(order(3,p) for p in primes))==48
assert lcm(*(order(5,p) for p in primes if p!=5))==80

# Apply the four independent target-axis kernel matrices I+all-ones
# to the initial multiplicity tensor. This differs from subset histograms.
strides=tuple(prod(primes[i+1:]) for i in range(4))
def label_tensor(a,b):
    entries=[0]*M
    for c in range(a,48,6):
        for d in range(b,80,10):
            coords=[pow(3,c,p)+(0 if p==5 else pow(5,d,p)) for p in primes]
            entries[sum((x%p)*k for x,p,k in zip(coords,primes,strides))]+=1
    assert sum(entries)==64
    for p,k in zip(primes,strides):
        for first in range(0,M,p*k):
            for off in range(first,first+k):
                group=range(off,off+p*k,k)
                total=sum(entries[i] for i in group)
                for i in group:
                    entries[i]+=total
    return entries

def ceil(x):
    return -(-x.numerator//x.denominator)

def inv_kernel(p):
    mult=Counter(a*b%p for a in range(p) for b in range(p))
    cp=F(p-1,p)
    return sum((cp*F(p,n))**2 for n in mult.values())/p

euler=prod(1-F(3,4*p) for p in primes)
exact=prod(inv_kernel(p) for p in primes)
for parity,tick in ((0,6757534329525069559),(1,6737761096566205474)):
    floor=[10**6]*M
    maxima=[]
    for a,b in product(range(parity,6,2),range(10)):
        entries=label_tensor(a,b)
        floor=[min(x,y) for x,y in zip(floor,entries)]
        hist=Counter(entries)
        maxima.append(sum(ceil(F(T*n,v*v)) for v,n in hist.items()))
    assert max(maxima)==tick
    inv=F(tick*64**2,T*M)
    assert inv<rho**3*euler and inv<F(938,1000)**3*exact
    hist=Counter(floor)
    assert hist=={64:1599,67:12792,68:12792,96:1066,100:4264,101:12792}
    ratio=sum(F(64*n,v*M) for v,n in hist.items())
    assert ratio==F(605463451,733373625)
    assert ratio**2<F(881,1000)**3
    print("1596 parity",parity,"tick",tick,"floor ratio",ratio)

rows=loads(Path("sources/1596/slice-totals.json").read_text())
assert [(r["slice"],r["addresses"]) for r in rows]==[(i,3220063) for i in range(216)]
v=[int(r["score"]) for r in rows]
assert sum(v)==155940044968311763172 and max(v)==730590323972772871
w,n=17*2**361,366
assert w<2**n
logQ=2*w*w
assert logQ > max(2*2**513,10*2**257,512)
assert 16*40000+F(8,5)*(w+w*(w+1)//2)<logQ
Qlo=2**512
bounds=(F(10**30,Qlo**3),F(30240*518,2**512),F(2*(18480+6768+138),Qlo**2),
        F(2*59904,Qlo**2),F(120,Qlo**2),F(33,Qlo**5))
assert max(bounds)<F(1,2**403) and sum(bounds)<F(1,2**400)
eps=F(1,T)
assert F(1,2*Qlo**7)<eps and F(108,Qlo**8)<eps
B=217*F(1188,5)**2
rhs=(27*B*144*(F(315*(n+6),w)+F(1,2**400)))**8*w**5
lo,hi=0,T
while hi-lo>1:
    mid=(lo+hi)//2
    if F(mid,T)**24>=rhs:
        hi=mid
    else:
        lo=mid
assert hi==3244338169
den=3220063*10**15
cap=[F(x,den)+eps+F(hi,T)*(rho if r%2 else 1) for r,x in enumerate(v)]
assert [r for r,x in enumerate(cap) if x==max(cap)]==[71,179]
assert tuple(ceil(x*T) for x in (max(cap[::2]),max(cap[1::2]),sum(cap)/216+eps))==(
    225005090738971,226889993808493,224205163438672)
print("1596 six raw bounds and every directed slice cap passed")

# Actual-window check via the divisor formula for signed ordered two squares.
def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            yield i
            if i*i!=n:
                yield n//i
def gaussian(n):
    if n<=0:
        return int(n==0)
    return 4*sum((1 if d%4==1 else -1) for d in divisors(n) if d%2)
def bit(n):
    return prod(1+F(1,p) if n%p==0 else 1-F(1,p*(p-1)) for p in (11,19))
X=F(65537,2)
r,q=71,216
window=[r+q*j for j in range((X-r)//q+1,(2*X-r)//q+1)]
labels=[3**c+5**d for c,d in product(range(11),range(7)) if 3**c+5**d<=2*X]
raw=[sum(gaussian(n-s) for s in labels) for n in window]
assert (len(window),len(labels),sum(raw))==(152,76,28600)
assert sum(y*bit(n) for y,n in zip(raw,window))==F(17955980,627)
assert sum(bit(n)-1 for n in window)/len(window)==F(739,5718240)
assert prod(1+F(1,p*p*(p-1)) for p in (11,19))-1==F(7709,7862580)
assert F(110,109)*F(1,10)==F(11,109)
print("1598 actual counts from divisor formula, bit mean and weighted sum")

# #1594 independent one-step lift and degree-16 linear-rank elimination.
def multiply(a,b,n=34):
    ret=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<n:
                ret[i+j]+=x*y
    return ret
def bit_mask(xs):
    return sum((x%2)<<i for i,x in enumerate(xs))
t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
p=[1,0,3,2,2,0,2,3,1,0,3,1,3,2,2,1,0]
q=[3,0,3,2,2,0,2,3,1,2,1,3,3,2,0,0,1]
d=[int(i in {2,12,15}) for i in range(17)]
j=[2,0,0,0,1,1,0]

def residual(p,q,d,j):
    return [a+b-c-e for a,b,c,e in zip(multiply(p,p),multiply(q,q),
                                       multiply([t,-1],multiply(d,d)),multiply(j,G))]
def reduce_columns(columns):
    basis={}
    for i,c in enumerate(columns):
        mask=1<<i
        while c:
            pivot=(c&-c).bit_length()-1
            if pivot not in basis:
                basis[pivot]=(c,mask)
                break
            w,v=basis[pivot]
            c,mask=c^w,mask^v
    return basis

columns=[a<<i for a in (bit_mask(p),bit_mask(q),bit_mask(multiply([1,1],d)))
         for i in range(17)] + [bit_mask(G)<<i for i in range(7)]
basis=reduce_columns(columns)
assert len(basis)==34 and all(x%8==0 for x in residual(p,q,d,j))
wanted=bit_mask(x//8 for x in residual(p,q,d,j))
solution=0
while wanted:
    pivot=(wanted&-wanted).bit_length()-1
    a,b=basis[pivot]
    wanted,solution=wanted^a,solution^b
for i,arr in enumerate((p,q,d,j)):
    for k in range(len(arr)):
        if solution>>(17*i+k)&1:
            arr[k]+=8 if i==3 else 4
assert all(x%16==0 for x in residual(p,q,d,j))
print("1594 independent full rank 34 and explicit lift mod 16")

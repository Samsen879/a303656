"""Reconstruct the native controls with independent exact arithmetic."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt, lcm, prod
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

b,a=3**46189,3**22610
A,B=(b*b-a)//2,(b*b+a)//2
H=25+b**4
C=(20748,45220,13260,184756,15708,20020,12540)
markers=(73,1181,29,5501,53,956353,5301533)
inert=(7,11,19,23,31,101399)
assert all(p%4==3 and all(p%d for d in range(2,isqrt(p)+1)) for p in inert)

def factors(us,h,vs):
    u=2*prod(odd_part(cyclotomic(323,d)) for d in us)
    v=3**h*prod(odd_part(cyclotomic(1,d)) for d in vs)
    assert A%u==B%v==0
    return u,A//u,v,B//v

controls=[
    ((2,3,6,8,9,18,24,54,72,216),1356,(912,2448,5168,139536),2,3983127259,{1181:591682,53:1114}),
    ((2,3,8,12,27,54,72,216),428,(48,144,2448,2736,8208,139536),-2,2750686779,{1181:61411,29:726,53:743}),
]
for idx,(us,h,vs,i,low,wanted) in enumerate(controls):
    u,s,v,t=factors(us,h,vs)
    g=(3,i)
    d=norm(g)
    quot=mult((s,t),g)
    assert gcd(*g)==1 and d==13 and all(j%d==0 for j in quot)
    twice=gadd(tuple(j//d for j in quot),scale(-1,mult(g,(u,v))))
    assert all(j%2==0 for j in twice)
    z=tuple(j//2 for j in twice)
    west,east=gadd(z,scale(u,g)),gadd(z,mult(g,(0,v)))
    far=gadd(west,mult(g,(0,v)))
    assert (norm(west)-norm(z),norm(east)-norm(z))==(A,B)
    U=b*b+2*norm(z)
    n=25+U*U
    assert H<n<2*H and U%3==2 and U%2**32==low and U%64==(27,59)[idx]
    for label,g0,g1 in ((H,z,far),(25+a*a,west,east)):
        assert norm(scale(2,mult(g0,g1)))==n-label
    good={}
    for row,p in enumerate(markers,1):
        reads=[(U*U-pow(3,e,p*p))%(p*p) for e in C]
        # Count common binary places independently of the pinned bit-count test.
        pattern=[sum(bool(row & j & v) for v in (1,2,4))%2 for j in range(1,8)]
        if all(r and valuation(r,p)==v for r,v in zip(reads,pattern)):
            good[p]=U%(p*p)
    assert good==wanted
    panel={p:[(U*U-pow(3,e,p*p))%(p*p) for e in C] for p in inert}
    assert {p for p,rs in panel.items() if any(r%p==0 for r in rs)}==({7} if idx else set())
    if idx:
        assert [valuation(r,7) for r in panel[7]]==[1,0,1,0,1,0,1]
    print('1644',low,'complete split rows',good,'inert residues mod p^2',panel)

u,s,v,t=factors((2,12,36,54,108,216),19533,(816,2448,5168,7344,8208,15504,46512))
assert tuple(r%73 for r in (u,s,v,t))==(0,66,24,46) and pow(3,C[0],73)==1
squares={x*x%73 for x in range(73)}
against=[(1-(x*x+y*y)*(z*z+w*w))%73
         for (x,z),(y,w) in product(((u,s),(s,u)),((v,t),(t,v)))]
assert against==[20,42,42,20] and squares.isdisjoint(against)
z=((s-u)//2,(t-v)//2)
west,east=gadd(z,(u,0)),gadd(z,(0,v))
far=gadd(west,(0,v))
U=b*b+2*norm(z)
n=25+U*U
assert U%2**32==555120443 and U%53**2==1 and H<n<2*H
assert all(norm(scale(2,mult(g,h)))==n-label for label,g,h in ((H,z,far),(25+a*a,west,east)))
print('1644 old axis fixture and all swaps at 73',U%2**32,against)

# The max-of-orientations depth formula on mixed and unmixed Gaussian factors.
def gaussian_valuation(z,pi):
    k=0
    p=norm(pi)
    while True:
        product_=mult(z,conj(pi))
        if any(x%p for x in product_):
            return k
        z=tuple(x//p for x in product_)
        k+=1

for s,t in product(range(1,40),repeat=2):
    for pi in ((2,1),(3,2)):
        p=norm(pi)
        depths=(gaussian_valuation((s,t),pi),gaussian_valuation((s,t),conj(pi)))
        assert max(depths)==valuation(s*s+t*t,p)-valuation(gcd(s,t),p)

# Recover exact index lengths, old address and integer height clipping.
p,a=11,2
def order(g,m):
    return next(j for j in range(1,m) if pow(g,j,m)==1)
M=lcm(*(order(3,m) for m in (16,49,121)))
N=lcm(*(order(5,m) for m in (16,27,49,121)))
assert (M,N)==(420,13860)
nx,ny=55,52
xend,yend=3**(6+M*(nx-1)),5**(6+N*(ny-1))
corner=xend+yend
old=16*27*49
delta=next(r for r in range(p**a,p**a*old,p**a) if r%old==old-1)
n=corner-delta
T=Fraction(2*corner-1,2)
assert Fraction(T,2)<n<=T and max(xend//3**M+yend,xend+yend//5**N)<n
assert valuation(3**M-1,p)==valuation(5**N-1,p)==a
mod=p**8*old
xs=[pow(3,6+M*i,mod) for i in range(nx)]
ys=[pow(5,6+N*j,mod) for j in range(ny)]
dists=Counter()
full=Counter()
for i,j in product(range(nx),range(ny)):
    residual=(n-xs[i]-ys[j])%mod
    assert residual%old==1 and residual%p**8!=0
    vp=valuation(residual,p)
    full[vp]+=1
    if (i,j)!=(nx-1,ny-1):
        dists[vp]+=1
assert sum(dists.values())==2859
assert (sum(v for k,v in full.items() if k>=3),sum(v for k,v in full.items() if k>=4))==(260,23)
assert sum(v for k,v in dists.items() if k%2==0)==2620
assert Fraction(2620)-Fraction(11,12)*2859==Fraction(-3,4)
print('1645 literal outer and clipped depths',sorted(full.items()),sorted(dists.items()))

# Independent native graph check at one and two extra depths. Offset the
# remainder rectangle to check that the identity does not use a zero anchor.
for extra in (1,2):
    m=p**extra
    law=p**(a+extra)
    line={pow(3,6+M*i,law):i for i in range(m)}
    perm=[line[(n-pow(5,6+N*j,law))%law] for j in range(m)]
    assert len(set(perm))==m
    for L1,L2 in ((1,1),(55,52),(122,253),(30,1)):
        r1,r2=L1%m,L2%m
        direct=sum(sum(i%m==perm[j%m] for i in range(3,3+L1)) for j in range(7,7+L2))
        tail=sum(sum(i%m==perm[j%m] for i in range(3,3+r1)) for j in range(7,7+r2))
        assert direct==(L1*L2-r1*r2)//m+tail
        assert abs(Fraction(direct)-Fraction(L1*L2,m))<=min(r1,r2)

historical=next(Path('sources/57').glob('*.md')).read_text()
assert '7223782641/273683830455' in historical and 'coincides with the collision at 97' in historical
ps=(17,97,193)
collisions=[set() for _ in ps]
for phase in product(range(2),range(8),range(2),range(8)):
    i,j,k,l=phase
    for p,hit in zip(ps,collisions):
        shift=(pow(3,50+120*k,p)+pow(5,50+120*l,p)
               -pow(3,26+120*i,p)-pow(5,50+120*j,p))%p
        if not shift:
            hit.add(phase)
assert collisions[2]<collisions[1]<collisions[0]
assert [len(hit) for hit in collisions]==[96,32,16]
q=6481
factor=Fraction(q**3,(q+1)**2*(q-1))
assert 3**50-3**26==3**26*2**5*5*7*13*41*73*q
lower=factor*Fraction(192,193)
assert lower==Fraction(272223782641,273683830455)
print('57 historical errata: lower endpoint',lower,'strict nesting sizes',[len(hit) for hit in collisions])

fence=chr(96)*3
embedded=historical.split(fence+'python'+chr(10),1)[1].split(fence,1)[0]
last_line='assert U*Q(192, 193) == Q(7223782641, 273683830455)'
assert embedded.rstrip().endswith(last_line)
exec(compile(embedded.rstrip().removesuffix(last_line), '<pinned #57 excerpt>', 'exec'), {})
print('57 embedded assertions independently rerun through the historical final typo')

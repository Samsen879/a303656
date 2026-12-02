"""Independent finite controls for two-clock layers, transport and endpoint reserves."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from struct import pack

LIMIT=35801
primes=bytearray(b"\1")*(LIMIT+1)
primes[:2]=b"\0\0"
for p in range(2,isqrt(LIMIT)+1):
    if primes[p]:
        primes[p*p::p]=bytes((LIMIT-p*p)//p+1)

def reduced_order(base, p):
    candidate=p-1
    n=p-1
    for d in range(2,isqrt(p-1)+1):
        if n%d: continue
        while n%d==0: n//=d
        while candidate%d==0 and pow(base,candidate//d,p)==1:
            candidate//=d
    if n>1:
        while candidate%n==0 and pow(base,candidate//n,p)==1:
            candidate//=n
    assert pow(base,candidate,p)==1
    return candidate

def cycle(base, m):
    seen={}
    x=1%m
    while x not in seen:
        seen[x]=len(seen)
        x=x*base%m
    return tuple(y for y,i in seen.items() if i>=seen[x])

def collision(m):
    labels=Counter((a+b)%m for a,b in product(cycle(3,m),cycle(5,m)))
    return F(sum(v*v for v in labels.values()),sum(labels.values())**2)

def clocks(p,m):
    a,b=reduced_order(3,p),reduced_order(5,p)
    k3,k5=len(cycle(3,m)),len(cycle(5,m))
    while m%5==0:
        m//=5
    assert k5==len(cycle(5,m))
    return k3//gcd(a,k3),k5//gcd(b,k5)

assert clocks(19,13)==(1,4)
assert collision(19*13)==F(41,5832)<collision(19)/4==F(77,5832)
assert clocks(19,25)[1]==1 and collision(19*25)==F(41,14580)
for p,m,v in ((7,25,2),(11,13,2),(19,25,2),(19,13*5,2),
              (23,13*25,1),(43,17*5,1),(59,11*25,1)):
    assert gcd(p,m)==1 and collision(p**v*m)<=collision(p)/max(clocks(p,m))
print("native same-collision controls",collision(19*13),collision(19*25))

M=5040
rows=[]
for r in range(5,1201,4):
    if primes[r]:
        rows.append((r,gcd(M,reduced_order(3,r)),
                     gcd(M,reduced_order(5,r)) if r!=5 else 1))
assert len(rows)==95
P0=2*prod(p for p in range(3,LIMIT+1,4) if primes[p])
assert (P0*prod(r for r,a,b in rows)).bit_length()==26619
E0=F(7453457874,10**9)
assert F(37,5)<E0<3*prod(F(p,p-1) for p in range(7,LIMIT+1,4) if primes[p])

def by_residue(h):
    return tuple(max(a//gcd(a,h-1),b//gcd(b,h-1)) for _,a,b in rows)

profiles=Counter()
digest=sha256()
for h in range(1,M):
    if gcd(h,M)!=1:
        continue
    th=by_residue(h)
    profiles[th]+=1
    digest.update(pack(">H",h)+b"".join(pack(">H",n) for n in th))
assert sum(profiles.values())==1152
mx=max(map(max,profiles))
assert mx==252
assert by_residue(5039)[[r for r,_,_ in rows].index(1009)]==252
denom=[F(r-1,r) for r,_,_ in rows]
# Independently verify the exact superlevel identity across every active layer.
layers=set()
for n in range(1,257):
    weights=Counter()
    for row,count in profiles.items():
        w=prod(w for w,t in zip(denom,row) if n<t)
        weights[w]+=count
    assert sum(weights.values())==1152
    if n>=252:
        assert weights=={F(1):1152}
    levels=sorted(weights.items(),reverse=True)
    seen,integ=0,0
    for i,(w,count) in enumerate(levels):
        seen+=count
        nxt=levels[i+1][0] if i+1<len(levels) else 0
        integ+=seen*(w-nxt)
        layers.add(seen)
    assert integ==sum(w*c for w,c in levels)
print("marked primes",len(rows),"classes",1152,"distinct profiles",len(profiles),
      "max threshold",mx,"superlevel sizes",len(layers),"threshold SHA-256",digest.hexdigest())

def logbox(x):
    y=F(x)
    e=y.numerator.bit_length()-y.denominator.bit_length()
    if y<2**e:
        e-=1
    def atanh(z):
        t=(z-1)/(z+1)
        val=2*sum(t**i/i for i in range(1,121,2))
        return val,val+2*t**121/(121*(1-t*t))
    a,b=atanh(y/F(2)**e)
    l,v=atanh(F(2))
    return a+e*l,b+e*v

H3,H5=17500**2,12500**2
K=F(167,500)*H3**2+F(49,100)*H5**2
l2,u2=logbox(2)
assert (F(11,10)-logbox(3)[1])*H3>1+27000*u2
assert logbox(3)[0]-u2/H3>F(2197,2000)
assert logbox(F(11,10))[1]<F(1,10)
t=F(41600,45074619)
assert 10*(1+F(1,10**18))*F(1,2**220)*(1/t**2+128/t)<F(1,10**18)
assert 2*128**2*F(1,2**230)<F(1,10**18)
for L,zscale,tail,slack,bs in ((1750,35,2750000000,8439485607512291,(1860,902,871)),
                              (1700,34,2800411763,6961544947297650,(1858,902,871))):
    Z=zscale*2**54
    C=F(693147,10**6)*L*2**50
    c=F(99,100)*C
    lower,upper=logbox(Z)
    margin=C/2-F(1001,1000)*Z-K-230*u2
    assert margin>slack and c>2*upper+140 and c*c>9*Z
    assert 40<lower<upper<60*l2 and F(621,1000)*c>Z
    assert K/((Z-1)*lower)<F(1,100)
    assert F(L*2**50,2**13)>4*60011+400
    for base,A,d in ((3,F(91,100),3),(5,F(621,1000),1)):
        assert (A*c+d+1)*logbox(base)[1]+logbox(4)[1]<c
    assert F(761,100)*upper<(19*F(99,100)-F(1,10**12))**2
    assert 2*F(27,100)*F(7,6)*19/F(13,100)-1<128
    ell=50*l2
    err=(F(3,2)/ell**2+F(1,2)/lower**2+1/ell-1/upper)/840
    assert err<F(4,10**5)
    assert logbox(F(6,5))[1]/2+err+K/(Z*lower)<F(47,500)
    b=tuple((n**32).bit_length()-1 for n in ((Z-1)//2,H3,H5))
    assert b==bs and all(a<=d for a,d in zip(b,(1887,960,904)))
    print("physical onset",L,"lattice slack floor",int(margin),"reservoir tags",b)
    for p,e in [(5,25),(17,14)]:
        assert p**e<=Z<p**(e+1) and (p-1)*p**e>max(H3,H5)
        for a in (3,5):
            if a==p: continue
            assert reduced_order(a,p)==p-1 and pow(a,p-1,p*p)!=1

for X in map(F,("101","401/4","1000003/8","1189/8","10401/2")):
    NX=(2*X).__floor__()-X.__floor__()
    assert abs(NX-X)<=F(1,2)
    for sigma in (28,28,11,29,42):
        assert (2*X-sigma).__floor__()-(X-sigma).__floor__()==NX
for a,b in ((1156957283,224202741963693),(943754139,224202528760549),
            (1179019571,224202764025981),(962281066,224202547287476)):
    assert 224201585006408+a+2==b
print("literal shifted floors, both moment inferences and four strict numerators")

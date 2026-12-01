from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

def mul(a,b,m):
    x,y=a
    u,v=b
    return (x*u+250*y*v)%m,(x*v+y*u)%m

def power(b,n,m):
    a=(1,0)
    while n:
        if n&1:
            a=mul(a,b,m)
        b=mul(b,b,m)
        n//=2
    return a

def pell(n,m):
    return power(BASE,n,m)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def primes(n):
    f=bytearray(b"\1")*(n+1)
    f[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]

ps=primes(563357)

def pf(n):
    for p in ps:
        if p*p>n:
            break
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
    if n>1:
        yield n

def leg(x,p):
    r=pow(x%p,(p-1)//2,p)
    return -1 if r==p-1 else r

def order(b,p):
    n=p-leg(10,p)
    assert power(b,n,p)==(1,0)
    for f in pf(n):
        while n%f==0 and power(b,n//f,p)==(1,0):
            n//=f
    return n

def sqrtmod(a,p):
    a%=p
    if not a:
        return 0
    if leg(a,p)!=1:
        return None
    s,t=0,p-1
    while t%2==0:
        s+=1
        t//=2
    z=2
    while leg(z,p)!=-1:
        z+=1
    c,x,b=pow(z,t,p),pow(a,(t+1)//2,p),pow(a,t,p)
    while b!=1:
        i,u=0,b
        while u!=1:
            i+=1
            u=u*u%p
        g=pow(c,1<<(s-i-1),p)
        x=x*g%p
        c=g*g%p
        b=b*c%p
        s=i
    return x

def active(p):
    r=sqrtmod(-11,p)
    if r is None:
        return False
    inv=pow(200,-1,p)
    roots=[]
    for v in {(-36+8*r)*inv%p,(-36-8*r)*inv%p}:
        z=sqrtmod(v,p)
        u=sqrtmod(1+250*v,p)
        if z is not None and u is not None:
            roots.extend((a,b) for a in {u,-u%p} for b in {z,-z%p})
    if not roots:
        return False
    n=order(pell(S,p),p)
    a,b=pell(E,p)
    for u,z in roots:
        assert (u*u-250*z*z)%p==1 and W(z)%p==0
        if power(mul((a,-b),(u,z),p),n,p)==(1,0):
            return True
    return False

d=gcd(E,S)
J=sorted(2**a*3**b*prod(p**v for p,v in zip((7,11,19,23,31),w))
         for a in range(7) for b in range(3)
         for w in product((0,1),repeat=5))
assert d==600836544 and len(J)==672 and J[-1]==d
ix={j:i for i,j in enumerate(J)}
tree=[]
for j in J[1:]:
    q=next(p for p in (2,3,7,11,19,23,31) if j%p==0)
    tree.append((ix[j//q],q))

def peel(j):
    den=1
    for p in (2,5):
        m=p
        while pell(j,m)[1]==0:
            den*=p
            m*=p
    return den

den=[peel(j) for j in J]
J3=[i for i,j in enumerate(J) if d%(3*j)==0]
J7=[i for i,j in enumerate(J) if d%(7*j)==0]
assert (len(J),len(J3),len(J7))==(672,448,336)

def cheb(q,x,p):
    a,b=0,1
    for _ in range(q//2):
        a,b=b,(2*x*b-a)%p
    return (b-a)%p

def make(p):
    vals=[BASE]
    for i,q in tree:
        vals.append(power(vals[i],q,p))
    if p==5:
        stripped=[]
        for j,t in zip(J,den):
            z,r=divmod(pell(j,5*t)[1],t)
            assert not r
            stripped.append(z)
    else:
        stripped=[z*pow(t,-1,p)%p for (_,z),t in zip(vals,den)]
    c3=[(2*vals[i][0]-1)%p for i in J3]
    c7=[((8*x-4)*x*x-4*x+1)%p for x,_ in (vals[i] for i in J7)]
    assert c3==[cheb(3,vals[i][0],p) for i in J3]
    assert c7==[cheb(7,vals[i][0],p) for i in J7]
    signs=[leg(x,p) for x in stripped+c3+c7]
    assert all(signs)
    return sum((s==-1)<<i for i,s in enumerate(signs)),vals

mask=int(
    "80c4bd2808eececfe354d0a813c68c0712b5fe792efaf656ca4e4b4f65181f9c0246ccf277c9e3dec778e3332b2a15c0b8220801b801506c108b4872665a0180b060002a5a3820a1aa41490048180511110800148821008011400040440302211000e795102381d20820802880a20102940160800c031208c0800500420004001400402000000c0400080080080040011040000100004000140050000000140000200044000000010000000000000000000000000000",16)
assert mask.bit_length()<=1456
assert ((mask&((1<<672)-1)).bit_count(),
        ((mask>>672)&((1<<448)-1)).bit_count(),
        (mask>>1120).bit_count())==(79,119,171)
assert pell(E,5)[1]==3 and pell(S,5)==(1,0)

P=[5]+[p for p in ps if p%4==1 and p!=5 and active(p)]
assert P[-2:]==[563117,563357] and len(P)==749
assert [sum(p<=b for p in P[1:]) for b in (400000,504820,563356)]==[
    543,676,747]

basis={}
raw,added=[],[]
assert d%(11*19)==0
for i,p in enumerate(P):
    row,vals=make(p)
    raw.append(row)
    s=leg(cheb(11,vals[ix[19]][0],p),p)
    assert s
    added.append(int(s==-1))
    assert (row&mask).bit_count()%2==int(i in (0,748))
    v,r,w=row,int(i==0),1<<i
    while v and v.bit_length() in basis:
        a,b,c=basis[v.bit_length()]
        v^=a
        r^=b
        w^=c
    if i<748:
        assert v
        basis[v.bit_length()]=(v,r,w)
    else:
        assert (v,r)==(0,1)
        dep=w

assert len(basis)==748 and dep.bit_count()==353
assert sha256(','.join(map(str,P[1:])).encode()).hexdigest()==(
    "f14332556fb67cac9f6e30b2184d3c5910dc39cc4716f88748b9b91fde96d722")
assert sha256(b''.join(x.to_bytes(182,'little') for x in raw)).hexdigest()==(
    "14befa6c9d4a1e607b784461f238abb425805f8d8fa45816740a9dfb39f10b11")
assert sha256(dep.to_bytes(94,'little')).hexdigest()==(
    "fe70f3530d12083541effac0c71ab41223cce69ac7791ef5198f0b8563450bf0")

v=sum(s<<i for i,s in enumerate(added))
assert (v&dep).bit_count()%2==1
x=0
for i,(a,b,w) in sorted(basis.items()):
    bit=b^((v&w).bit_count()%2)^((x&a).bit_count()%2)
    x|=bit<<(i-1)
assert all((a&x).bit_count()%2==(int(i==0)^added[i])
           for i,a in enumerate(raw))
extended=x|(1<<1456)
assert extended.bit_count()==374
assert sha256(extended.to_bytes(183,'little')).hexdigest()==(
    "67b56e27a7cd9d89a5a40af8e2a42756ccd6c1a63f2063185b23c62ae60322df")

p=563357
step=pell(S,p)
n=order(step,p)
g=pell(E,p)
addresses=[]
for t in range(n):
    if W(g[1])%p==0:
        addresses.append((t,g))
    g=mul(g,step,p)
assert n==140839
assert addresses==[(57014,(260556,517851)),(76583,(260556,45506))]
print("747 active + 5, rank 748, dependency weight 353")
print("563357 repaired by q=11, j=19, extended mask weight 374")
print("first mismatch addresses",n,addresses)

negative=[
 (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
 (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
 (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
 (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
 (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
 (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
 (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
 (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991)]
for c,d,p,r,n in negative:
    assert p in ps and p%4==3 and (E//2-r)%n==0 and (S//2)%n==0
    assert pell(n,p*p)==(1,0)
    a,b=pell(r,p*p)
    v=(c*target(2*a*b)+d)%(p*p)
    assert v%p==0 and v

small=(3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p)==pell(S//2,p*p)==(1,0)
forms={(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,d) for d in range(-31,90,4)}

def val(d,p):
    k=0
    while d%p==0:
        d//=p
        k+=1
    return k

for c,d in forms-{(c,d) for c,d,*_ in negative}:
    k=val(d,2)
    assert (d//2**k%4==3 and k+2<=6) or any(
        val(d,p)%2 and val(d,p)<4 for p in small)
assert len(forms)==47 and E%4==S%4==0
assert BASE[0]%25==24 and BASE[1]%2==0
assert (2*target(pell(E,4259**2)[1])+73)%4259**2==4259*4017

# Clearing h**8 leaves numerator degree at most 16.
for i in range(17):
    h=1-250*i*i
    w,y=F(2*i,h),F(1+250*i*i,h)
    z=2*y*w
    u=-60*w*w+(9+16*y)/25
    v=80*w*w+(-12+12*y)/25
    c,d=200*w*w+2,-100*w*w+3
    pts={
        0:(20*z*z-6*z,10*z*z+12*z),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c),
    }
    assert all(x*x+y*y==target(z)+j for j,(x,y) in pts.items())
print("protected 9/47/e73 checked")

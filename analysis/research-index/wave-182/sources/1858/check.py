from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from sys import argv

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def mul(a,b,m):
    x,y=a
    z,w=b
    return (x*z+250*y*w)%m,(x*w+y*z)%m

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

def primes(n):
    f=bytearray(b"\1")*(n+1)
    f[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]

ps=primes(578693)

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
        s,t=s+1,t//2
    z=2
    while leg(z,p)!=-1:
        z+=1
    c,x,b=pow(z,t,p),pow(a,(t+1)//2,p),pow(a,t,p)
    while b!=1:
        i,u=0,b
        while u!=1:
            i,u=i+1,u*u%p
        g=pow(c,1<<(s-i-1),p)
        x,c=x*g%p,g*g%p
        b,s=b*c%p,i
    return x

def active(p):
    r=sqrtmod(-11,p)
    if r is None:
        return False
    inv=pow(200,-1,p)
    roots=[]
    for z2 in {(-36+8*r)*inv%p,(-36-8*r)*inv%p}:
        z=sqrtmod(z2,p)
        u=sqrtmod(1+250*z2,p)
        if z is not None and u is not None:
            roots.extend((a,b) for a in {u,-u%p} for b in {z,-z%p})
    if not roots:
        return False
    a,b=pell(E,p)
    n=order(pell(S,p),p)
    for u,z in roots:
        assert (u*u-250*z*z)%p==1 and W(z)%p==0
        if power(mul((a,-b),(u,z),p),n,p)==(1,0):
            return True
    return False

d=gcd(E,S)
Q=(3,7,11,19,23,31)
J=sorted(2**a*3**b*prod(p**v for p,v in zip(Q[1:],w))
         for a in range(7) for b in range(3)
         for w in product((0,1),repeat=5))
assert d==600836544 and len(J)==672 and J[-1]==d
assert pell(E,5)[1]==3 and pell(S,5)==(1,0)
ix={j:i for i,j in enumerate(J)}
inds={q:[i for i,j in enumerate(J) if d%(q*j)==0] for q in Q}
assert len(J)+2*sum(map(len,inds.values()))==4928

def peel(j):
    den=1
    for p in (2,5):
        m=p
        while pell(j,m)[1]==0:
            den*=p
            m*=p
    return den

den=[peel(j) for j in J]

def pair(q,x,p):
    a,b=0,1
    for _ in range(q//2):
        a,b=b,(2*x*b-a)%p
    return (b-a)%p,(b+a)%p

def bits(signs):
    return sum((s==-1)<<i for i,s in enumerate(signs))

def rows(p):
    xs,zz=[],[]
    for j,s in zip(J,den):
        x,z=pell(j,p*s)
        assert z%s==0
        xs.append(x%p)
        zz.append(leg(z//s,p))
    full,short=zz[:],zz[:]
    for q in Q:
        minus,plus=[],[]
        for i in inds[q]:
            a,b=pair(q,xs[i],p)
            s,t=leg(a,p),leg(b,p)
            assert s*t==zz[i]*zz[ix[q*J[i]]]
            minus.append(s)
            plus.append(t)
        full+=minus+plus
        short+=minus
    assert all(full)
    return bits(full),bits(short)

def push(b,v,r,w):
    while v and v.bit_length() in b:
        a,s,u=b[v.bit_length()]
        v^=a
        r^=s
        w^=u
    if v:
        b[v.bit_length()]=(v,r,w)
    return v,r,w

def solve(b,change=0):
    x=0
    for i,(v,r,w) in sorted(b.items()):
        x|=(r^((w&change).bit_count()%2)^((x&v).bit_count()%2))<<(i-1)
    return x

def sha(x):
    return sha256(x).hexdigest()

P=[5]+[p for p in ps if p%4==1 and p!=5 and active(p)]
assert len(P)==769 and P[-2:]==[578581,578693]
assert sha(','.join(map(str,P[1:])).encode())==(
    "931c50343c64ee9a66dde81be6a505da9d681f553f5c83fcf969c31baa396f45")
b,c={},{}
raw,short,deps=[],[],[]
for i,p in enumerate(P):
    v,w=rows(p)
    raw.append(v)
    short.append(w)
    a,ar,_=push(b,v,int(i==0),1<<i)
    z,zr,dep=push(c,w,int(i==0),1<<i)
    assert bool(a)==bool(z) and (a or ar==zr)
    if not z:
        deps.append((p,zr,dep))
assert len(b)==len(c)==767
assert [(p,r,w.bit_count()) for p,r,w in deps]==[
    (578581,0,408),(578693,1,378)]
assert sha(b''.join(x.to_bytes(350,'little') for x in short))==(
    "edf2e43c6fc5aedd8ecce33343c8d0484180636930562873371a60850b92d5a5")
assert sha(deps[-1][2].to_bytes(97,'little'))==(
    "fd87cc3bcb76beef896b74e00f58f73c99d63966b2f7588933b679ae4cc89511")

m=solve(b)
assert m.bit_count()==380
assert sha(m.to_bytes(616,'little'))==(
    "31b63c43ab58363a2c83448a0f976f808996f8b614fb9083d0eac47f019f9b8a")
expected=[int(i in (0,len(P)-1)) for i in range(len(P))]
assert [(v&m).bit_count()%2 for v in raw]==expected
if len(argv)>1:
    supplied=int(argv[1],16)
    mismatches=[p for p,v,r in zip(P,raw,expected)
                if (v&supplied).bit_count()%2!=r]
    print("supplied SHA",sha(supplied.to_bytes(616,'little')))
    print("supplied mismatches",len(mismatches),mismatches[:12])
print("old family: 767 active before 578693, rank 767")

def delta(j):
    a,b=1,0
    for _ in range(j):
        a,b=19*a+60*b,6*a+19*b
    return a,b

assert delta(5)==(BASE[0],5*BASE[1])
A,B=delta(9)
D=4*A*A+2*A-1
assert A==82094249361619 and D==26957863112990890544619927881
assert D%2 and D%5 and d%9==0 and (5*pell(9,5*D)[1])%D==0
signs=[leg(D,p) for p in P]
assert all(signs)
change=bits(signs)
assert [(change&w).bit_count()%2 for _,_,w in deps]==[0,1]
x=solve(c,change)
assert [((v&x).bit_count()%2)^((change>>i)&1)
        for i,v in enumerate(short)]==[1]+[0]*768
ext=x|(1<<2800)
assert ext.bit_count()==397
assert sha(ext.to_bytes(351,'little'))==(
    "11bf6bca0b2491dda23a69723c6c298a4c2d37a019123aeacc991027d5ccb6e6")
print("extension",9,+1,D,ext.bit_count())

p=P[-1]
step=pell(S,p)
n=order(step,p)
x=pell(E,p)
roots=[]
for t in range(n):
    if W(x[1])%p==0:
        roots.append((t,x))
    x=mul(x,step,p)
assert n==144673
assert roots==[(44417,(434687,216816)),(109817,(434687,361877))]
print("literal addresses",n,roots)

negative=[
 (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
 (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
 (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
 (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
 (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
 (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
 (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
 (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991),
]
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

# Clearing h**8 gives numerators of degree at most 16.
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

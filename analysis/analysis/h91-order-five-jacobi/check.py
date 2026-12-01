from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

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

ps=primes(806177)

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
    for v in {(-36+8*r)*inv%p,(-36-8*r)*inv%p}:
        z=sqrtmod(v,p)
        u=sqrtmod(1+250*v,p)
        if z is not None and u is not None:
            roots.extend((x,y) for x in {u,-u%p} for y in {z,-z%p})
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
inds={q:[i for i,j in enumerate(J) if d%(q*j)==0] for q in Q}
assert len(J)+sum(map(len,inds.values()))==2800
assert pell(E,5)[1]==3 and pell(S,5)==(1,0)

def peel(j):
    den=1
    for p in (2,5):
        m=p
        while pell(j,m)[1]==0:
            den*=p
            m*=p
    return den

den=[peel(j) for j in J]

def cheb(q,x,p):
    a,b=0,1
    for _ in range(q//2):
        a,b=b,(2*x*b-a)%p
    return (b-a)%p

def bits(signs):
    return sum((s==-1)<<i for i,s in enumerate(signs))

def oldrow(p):
    xs,signs=[],[]
    for j,s in zip(J,den):
        x,z=pell(j,p*s)
        assert z%s==0
        xs.append(x%p)
        signs.append(leg(z//s,p))
    for q in Q:
        signs.extend(leg(cheb(q,xs[i],p),p) for i in inds[q])
    assert all(signs)
    return bits(signs)

def delta(j):
    a,b=1,0
    for _ in range(j):
        a,b=19*a+60*b,6*a+19*b
    return a,b

assert delta(5)==(BASE[0],5*BASE[1])
A=delta(9)[0]
D0=4*A*A+2*A-1
assert D0==26957863112990890544619927881 and d%9==0

assert (E%27,S%27)==(9,0) and 48929==113*433
assert all(pell(E,p)==pell(S,p)==(1,0) for p in (113,433))
new3=[(j,sg) for sg in (-1,1) for j in J if j%9==0]
assert len(new3)==448

def row3(p):
    signs=[leg(2*pell(j,p)[0]+sg,p) for j,sg in new3]
    assert all(signs)
    return bits(signs)

rhs3=row3(113)^row3(433)
R=9786**2+9786*71-71**2
assert R==96455561 and R%4==1 and gcd(9786,71)==1
assert (E%5,S%5)==(2,0)

def jac(a,n):
    assert n>0 and n%2
    a%=n
    s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                s=-s
        a,n=n,a
        if a%4==n%4==3:
            s=-s
        a%=n
    return s if n==1 else 0

def first_trace(j):
    return (2*pow(j,-1,5))%5 in (1,4)

def read(j,m):
    t=(1 if j%2 else -1)*2*pell(j,m)[0]
    return (t if first_trace(j) else -1-t)%m

def divisor(j,m):
    u=read(j,m)
    return (u*u+u-1)%m

def rhs5(j):
    D8=divisor(j,8)
    assert divisor(j,5)==1 and gcd(divisor(j,R),R)==1
    neg=(j%2==1)==first_trace(j)

    def ell(m):
        v=9786-71*read(j,m)
        return (-v if neg else v)%m

    m=2
    while ell(m)==0:
        m*=2
    v=m.bit_length()-2
    scale=1<<v
    odd,r=divmod(ell(4*R*scale),scale)
    assert not r and odd%2
    sign=1
    if neg and D8%4==3:
        sign=-sign
    if v%2 and D8 in (3,5):
        sign=-sign
    if odd%4==D8%4==3:
        sign=-sign
    return sign*jac(odd,R)

assert all(gcd(divisor(j,R),R)==1 for j in J)
control={}
for j in J[:24]:
    x=pell(j,10**(10*j))[0]
    t=(1 if j%2 else -1)*2*x
    u=t if first_trace(j) else -1-t
    D=u*u+u-1
    assert D%5==1 and D%2==1
    w=(48930-355*u)%D
    assert 10000*W(pell(E,D)[1])%D==w
    assert jac(48930-355*u,D)==rhs5(j)
    control[j]=(D,rhs5(j))
    if j in (1,2):
        print("literal control",j,u,D,w,rhs5(j))
D,sg=control[3]
assert (D,sg)==(242368275551395491826437665464375700519447053001,1)

def push(b,v,r,w):
    while v and v.bit_length() in b:
        a,s,u=b[v.bit_length()]
        v^=a
        r^=s
        w^=u
    if v:
        b[v.bit_length()]=(v,r,w)
    return v,r,w

P=[5]+[p for p in ps if p%4==1 and p!=5 and active(p)]
b,c={},{}
raw=[]
first=None
for i,p in enumerate(P):
    s=leg(D0,p)
    assert s
    v=oldrow(p)|(int(s==-1)<<2800)
    v|=(rhs3 if p==5 else row3(p))<<2801
    s=sg if p==5 else leg(D,p)
    assert s
    w=v|(int(s==-1)<<3249)
    base=push(b,v,int(i==0),1<<i)
    res=push(c,w,int(i==0),1<<i)
    raw.append(w)
    assert res[0]
    if not base[0]:
        assert base[1] and first is None
        first=p
        dep=base[2]
        assert dep.bit_count()==499
        assert sum(raw[k]>>3249 for k in range(i+1) if dep>>k&1)%2==1

assert (first,len(P)-1,P[-2],len(b),len(c))==(
    806177,1020,805517,1020,1021)
m=0
for i,(v,r,w) in sorted(c.items()):
    m|=(r^((m&v).bit_count()%2))<<(i-1)
assert [(v&m).bit_count()%2 for v in raw]==[1]+[0]*1020
assert m>>3249==1 and m.bit_count()==506
assert sha256(m.to_bytes(407,'little')).hexdigest()==(
    "e6d96045c7e865404d6b1050f1c45e01af478c3b44e2a1d4bc728f6574d7c121")
assert sha256(','.join(map(str,P[1:])).encode()).hexdigest()==(
    "9f8034fcd35a7c23a872c2074b49136a00f2c0c2435d96411e0f607129a394fc")
print("old failure",first,"new mask weight",m.bit_count())

p=P[-1]
step=pell(S,p)
n=order(step,p)
x=pell(E,p)
addr=[]
for t in range(n):
    if W(x[1])%p==0:
        addr.append((t,x))
    x=mul(x,step,p)
assert n==134363
assert addr==[(86991,(600822,27680)),(104670,(600822,778497))]
print("literal addresses",n,addr)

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

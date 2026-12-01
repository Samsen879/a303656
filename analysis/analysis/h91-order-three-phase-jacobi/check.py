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

ps=primes(610000)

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
inds={q:[i for i,j in enumerate(J) if d%(q*j)==0] for q in Q}
assert len(J)+sum(map(len,inds.values()))==2800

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

def push(b,v,r,w):
    while v and v.bit_length() in b:
        a,s,u=b[v.bit_length()]
        v^=a
        r^=s
        w^=u
    if v:
        b[v.bit_length()]=(v,r,w)
    return v,r,w

def delta(j):
    a,b=1,0
    for _ in range(j):
        a,b=19*a+60*b,6*a+19*b
    return a,b

assert delta(5)==(BASE[0],5*BASE[1])
A=delta(9)[0]
D0=4*A*A+2*A-1
assert D0==26957863112990890544619927881 and D0%5 and d%9==0

assert (E%27,S%27)==(9,0) and 48929==113*433
assert all(p in ps and p%4==1 for p in (113,433))
assert all(pell(E,p)==pell(S,p)==(1,0) for p in (113,433))
new=[(j,sg) for sg in (-1,1) for j in J if j%9==0]
assert len(new)==448

def newrow(p):
    signs=[leg(2*pell(j,p)[0]+sg,p) for j,sg in new]
    assert all(signs)
    return bits(signs)

rhs=newrow(113)^newrow(433)
b,c={},{}
raw=[]
first=None
P=[5]+[p for p in ps if p%4==1 and p!=5 and active(p)]
for i,p in enumerate(P):
    s=leg(D0,p)
    assert s
    v=oldrow(p)|(int(s==-1)<<2800)
    w=v|((rhs if p==5 else newrow(p))<<2801)
    base=push(b,v,int(i==0),1<<i)
    res=push(c,w,int(i==0),1<<i)
    raw.append(w)
    assert res[0]
    if not base[0] and base[1] and first is None:
        first=p
        dep=base[2]
        combo=0
        for k in range(i+1):
            if dep>>k&1:
                combo^=raw[k]>>2801
        assert dep.bit_count()==347 and combo.bit_count()==217
        assert new[(combo&-combo).bit_length()-1]==(36,-1)

assert (first,P[-1],len(P)-1,len(b),len(c))==(
    585413,609337,806,768,807)
m=0
for i,(v,r,w) in sorted(c.items()):
    m|=(r^((m&v).bit_count()%2))<<(i-1)
assert [(v&m).bit_count()%2 for v in raw]==[1]+[0]*806
assert (m.bit_count(),(m>>2801).bit_count())==(425,126)
assert sha256(m.to_bytes(407,'little')).hexdigest()==(
    "479400491eaff09f1a671c53c903af19c8cd13b7b2faa0065c468ce61ddda8e4")
assert sha256(','.join(map(str,P[1:])).encode()).hexdigest()==(
    "0525bc78e16048865dee8336ebcb7150d836c83c1c15804f4e49830060234206")
assert sha256(b''.join(v.to_bytes(407,'little') for v in raw)).hexdigest()==(
    "ada52482d99cf6e851c1b0645d6165f13ccabcce43e1fbb81e284bd32054e9c3")
print("baseline",first,"extended",len(P)-1,P[-1],len(c),m.bit_count())

D=2*pell(9,10**100)[0]-1
assert D==119320113908929855735649139152591159087119984989788318193230531055840997
assert gcd(D,5*48929)==1 and pell(27,D)==(D-1,0)
assert 10000*W(pell(E,D)[1])%D==48929
assert 10000*W(pell(27,D)[1])%D==50000
print("order-three controls",48929,50000)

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
for c0,d0,p,r,n in negative:
    assert p in ps and p%4==3 and (E//2-r)%n==0 and (S//2)%n==0
    assert pell(n,p*p)==(1,0)
    a,b=pell(r,p*p)
    v=(c0*target(2*a*b)+d0)%(p*p)
    assert v%p==0 and v

small=(3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p)==pell(S//2,p*p)==(1,0)
forms={(1,v) for v in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,v) for v in range(-31,90,4)}

def val(d,p):
    k=0
    while d%p==0:
        d//=p
        k+=1
    return k

for c0,d0 in forms-{(c0,d0) for c0,d0,*_ in negative}:
    k=val(d0,2)
    assert (d0//2**k%4==3 and k+2<=6) or any(
        val(d0,p)%2 and val(d0,p)<4 for p in small)
assert len(forms)==47 and E%4==S%4==0
assert BASE[0]%25==24 and BASE[1]%2==0
assert (2*target(pell(E,4259**2)[1])+73)%4259**2==4259*4017

# Clearing h**8 gives numerator degree at most 16.
for i in range(17):
    h=1-250*i*i
    w,y=F(2*i,h),F(1+250*i*i,h)
    z=2*y*w
    u=-60*w*w+(9+16*y)/25
    v=80*w*w+(-12+12*y)/25
    c0,d0=200*w*w+2,-100*w*w+3
    pts={
        0:(20*z*z-6*z,10*z*z+12*z),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c0-v*d0,u*d0+v*c0),
    }
    assert all(x*x+y*y==target(z)+j for j,(x,y) in pts.items())
print("protected 9/47/e73 checked")

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE=(39480499,2496966)

def mul(a,b,m=None):
    x,y=a
    z,w=b
    r,s=x*z+250*y*w,x*w+y*z
    return (r,s) if m is None else (r%m,s%m)

def power(b,n,m=None):
    a=(1,0)
    while n:
        if n&1:
            a=mul(a,b,m)
        b=mul(b,b,m)
        n//=2
    return a

def pell(n,m=None):
    return power(BASE,n,m)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def jac(a,m):
    assert m%2 and m>0
    a%=m
    s=1
    while a:
        v=(a&-a).bit_length()-1
        a>>=v
        if v%2 and m%8 in (3,5):
            s=-s
        if a%4==m%4==3:
            s=-s
        a,m=m%a,a
    return s if m==1 else 0

def factor(q,x,s):
    a,b=0,1
    for _ in range(q//2):
        a,b=b,2*x*b-a
    return b+s*a

def bits(signs):
    return sum(int(s==-1)<<i for i,s in enumerate(signs))

def insert(b,v):
    while v and v.bit_length() in b:
        v^=b[v.bit_length()]
    if v:
        b[v.bit_length()]=v
    return v

def sha(a):
    return sha256(a).hexdigest()

d=gcd(E,S)
assert d==600836544
PH=(7,19,23,31)
SPECS={
    7:[(7,1),(14,-1),(56,-1)],
    19:[(19,-1),(19,1),(38,-1),(57,-1),(57,1),
        (76,-1),(114,-1),(133,-1),(152,-1)],
    23:[(23,-1),(23,1),(46,-1),(69,-1),(69,1),(92,-1),
        (138,-1),(161,-1),(161,1),(184,-1),(207,-1)],
    31:[(31,-1),(31,1),(62,-1),(93,-1),(93,1),(124,-1),
        (186,-1),(217,-1),(217,1),(248,-1),(279,-1),
        (279,1),(341,-1),(341,1),(372,-1)],
}
assert prod(PH)==94829

def read(q,j,s):
    D=factor(q,pell(j)[0],s)
    assert D>0 and D%2 and D%5
    g=pell(j,D)
    assert power(g,q,D) in ((1,0),(D-1,0))
    y=(1,0)
    signs=[]
    for _ in range(q//2+1):
        signs.append(jac(W(y[1]),D))
        y=mul(y,g,D)
    assert all(signs)
    jinv=pow(j//q,-1,q)
    return tuple(signs[min(r*jinv%q,-r*jinv%q)]
                 for r in range(q//2+1))

V,stream={},[]
for q,ss in SPECS.items():
    assert d%q==0 and d%(q*q) and S//q%q
    table=[]
    for j,s in ss:
        assert d%j==0 and j%q==0
        v=read(q,j,s)
        table.append(v)
        stream.append(bits(v).to_bytes(2,'little'))
    cols=[bits(row[r] for row in table) for r in range(q//2+1)]
    b={}
    for v in cols[1:]:
        insert(b,v^cols[0])
    assert len(b)==q//2
    V[q]=cols
assert sha(b''.join(stream))==(
    "5354ec4694f1758659221c4685c13aec201fc864f53310be42b870a5b527d563")
assert 1248483==BASE[1]//2 and BASE[1]%4==2 and BASE[1]%5
assert jac(5,1248483)==-1

def fingerprint(label):
    v,shift=1,1
    for q,r in zip(PH,label):
        v|=V[q][r]<<shift
        shift+=q//2
    return v

def phase(label):
    a,m=0,1
    for q,r in zip(PH,label):
        s=(r-E//q)*pow(S//q,-1,q)%q
        a+=m*((s-a)*pow(m,-1,q)%q)
        m*=q
    return a

labels=product(*(range(q//2+1) for q in PH))
assert len({fingerprint(r) for r in labels})==7680
refs=[(0,)*4]
for i,q in enumerate(PH):
    for a in range(1,q//2+1):
        r=[0]*4
        r[i]=a
        refs.append(tuple(r))
tt=[phase(r) for r in refs]
assert len(set(tt))==len(tt)==39
b={}
for t,r in zip(tt,refs):
    assert all((E//q+(S//q)*t)%q==a for q,a in zip(PH,r))
    insert(b,fingerprint(r))
assert len(b)==39
assert tt[:4]==[18000,31547,45094,58641]
for j,s in SPECS[7]:
    D=factor(7,pell(j)[0],s)
    obs=tuple(jac(W(pell(E+S*t,D)[1]),D) for t in tt[:4])
    assert obs==read(7,j,s)
    print("literal q=7",j,s,obs)
print("phase classes",7680,"independent sampled kernels",len(b))

# Replay the old 811493 small-prime projection and target.
def primes(n):
    f=bytearray(b"\1")*(n+1)
    f[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]

ps=primes(811493)

def leg(x,p):
    r=pow(x%p,(p-1)//2,p)
    return -1 if r==p-1 else r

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

def order(b,p):
    n=p-leg(10,p)
    assert power(b,n,p)==(1,0)
    for q in pf(n):
        while n%q==0 and power(b,n//q,p)==(1,0):
            n//=q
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
            roots.extend((a,b) for a in {u,-u%p} for b in {z,-z%p})
    if not roots:
        return False
    a,b=pell(E,p)
    n=order(pell(S,p),p)
    return any(power(mul((a,-b),x,p),n,p)==(1,0) for x in roots)

Q=(3,7,11,19,23,31)
J=sorted(2**a*3**b*prod(p**v for p,v in zip(Q[1:],w))
         for a in range(7) for b in range(3)
         for w in product((0,1),repeat=5))
assert len(J)==672 and J[-1]==d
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

def oldrow(p):
    xs,sg=[],[]
    for j,s in zip(J,den):
        x,z=pell(j,p*s)
        assert z%s==0
        xs.append(x%p)
        sg.append(leg(z//s,p))
    for q in Q:
        sg.extend(leg(cheb(q,xs[i],p),p) for i in inds[q])
    assert all(sg)
    return bits(sg)

def delta(j):
    a,b=1,0
    for _ in range(j):
        a,b=19*a+60*b,6*a+19*b
    return a,b

assert delta(5)==(BASE[0],5*BASE[1])
A=delta(9)[0]
D0=4*A*A+2*A-1
assert D0%5 and d%9==0 and pell(E,5)[1]==3 and pell(S,5)==(1,0)
assert (E%27,S%27)==(9,0) and 48929==113*433
assert all(pell(E,p)==pell(S,p)==(1,0) for p in (113,433))
new3=[(j,s) for s in (-1,1) for j in J if j%9==0]
assert len(new3)==448

def row3(p):
    v=[leg(2*pell(j,p)[0]+s,p) for j,s in new3]
    assert all(v)
    return bits(v)

rhs3=row3(113)^row3(433)
D5=factor(5,pell(3)[0],1)
D11=factor(11,pell(66)[0],1)
for D in (D5,D11):
    assert pell(S,D) in ((1,0),(D-1,0))
    assert jac(W(pell(E,D)[1]),D)==1

P=[5]+[p for p in ps if p%4==1 and p!=5 and active(p)]
assert len(P)==1026 and P[-1]==811493
assert sha(','.join(map(str,P[1:])).encode())==(
    '3f9cc4ea9aa5234bd13152c535791890feec141c2ca1cc90b2715c529dcc1dfb')
basis={}
raw=[]
for i,p in enumerate(P):
    s=leg(D0,p)
    assert s
    v=oldrow(p)|(int(s==-1)<<2800)
    v|=(rhs3 if p==5 else row3(p))<<2801
    for j,D in enumerate((D5,D11),3249):
        s=1 if p==5 else leg(D,p)
        assert s
        v|=int(s==-1)<<j
    raw.append(v)
    r=int(i==0)
    while v and v.bit_length() in basis:
        a,b=basis[v.bit_length()]
        v^=a
        r^=b
    assert v
    basis[v.bit_length()]=(v,r)

m=0
for i,(v,r) in sorted(basis.items()):
    m|=(r^((m&v).bit_count()%2))<<(i-1)
assert [(m&v).bit_count()%2 for v in raw]==[1]+[0]*1025
assert sha(m.to_bytes(407,'little'))==(
    'c3a652746f3b4f6117aaa3ee6b9736970b412e2eae7a2bcf16a94494439d0358')
print("small-side full rank",len(basis))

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

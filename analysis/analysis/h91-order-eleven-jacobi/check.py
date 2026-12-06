from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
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

ps=primes(811493)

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

def jac(a,m):
    assert m>0 and m%2
    a%=m
    s=1
    while a:
        while a%2==0:
            a//=2
            if m%8 in (3,5):
                s=-s
        a,m=m,a
        if a%4==m%4==3:
            s=-s
        a%=m
    return s if m==1 else 0

def bits(signs):
    return sum((s==-1)<<i for i,s in enumerate(signs))

d=gcd(E,S)
Q=(3,7,11,19,23,31)
J=sorted(2**a*3**b*prod(p**v for p,v in zip(Q[1:],w))
         for a in range(7) for b in range(3)
         for w in product((0,1),repeat=5))
assert d==600836544 and len(J)==672 and J[-1]==d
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
inds={q:[i for i,j in enumerate(J) if d%(q*j)==0] for q in Q}
assert len(J)+sum(map(len,inds.values()))==2800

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
assert D0==26957863112990890544619927881 and D0%5 and d%9==0
assert 10000*W(pell(E,D0)[1])%D0==50000%D0

assert (E%27,S%27)==(9,0) and 48929==113*433
assert all(pell(E,p)==pell(S,p)==(1,0) for p in (113,433))
j3=[(j,s) for s in (-1,1) for j in J if j%9==0]
assert len(j3)==448

def row3(p):
    ss=[leg(2*pell(j,p)[0]+s,p) for j,s in j3]
    assert all(ss)
    return bits(ss)

rhs3=row3(113)^row3(433)

# Replay the earlier five-order repairing column by exact residue.
t=2*pell(3,10**60)[0]
D5=t*t+t-1
assert D5==242368275551395491826437665464375700519447053001
assert (E%5,S%5)==(2,0) and d%3==0 and D5%5==1
assert gcd(D5,48930-355*t)==1
assert 10000*W(pell(E,D5)[1])%D5==(48930-355*t)%D5
assert jac(48930-355*t,D5)==1

# New eleven-order polynomials, low coefficient first.
CYC=(1,3,-3,-4,1,1)
G={
 1:(48576,0,352,0,1),
 2:(49998,-3,-1424,1,356),
 3:(48930,713,1068,-356,-356),
 4:(49285,-1066,3,355,-1),
 5:(49284,356,1),
}
R=288648974260519822359521

def pol(a,x,m=None):
    v=0
    for c in reversed(a):
        v=v*x+c
        if m is not None:
            v%=m
    return v

def trim(a):
    while a and not a[-1]:
        a.pop()
    return tuple(a)

def rem(a,b):
    a=list(map(F,a))
    while len(a)>=len(b):
        off=len(a)-len(b)
        c=a[-1]/b[-1]
        for i,v in enumerate(b):
            a[off+i]-=c*v
        a=list(trim(a))
    return tuple(a)

def times(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return tuple(v)

T=[(2,),(0,1)]
for r in range(2,6):
    a=[0]+list(T[-1])
    for i,v in enumerate(T[-2]):
        a[i]-=v
    T.append(rem(trim(a),CYC))

def resultant(g):
    cols=[rem([0]*i+list(g),CYC) for i in range(5)]
    cols=[v+(0,)*(5-len(v)) for v in cols]
    return sum((-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
               *prod(cols[i][p[i]] for i in range(5))
               for p in permutations(range(5)))

for r,g in G.items():
    a=list(times(T[r],T[r]))
    a[0]+=176
    b=list(times(a,a))
    b[0]+=17600
    assert rem(b,CYC)==g and resultant(g)==R

def chain(g):
    sg=1 if g[-1]>0 else -1
    A,B=CYC,tuple(sg*x for x in g)
    out=[]
    while len(B)>1:
        L=B[-1]
        k=len(A)-len(B)+1
        assert k%2==0
        rr=rem(tuple(x*L**k for x in A),B)
        assert all(x.denominator==1 for x in rr)
        c=gcd(*(int(x) for x in rr))*(1 if rr[-1]>0 else -1)
        C=tuple(int(x)//c for x in rr)
        out.append((A,B,C,L,c))
        A,B=B,C
    assert B==(1,)
    return sg,out

chains={r:chain(g) for r,g in G.items()}
cut=max(1+sum(abs(x) for x in p[:-1])
        for sg,ch in chains.values() for A,B,C,L,k in ch for p in (A,B,C))
assert 2*pell(11,10**120)[0]>cut

def odd_part(poly,j):
    def value(m):
        return pol(poly,2*pell(j,m)[0],m)
    q=2
    while value(q)==0:
        q*=2
    v=q.bit_length()-2
    def read(m):
        a,b=divmod(value(m*(1<<v)),1<<v)
        assert not b
        return a
    return v,read

def rhs11(j,r):
    sg,ch=chains[r]
    vg,g=odd_part(ch[0][1],j)
    vd,D=odd_part(CYC,j)
    assert not vd

    def two(b):
        return -1 if b%8 in (3,5) else 1

    def recip(a,b):
        return -1 if a%4==b%4==3 else 1

    ans=(-1 if sg<0 and D(4)==3 else 1)*two(D(8))**(vg%2)
    ans*=recip(g(4),D(4))
    for A,B,C,L,k in ch:
        va,a=odd_part(A,j)
        vb,b=odd_part(B,j)
        vc,c=odd_part(C,j)
        if gcd(b(L),L)>1:
            return None
        k0=abs(k)
        t=0
        while k0%2==0:
            k0//=2
            t+=1
        if gcd(b(k0),k0)>1:
            return None
        if k<0 and b(4)==3:
            ans=-ans
        ans*=two(b(8))**((t+va+vc)%2)
        ans*=recip(k0,b(4))*jac(b(k0),k0)*recip(c(4),b(4))
    return ans

assert (E%121,S%121)==(99,0)
eligible=[]
for j in J:
    if j%11:
        continue
    r=9*pow(j//11,-1,11)%11
    r=min(r,11-r)
    if gcd(pol(CYC,2*pell(j,R)[0],R),R)>1:
        continue
    s=rhs11(j,r)
    if s is not None:
        eligible.append((j,r,s))
assert [sum(r==k for _,r,_ in eligible) for k in range(1,6)]==[
    68,58,56,59,68]

j=66
assert (j,4,1) in eligible and E//j%11 in (4,7)
x=2*pell(j,10**(10*j))[0]
D=pol(CYC,x)
assert gcd(D,10*R)==1 and len(str(D))==2607
assert 10000*W(pell(E,D)[1])%D==pol(G[4],x)%D
phase=[]
for r in range(1,6):
    assert 10000*W(pell(r*j,D)[1])%D==pol(G[r],x)%D
    phase.append(jac(pol(G[r],x),D))
assert phase==[1,-1,1,1,-1]
print("j=66 literal phase signs",phase)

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
    t=1 if p==5 else leg(D5,p)
    assert s and t
    v=oldrow(p)|(int(s==-1)<<2800)
    v|=(rhs3 if p==5 else row3(p))<<2801
    v|=int(t==-1)<<3249
    s=1 if p==5 else leg(D,p)
    assert s
    w=v|(int(s==-1)<<3250)
    a,r,dep=push(b,v,int(i==0),1<<i)
    z,_,_=push(c,w,int(i==0),1<<i)
    raw.append(w)
    assert z
    if not a:
        assert r and first is None and dep.bit_count()==491
        first=p
        assert sum(raw[k]>>3250 for k in range(i+1) if dep>>k&1)%2==1

assert (first,len(P)-1,len(b),len(c))==(811493,1025,1025,1026)
m=0
for i,(v,r,w) in sorted(c.items()):
    m|=(r^((m&v).bit_count()%2))<<(i-1)
assert [(v&m).bit_count()%2 for v in raw]==[1]+[0]*1025
assert m.bit_count()==502 and m>>3250==1
assert sha256(m.to_bytes(407,'little')).hexdigest()==(
    "c3a652746f3b4f6117aaa3ee6b9736970b412e2eae7a2bcf16a94494439d0358")
assert sha256(','.join(map(str,P[1:])).encode()).hexdigest()==(
    "3f9cc4ea9aa5234bd13152c535791890feec141c2ca1cc90b2715c529dcc1dfb")
p=P[-1]
step=pell(S,p)
n=order(step,p)
g=pell(E,p)
roots=[]
for t in range(n):
    if W(g[1])%p==0:
        roots.append((t,g))
    g=mul(g,step,p)
assert n==18443 and roots==[(8064,(188952,370458)),(13861,(188952,441035))]
print("coverage",len(P)-1,p,"mask",m.bit_count(),"addresses",n,roots)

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

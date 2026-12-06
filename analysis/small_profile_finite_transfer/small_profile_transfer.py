from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod

X, R, M = 2**18, 11, 1728
NS = [n for n in range(X+1,2*X+1) if n%216==R]
PH = tuple(product(range(2),range(18)))
COMP = ((7,11,19,31,43,71),(23,67),(47,),(59,))
U,V = 19,71
PS = tuple(p for p in range(7,V+1,4)
           if all(p%d for d in range(2,isqrt(p)+1)))
assert set(PS)==set(sum(COMP,()))

C = F(273,10**6)
q = F(230534015944024,10**18)
B0 = q/(C*(1-q))
kap = F(2,27)*F(71,72)*prod(1-F(1,p*p) for p in PS)
slope = B0/kap
assert slope<12
print("small-profile slope ceiling at 1e6",(slope*10**6).__ceil__())

def order(a,p):
    k,x=1,a%p
    while x!=1:
        x=x*a%p
        k+=1
    return k

def norms(m):
    sq=[a*a%m for a in range(m)]
    return Counter((a+b)%m for a in sq for b in sq)

n64,n27=norms(64),norms(27)
core=[((i%2)*18+j%18,(pow(3,i+16,M)+pow(5,j,M))%M)
      for i in range(16) for j in range(144)]
wden=M*16*144
def weights(n):
    w=[0]*36
    for ph,r in core:
        t=n-r
        w[ph]+=n64[t%64]*n27[t%27]
    return w

ws={n%M:weights(n) for n in NS}
assert len(ws)==8 and len(set(map(tuple,ws.values())))==1
good=[]
for i,(c,d) in enumerate(PH):
    t=(11-pow(5,d,27))%27
    if (11-pow(3,c,8)-pow(5,d,8))%8 in (1,5) and (t%3 or t in (9,18)):
        good.append(i)
assert len(good)==11
assert all(F(w[i],wden)==F(2,27) for w in ws.values() for i in good)

active=[(PH[j],w) for j,w in enumerate(next(iter(ws.values()))) if w]
AR={p:order(pow(3,16,p),p) for p in PS}
BR={p:order(pow(5,144,p),p) for p in PS}

def periods(block):
    return lcm(*(AR[p] for p in block)),lcm(*(BR[p] for p in block))

per=[periods(block) for block in COMP]
assert per==[(315,35),(11,11),(23,23),(29,29)]
assert all(gcd(a,c)==gcd(b,d)==1 for (a,b),(c,d) in combinations(per,2))

def prepared(block,c,d):
    a,b=periods(block)
    tables={}
    for p in block:
        table=[bytearray((a*b+7)//8) for _ in range(p)]
        A=[pow(3,c+16*i,p) for i in range(a)]
        B=[pow(5,d+144*j,p) for j in range(b)]
        for k,(x,y) in enumerate(product(A,B)):
            table[(x+y)%p][k//8] |= 1<<(k%8)
        tables[p]=[int.from_bytes(x,"little") for x in table]
    return a*b,tables

prep={ph:[prepared(block,*ph) for block in COMP] for ph,w in active}

def component(n,block,K):
    if not block:
        return F(1)
    size,table=K
    items=[((1<<size)-1,1)]
    for p in block:
        mask=table[p][n%p]
        items=([(s,a*(p+1)) for s,a in items]
               +[(s&mask,-a*p) for s,a in items])
    return F(sum(s.bit_count()*a for s,a in items),size*prod(block))

def profile(n,cut):
    return sum(F(w,wden)*prod(
        component(n,tuple(p for p in block if p<=cut),K)
        for block,K in zip(COMP,prep[ph])) for ph,w in active)

a=[profile(n,U) for n in NS]
b=[profile(n,V) for n in NS]
z=[v-u for u,v in zip(a,b)]

r=[0]*(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(isqrt(2*X-x*x)+1):
        r[x*x+y*y]+=(1+(x>0))*(1+(y>0))

def powers(base):
    x=1
    while x<=2*X:
        yield x
        x*=base

labels=Counter(x+y for x in powers(3) for y in powers(5) if x+y<=2*X)
G=[sum(w*r[n-t] for t,w in labels.items() if t<=n) for n in NS]

def direct_r(t):
    count=0
    for x in range(isqrt(t)+1):
        y=isqrt(t-x*x)
        if y*y==t-x*x:
            count+=(1+(x>0))*(1+(y>0))
    return count

assert G[0]==sum(w*direct_r(NS[0]-t) for t,w in labels.items() if t<=NS[0])
J=len(NS)
def inn(x,y):
    return sum(a*b for a,b in zip(x,y))/F(J)

def log_interval(n):
    t=F(n-1,n+1)
    L=2*sum(t**(2*j+1)/(2*j+1) for j in range(48))
    return L,L+2*t**97/(97*(1-t*t))

def atan_interval(n):
    L=sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(32))
    return L,L+F(1,65*n**65)

a0,a1=atan_interval(5)
b0,b1=atan_interval(239)
p0,p1=16*a0-4*b1,16*a1-4*b0
L,H=log_interval(2)
c0,c1=log_interval(3)
d0,d1=log_interval(5)
beta=(c0*d0/(18*H)**2/p1,c1*d1/(18*L)**2/p0)
GG,GA,AA=inn(G,G),inn(G,a),inn(a,a)
d2,GX,AX=inn(z,z),inn(G,z),inn(a,z)

def old(t):
    return t*t*GG-2*t*GA+AA

def signed(t):
    return old(t)+d2-2*(t*GX-AX)

# Convex quadratics attain their interval maximum at an endpoint.
D0=max(map(old,beta))
D1=max(map(signed,beta))
assert D1==max(inn(v,v) for v in ([t*g-y for g,y in zip(G,b)] for t in beta))
FINE=10**12
def ceil(x):
    return (FINE*x).__ceil__()

def sqrtup(x):
    k=isqrt((FINE**2*x).__ceil__())
    return F(k+1,FINE)

Dtri=(sqrtup(D0)+sqrtup(d2))**2

def count_bound(profile,error):
    s=F(0)
    for k,t in enumerate(sorted(profile),1):
        s+=t*t
        if s>J*error:
            return k-1
    return J

cross=[t*GX-AX for t in beta]
ans=(count_bound(a,D0),count_bound(b,Dtri),count_bound(b,D1))
assert J==1214 and sum(g*g for g in G)==101446304
assert ans==(221,252,223)
print("J, actual G squared sum, zeros",J,sum(g*g for g in G),G.count(0))
print("error ceilings old, change, triangle, signed",
      *map(ceil,(D0,d2,Dtri,D1)))
print("cross interval",(FINE*min(cross)).__floor__(),ceil(max(cross)))
print("integer exception count bounds",*ans)

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

Y, U, X = 35801, 17901, 2**15
CORE, DA, DB = 1728,16,144
PH = tuple(product(range(2),range(18)))
ns = list(range(X+1+(11-X-1)%216,2*X+1,216))
assert len(ns)==152
FULL = [p for p in range(7,Y+1,4)
        if all(p%d for d in range(2,isqrt(p)+1))]
assert len(FULL)==1913
PREFIX = ((7,11,19,31,43,71),(23,67),(47,),(59,))
PER = ((315,35),(11,11),(23,23),(29,29))

def factors(n):
    out = []
    for d in range(2,isqrt(n)+1):
        if d*d>n:
            break
        if n%d==0:
            out.append(d)
            while n%d==0:
                n//=d
    if n>1:
        out.append(n)
    return out

def order(a,p,fac):
    d=p-1
    for r in fac:
        while d%r==0 and pow(a,d//r,p)==1:
            d//=r
    return d

fac = {p:factors(p-1) for p in FULL}
ab = {p:(order(pow(3,DA,p),p,fac[p]),order(pow(5,DB,p),p,fac[p]))
      for p in FULL}
assert PER==tuple(tuple(lcm(*(ab[p][axis] for p in block))
                        for axis in (0,1)) for block in PREFIX)

owned = [{},{}]
for j,pair in enumerate(PER):
    for axis,k in enumerate(pair):
        for q in factors(k):
            power=q
            while k%(power*q)==0:
                power*=q
            assert q not in owned[axis]
            owned[axis][q]=j,power

blocks,coords,caps = [],[],{}
for p in FULL:
    if p<=71:
        continue
    a,b=ab[p]
    u,v=gcd(a,PER[0][0]),gcd(b,PER[0][1])
    shared={i for i,(x,y) in enumerate(PER) if gcd(a,x)>1 or gcd(b,y)>1}
    if shared and not (shared=={0} and 1<u*v<=441):
        continue
    used=set()
    for axis,k in enumerate((a,b)):
        for q in factors(k):
            j,power=owned[axis].get(q,(-1,1))
            if j>=0:
                used.add((2,j))
            if k%(power*q)==0:
                used.add((axis,q))
    caps[p]=F(p,(p+1)*max(a//u,b//v))
    for j,s in enumerate(coords):
        if not s&used:
            s.update(used)
            blocks[j].append(p)
            break
    else:
        coords.append(used)
        blocks.append([p])

largest=max(blocks,key=len)
assert (len(caps),len(blocks),len(largest))==(1533,898,380)
cap=sum(caps[p] for p in largest)
assert cap<1

def enclosure(x,scale=10**12):
    return (x*scale).__floor__(),(x*scale).__ceil__()

print("existing block sizes",len(caps),len(blocks),len(largest))
print("cap, center budget lower",enclosure(cap),
      enclosure(F(len(largest),2)*(1-cap)))

def norms(m):
    sq=[x*x%m for x in range(m)]
    return Counter((a+b)%m for a in sq for b in sq)

f64,f27=norms(64),norms(27)
norm=[f64[z%64]*f27[z%27] for z in range(CORE)]
core=[((i%2)*18+j%18,(pow(3,i+DA,CORE)+pow(5,j,CORE))%CORE)
      for i in range(DA) for j in range(DB)]
def weights(n):
    w=[0]*36
    for k,r in core:
        w[k]+=norm[(n-r)%CORE]
    return w

ws={n%CORE:weights(n) for n in ns}
DEN=CORE*DA*DB
barW=F(sum(sum(ws[n%CORE]) for n in ns),DEN*len(ns))
fiberW=sum(F(sum(w),DEN) for w in ws.values())
assert len(ws)==8 and barW==F(5,6) and fiberW==F(20,3)
print("core weights mean and occupied sum",barW,fiberW)

P=[p for p in FULL if p>U]
B=[p for p in FULL if p<=U]
CB=prod(1+F(1,p) for p in B)
CP=prod(1+F(1,p) for p in P)
print("shell size",len(P),P[0],P[-1])

def bare_loss(p):
    m=p-1
    g=next(g for g in range(2,p) if all(pow(g,m//d,p)!=1 for d in fac[p]))
    lg=[0]*p
    x=1
    for i in range(m):
        lg[x]=i
        x=x*g%p
    assert x==1
    a,b=ab[p]
    ia,ib=m//a,m//b
    # Quotient cosets for x+y=1.
    hits=Counter((lg[x]%ia,lg[(1-x)%p]%ib) for x in range(2,p))
    compat=gcd(ia,ib)
    base=[(c*lg[3],d*lg[5]) for c,d in PH]
    val=0
    for n in ns:
        w=ws[n%CORE]
        t=n%p
        if t:
            ell=lg[t]
            val+=sum(w[k]*hits[(c-ell)%ia,(d-ell)%ib]
                     for k,(c,d) in enumerate(base) if w[k])
        else:
            val+=sum(w[k]*(m//lcm(ia,ib)) for k,(c,d) in enumerate(base)
                     if w[k] and (c-d+m//2)%compat==0)
    return F(val*p,(p+1)*a*b*DEN*len(ns))

loss={p:bare_loss(p) for p in P}
mu=sum(loss.values())
print("bare shell mean",enclosure(mu))
print("whole shell L1 lower-loss, two-sided",
      enclosure(CB*mu),enclosure(CB*(mu+(CP-1)*barW)))

cut=35500
thin=[p for p in P if p>cut]
C0=prod(1+F(1,p) for p in FULL if p<=cut)
C1=prod(1+F(1,p) for p in thin)
m0=sum(loss[p] for p in thin)
Wmax=max(F(sum(w),DEN) for w in ws.values())
W2=F(sum(sum(ws[n%CORE])**2 for n in ns),DEN**2*len(ns))
sq=C0**2*(Wmax*m0+(C1-1)**2*W2)
print("thin size, L2 squared bound",len(thin),enclosure(sq))

p=P[0]
a,b=ab[p]
def orbit(g,d,p):
    out,x=[],1
    for _ in range(d):
        out.append(x)
        x=x*g%p
    assert x==1 and len(set(out))==d
    return out

A=orbit(pow(3,16,p),a,p)
B=orbit(pow(5,144,p),b,p)
check=0
for n in ns:
    w=ws[n%CORE]
    for k,(c,d) in enumerate(PH):
        if not w[k]:
            continue
        c0,d0=pow(3,c,p),pow(5,d,p)
        right={v*d0%p for v in B}
        check+=w[k]*sum((n-u*c0)%p in right for u in A)
assert F(check*p,(p+1)*a*b*DEN*len(ns))==loss[p]
print("literal orbit cross-check",p)

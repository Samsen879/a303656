"""Independent direct-quartic, full-product, and original-phase audits."""
import ast
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,prod
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def literals(pr,names):
    tree=ast.parse((ROOT/f"sources/{pr}/verify.py").read_text())
    return {n.targets[0].id:ast.literal_eval(n.value) for n in tree.body
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
            and n.targets[0].id in names}


def primes(N):
    sieved=bytearray(b"\1")*(N+1)
    sieved[:2]=b"\0\0"
    for p in range(2,isqrt(N)+1):
        if sieved[p]:
            sieved[p*p::p]=b"\0"*((N-p*p)//p+1)
    return [p for p in range(2,N+1) if sieved[p]]


def leg(a,p):
    x=pow(a%p,(p-1)//2,p)
    return -1 if x==p-1 else x


def roots(a,p):
    a%=p
    if not a: return (0,)
    if leg(a,p)!=1: return ()
    if p%4==3:
        x=pow(a,(p+1)//4,p)
        return x,-x%p
    q=(p-1)//2
    s=1
    while q%2==0:
        q//=2
        s+=1
    z=next(x for x in range(2,p) if leg(x,p)==-1)
    g,x,v=pow(z,q,p),pow(a,(q+1)//2,p),pow(a,q,p)
    while v!=1:
        j=next(j for j in range(1,s) if pow(v,2**j,p)==1)
        h=pow(g,2**(s-j-1),p)
        x,v,g,s=x*h%p,v*h*h%p,h*h%p,j
    assert x*x%p==a
    return x,-x%p


def mul(a,b,m):
    u,v=a
    s,t=b
    pair=(u*s+10*v*t,u*t+v*s)
    return tuple(x%m for x in pair) if m else pair


BASE=(39480499,12484830)


def power(base,n,m=None):
    a=(1,0)
    for bit in bin(n)[2:]:
        a=mul(a,a,m)
        if bit=="1": a=mul(a,base,m)
    return a


def coord(e,m=None):
    # Divide the sqrt(10) coordinate by 5 over integers, even at p=5.
    u,z=power(BASE,e,None if m is None else 5*m)
    assert z%5==0
    return (u,z//5) if m is None else (u%m,z//5)


A=literals(1809,{"E","S"})
E,S=A["E"],A["S"]
pr=primes(504821)


def factors(n):
    for q in pr:
        if q*q>n: break
        if n%q==0:
            yield q
            while n%q==0: n//=q
    if n>1: yield n


def active(p):
    zz={z for r in roots(-11,p) for z in roots((-36+8*r)*pow(200,-1,p),p)}
    if not zz: return False
    targets={(u,5*z%p) for z in zz for u in roots(1+250*z*z,p)}
    if not targets: return False
    assert all((100*z**4+36*z*z+5)%p==0 for z in zz)
    gp=p-leg(10,p)
    n=gp
    for q in factors(gp):
        while n%q==0 and power(BASE,n//q,p)==(1,0):
            n//=q
    n//=gcd(S,n)
    a,b=power(BASE,E,p)
    return any(power(mul((a,-b),v,p),n,p)==(1,0) for v in targets)


active_primes=[p for p in pr if p%4==1 and p!=5 and active(p)]
assert (len(active_primes),active_primes[-2:])==(677,[504817,504821])
d=gcd(E,S)
assert d==600836544
divs=sorted(a for i in range(1,isqrt(d)+1) if d%i==0 for a in (i,d//i))
assert len(divs)==672 and len(set(divs))==672


def peeled(e,p):
    m=p
    while coord(e,m)[1]==0: m*=p
    return m//p


den=[peeled(e,2)*peeled(e,5) for e in divs]
index={j:i for i,j in enumerate(divs)}
links=[]
for j in divs[1:]:
    q=next(factors(j))
    links.append((index[j//q],q))


def row(p):
    if p!=5:
        states=[tuple(x%p for x in BASE)]
        for k,j in links:
            states.append(power(states[k],j,p))
        zs=[v*pow(5*m,-1,p)%p for (_,v),m in zip(states,den)]
    else:
        zs=[]
        for e,m in zip(divs,den):
            v,r=divmod(coord(e,m*p)[1],m)
            assert r==0
            zs.append(v)
    assert all(z%p for z in zs)
    return sum((leg(z,p)<0)<<i for i,z in enumerate(zs))



# Solve row-target in the transposed system, with least-bit pivots.
V=[row(p) for p in active_primes]
basis={}
null=[]
def reduce(y,w):
    while y:
        i=(y&-y).bit_length()-1
        if i not in basis: break
        r,s=basis[i]
        y,w=y^r,w^s
    return y,w
for j,r in enumerate(V):
    y,w=reduce(r,1<<j)
    if y:
        basis[(y&-y).bit_length()-1]=(y,w)
    else:
        null.append(w)
r,base=reduce(row(5),0)
assert r==0 and len(basis)==672 and len(null)==5
masks=[base]
for v in null:
    masks += [v^x for x in masks]
assert len(set(masks))==32 and (min(m.bit_count() for m in masks),max(m.bit_count() for m in masks))==(322,372)
encoded='\n'.join(format(x,'x') for x in sorted(masks)).encode()
print("32 support masks, sorted digest",sha256(encoded).hexdigest())


# Independently build the entire phase graph from direct quartic roots.
from itertools import combinations
from math import lcm

def addresses(p):
    step=power(BASE,2*S,p)
    n=p-leg(10,p)
    for q in factors(n):
        while n%q==0 and power(step,n//q,p)==(1,0):
            n//=q
    span=isqrt(n)+1
    babies={}
    w=(1,0)
    for i in range(min(n,span)):
        babies[w]=i
        w=mul(w,step,p)
    jump=power(step,(-span)%n,p)
    a,b=power(BASE,2*E,p)
    points={mul((u,5*z%p),(u,5*z%p),p)
            for r in roots(-11,p)
            for z in roots((-36+8*r)*pow(200,-1,p),p)
            for u in roots(1+250*z*z,p)}
    out=set()
    for x in points:
        w=mul((a,-b),x,p)
        for j in range((n+span-1)//span):
            if w in babies:
                out.add((j*span+babies[w])%n)
                break
            w=mul(w,jump,p)
    assert out
    return n,out

data=[addresses(p) for p in active_primes]
edges=[]
for i,(n,A) in enumerate(data):
    for j,(m,B) in enumerate(data[:i]):
        g=gcd(n,m)
        if g>1 and not ({a%g for a in A}&{b%g for b in B}):
            mask=sum(1<<k for k,v in enumerate(masks) if v>>i&1 and v>>j&1)
            edges.append((active_primes[j],active_primes[i],mask))
assert len(edges)==63
edges=[e for e in edges if e[2]]
assert len(edges)==62 and len({e[2] for e in edges})==54
full=(1<<32)-1
assert not any(a[2]|b[2]|c[2]==full for a,b,c in combinations(edges,3))
covers=[tuple((p,q) for p,q,_ in group) for group in combinations(edges,4)
        if group[0][2]|group[1][2]|group[2][2]|group[3][2]==full]
assert covers==[((69697,139397),(375533,386237),(158129,395321),(283501,485021))]
want=[(34849,[824,28731],[30184,34220]),(223,[24,166],[94,96]),
      (9883,[289,9122],[113,9298]),(229,[52,97,189],[16,133])]
for (p,q),expected in zip(covers[0],want):
    n,A=data[active_primes.index(p)]
    m,B=data[active_primes.index(q)]
    g=gcd(n,m)
    assert (g,sorted({a%g for a in A}),sorted({b%g for b in B}))==expected
D=((6,{0,1}),(15,{0,1}),(10,{5,6}))
def sat(tt):
    return [q for q in range(lcm(*(n for n,_ in tt))) if all(q%n in A for n,A in tt)]
assert all(sat(tt) for tt in combinations(D,2)) and not sat(D) and 0 in sat(D[:2])
print("direct quartic/full graph 63/62/54; unique minimum and corrected residues; triple obstruction")


# Bracket the left endpoint once, then enumerate by the Farey successor
# rather than recursively exploring both Stern-Brocot branches.
def interval(lo,hi,S,Q):
    a=lo//S
    if lo%S==0:
        x,y=a*Q-1,Q
        u,v=a,1
    else:
        x,y=a,1
        u,v=a+1,1
        while y+v<=Q:
            L=lo*y-S*x
            R=S*u-lo*v
            if L>R:
                k=(Q-y)//v
                if R:
                    k=min(k,(L-1)//R)
                x,y=x+k*u,y+k*v
            else:
                k=min((Q-v)//y,R//L)
                u,v=u+k*x,v+k*y
            assert k>=1
    while u*S<=hi*v:
        yield u,v
        k=(Q+y)//v
        x,y,u,v=u,v,k*u-x,k*v-y


def sweep(C,W,Z):
    total=checked=0
    hits=[]
    B=1
    while B<=Z:
        S=4*B*B
        lo=isqrt((C*B*B-W*W)*(S//B)**2)
        hi=isqrt(C*S*S)+1
        for a,z in interval(lo,hi,S,min(2*B-1,Z)):
            total+=1
            if z<B: continue
            D=C*z*z-a*a
            if 0<D<=W*W:
                checked+=1
                if isqrt(D)**2==D:
                    hits.append((a,z,isqrt(D)))
        B*=2
    return total,checked,hits


for S in (6,17):
    for lo,hi,Q in ((0,12,6),(2,3,10),(1,1,20),(3,3,8),(6,6,5),(0,0,1)):
        ref={(a,b) for b in range(1,Q+1) for a in range((lo*b+S-1)//S,hi*b//S+1) if gcd(a,b)==1}
        check=list(interval(lo,hi,S,Q))
        assert len(check)==len(set(check)) and set(check)==ref
C=(3**540+5**270+7986363-3**113-5**200)//(441*39929)
assert sweep(C,2**212,2**1024)==(170454,59053,[])
assert isqrt(C-2**424)>2370+2**415 and C-2370*(isqrt(C)+1)>2**831
assert (4,1,17) in sweep(305,17,32)[2] and not sweep(21,4,64)[2]
print("independent full Farey-successor sweep 170454/59053/0 with inclusive height cap")

# Direct local checks for the three p^2 progression cases of #1810.
for p in (7,11,19,23):
    for v in (0,1,2):
        h=p**v
        # Q1=u, Q2=p^2u-h. At v=2 replace Q2 by u-h/p^2.
        q2=lambda u: u-h//(p*p) if v==2 else p*p*u-h
        if v==0:
            assert all(q2(u)%p for u in range(p))
        elif v==1:
            assert all(q2(u)%p==0 and q2(u)%(p*p) for u in range(p*p))
        else:
            assert sum(u%p==0 or q2(u)%p==0 for u in range(p))==2
        # Inert p^2 stripping gives a bijection of signed ordered reps.
        for u in range(1,44):
            def r2(n):
                return sum(2 if y else 1 for x in range(-isqrt(n),isqrt(n)+1)
                           if (y:=isqrt(n-x*x))**2==n-x*x)
            assert r2(p*p*u)==r2(u)
print("large-inert progression local cases and representation stripping")


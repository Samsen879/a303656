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


A=literals(1806,{"E","S","pairs","pick"})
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

def W(z):
    return 100*z**4+36*z*z+5

live=masks
for (p,n,want),(q,m,want2),number in A["pairs"]:
    got=[]
    for p0,n0,ref in ((p,n,want),(q,m,want2)):
        step=power(BASE,S,p0)
        x=power(BASE,E,p0)
        x0=x
        rows=[]
        for t in range(n0):
            if W(x[1]*pow(5,-1,p0)%p0)%p0==0:
                rows.append(t)
            x=mul(x,step,p0)
        assert x in (x0,tuple(-a%p0 for a in x0)) and rows==ref
        assert power(step,2*n0,p0)==(1,0)
        assert all(power(step,2*n0//v,p0)!=(1,0) for v in factors(n0))
        got.append(rows)
    g=gcd(n,m)
    assert not {a%g for a in got[0]}&{b%g for b in got[1]}
    bits=(1<<active_primes.index(p))|(1<<active_primes.index(q))
    new=[x for x in live if (x&bits)!=bits]
    assert len(live)-len(new)==number
    live=new
assert not live
print("five exact direct-Z CRT conflicts clear all 32 masks")

def strip_u(j):
    den=1
    for p in (2,3,5,11,23):
        m=p
        while coord(j,m)[0]==0: m*=p
        den*=m//p
    return den

for k,js in A["pick"].items():
    lhs,rhs=0,0
    for j in js:
        assert j%(2**k)==0 and (j//2**k)%2 and (d//64)%(j//2**k)==0
        D=strip_u(j)
        u,rr=divmod(coord(j,3036*D)[0],D)
        assert not rr and gcd(u,3036)==1
        rhs^=int(((-1)**(u%4==3))*prod(leg(u,p) for p in (3,11,23))==-1)
        lhs^=sum((leg(coord(j,p)[0]*pow(D,-1,p),p)<0)<<i for i,p in enumerate(active_primes))
    assert all((lhs&mask).bit_count()%2!=rhs for mask in masks)
assert [t for t in range(128) if ((E+S*t)//64)%128==0]==[111]
print("distinct U_j certificate on 127 of 128 residues")

# Direction arithmetic using the integer-line window and actual gcds.
rho=prod(Fraction(p-1,p) for p in primes(4096) if p>=7 and p%4==3)
assert rho>Fraction(1,4)
assert 216**2*8<612**2 and Fraction(10**7,1224)>4096
assert Fraction(4095,4)>32+106

def bad_inert(x):
    return {p for p in factors(abs(x)) if p%4==3}

s,t=3**8+1,3**10+5**18
H=(t-s)//4
for r,y0,want in ((71,54,(102,95,92,4)),(179,0,(104,98,94,4))):
    totals=[0]*4
    for a,b in product(range(193,1000,216),range(216000,217000,216)):
        if gcd(a,b)!=1: continue
        C=(H-b*y0)//216
        v=C*pow(b,-1,a)%a
        u=(C-b*v)//a
        shift=-(u//b)
        u,v=u+b*shift,v-a*shift
        vals=[]
        for k in range(53):
            x,y=216*(u+b*k),y0+216*(v-a*k)
            n=s+(x+a)**2+(y+b)**2
            assert n%216==r and n-t==(x-a)**2+(y-b)**2
            vals.append(n)
            if 1400000000000000000<n<=2050000000000000000:
                bad=bad_inert(gcd(x+a,y+b))|bad_inert(gcd(x-a,y-b))
                totals[0]+=1
                totals[1]+=7 not in bad
                totals[2]+=not bad
                totals[3]+=sum(p>7 for p in bad)
        assert vals[-1]>vals[-2]>2050000000000000000
    assert tuple(totals)==want
print("fixed small-prime product and both actual direction endpoints")

# Rational source switching by the norm-one field arithmetic and
# exact Gaussian Euclidean using rational nearest quotients.
C=(3**540+5**270+7986363-3**113-5**200)//(441*39929)
N=C-2370**2
x=pow(2,(N-1)//4,N)
a,b=N,min(x,N-x)
while b*b>N: a,b=b,a%b
y=isqrt(N-b*b)
assert b*b+y*y==N
B=next(z for z in (b,y) if z%2==0)
L=[]
for v in (B,2370):
    r=(C+v*v+1)//2
    assert r*r-C==(r-1)**2+v*v
    L.append(r*r-C)
assert [x.bit_length() for x in L]==[1663,1662] and gcd(*L)==8
assert all(gcd(C,x)==1 and isqrt(x//8)**2!=x//8 for x in L)

C=153
alpha=(Fraction(141,156),Fraction(17,156))
def kmul(x,y):
    a,b=x
    c,d=y
    return (a*c+C*b*d,a*d+b*c)
def norm(x):
    return x[0]**2-C*x[1]**2
assert norm(alpha)==-1
for B in (4,6):
    h=((C+B*B+1)//2,1)
    u,v=kmul(alpha,h)
    X,Y=u/v,1/v
    assert X*X+norm(h)*Y*Y==C
    a,b=kmul((X,1),(h[0],-h[1]))
    assert (a/(Y*norm(h)),b/(Y*norm(h)))==alpha

def gm(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c
def gn(x): return x[0]**2+x[1]**2
def gquo(x,y):
    a,b=gm(x,(y[0],-y[1]))
    return Fraction(a,gn(y)),Fraction(b,gn(y))
z,g=(141,156),(17,0)
while g!=(0,0):
    q=tuple(round(v) for v in gquo(z,g))
    r=gm(q,g)
    z,g=g,tuple(a-b for a,b in zip(z,r))
assert gn(z)==17
w=gquo((141,156),gm(z,z))
assert all(v.denominator==1 for v in w) and sorted(map(abs,w))==[3,12]
for C,c,A,Z,W in ((305,6,4,1,17),(41,6,32,5,1)):
    N=C-c*c
    assert A*A-C*Z*Z==-W*W
    V=A+c*Z
    U=c*V+N*Z
    assert U*U-C*V*V==N*W*W and gcd(U,V,W)==1
    assert ((U-c*V)//N,V-c*((U-c*V)//N))==(Z,A)
C=305
x=isqrt(C)
u,v,a=0,1,x
seq=[]
for _ in range(4):
    u=a*v-u
    v=(C-u*u)//v
    a=(x+u)//v
    seq.append(a)
assert seq==[2,6,2,34] and (u,v)==(17,1)
print("source switches, shared denominator 17, and even-period 305")


# Check the sign branch with N sharing the denominator.
C,c,N,A,Z,W=41,6,5,4,1,5
assert A*A-C*Z*Z==-W*W and (A+c*Z)%N==0
A=-A
V=A+c*Z
U=c*V+N*Z
assert (U,V,W)==(17,2,5) and gcd(U,V,W)==1
assert U*U-C*V*V==N*W*W
print("shared N denominator sign choice yields (17,2,5)")

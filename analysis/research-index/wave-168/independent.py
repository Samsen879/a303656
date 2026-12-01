"""Independent direct-quartic, full-product, and original-phase audits."""
import ast
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,prod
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


A=literals(1799,{"E","S"})
stmt=next(n for n in ast.parse((ROOT/'sources/1799/verify.py').read_text()).body
          if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='MASK')
A['MASK']=int(*(ast.literal_eval(arg) for arg in stmt.value.args))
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


piv={}
def insert(x,b):
    while x:
        i=(x&-x).bit_length()-1
        if i not in piv:
            piv[i]=(x,b)
            return True
        y,k=piv[i]
        x,b=x^y,b^k
    assert b==0
    return False


for p in active_primes[:-1]:
    insert(row(p),0)
assert len(piv)==671 and insert(row(5),1) and len(piv)==672
mask=0
for i in reversed(range(672)):
    x,b=piv[i]
    mask|=(b^((mask&x).bit_count()%2))<<i
assert mask==A["MASK"] and mask.bit_count()==336
assert (mask&row(504821)).bit_count()%2==1
assert coord(E,5)[1]==3 and coord(S,5)==(1,0)
print("direct quartic/full Pell coset: active",len(active_primes)-1,"rank 671/672; solved mask weight 336; conflict",active_primes[-1])
print('active roster SHA-256',sha256(','.join(map(str,active_primes)).encode()).hexdigest())


# Literal ranks using direct remainders of the single complete product,
# independently of the frozen product/remainder tree implementation.
C=(3**540+5**270+7986363-3**113-5**200)//(441*39929)
groups={}
freq=Counter()
for k,s in product((1,39929),(1,21)):
    N=k*s*s*C
    a0=isqrt(N)
    u,v=0,1
    x0,x,y0,y=0,1,1,0
    for _ in range(1024):
        q=(a0+u)//v
        x0,x=x,q*x+x0
        y0,y=y,q*y+y0
        g=gcd(x,s*y)
        K=(k,x//g,s*y//g)
        L=K[1]**2-k*C*K[2]**2
        assert gcd(L,C)==1 and groups.setdefault(K,L)==L
        freq[K]+=1
        u=q*v-u
        v=(N-u*u)//v
assert Counter(freq.values())=={1:3074,2:511}
vals=[abs(x) for x in groups.values()]
P=prod(vals)
small=prod(q for q in pr if q<=100000)


def clear(x,base):
    while (d:=gcd(x,base))>1:
        x//=d
    return x


sizes=[]
for v in vals:
    r,rem=divmod(P%(v*v),v)
    assert not rem
    share=gcd(v,r)
    rough=clear(clear(v,share),small)
    assert rough!=isqrt(rough)**2
    sizes.append(rough.bit_length())
assert (len(sizes),min(sizes),max(sizes))==(3585,348,429)
a=12*62*211
b=30
assert (a*a-b*b)%77==0 and (gcd(a-b,77),gcd(a+b,77))==(7,11)
assert [x*x-154*y*y for x,y in ((12,1),(62,5),(211,17))]==[-10,-6,15]
print("3585 direct full-product gcds; all private rough parts nonsquare; exact 77 three-row control")


def W(z):
    return 100*z**4+36*z*z+5


q1,q2=95441,126457
adds=[]
for q,t0,z0,v0 in ((q1,457,1216052983,74681),(q2,1136,14668478797,53143)):
    b=power(BASE,S,q)
    a=power(BASE,E,q)
    init=a
    got=[]
    # Work in gamma^E<gamma^S>, evaluate W on the original Z coordinate.
    for t in range(1193):
        if W(a[1]*pow(5,-1,q)%q)%q==0:
            got.append(t)
        a=mul(a,b,q)
    assert a==init and b!=(1,0)
    z=coord(E+S*t0,q*q)[1]
    assert z==z0 and W(z)%(q*q)==v0*q
    adds.append(got)
assert adds==[[457,561],[1136]] and not (set(adds[0])&set(adds[1]))


def jacobi(a,n):
    a%=n
    sign=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): sign=-sign
        if a%4==n%4==3: sign=-sign
        a,n=n%a,a
    return sign if n==1 else 0


def phase_row(e,i,a,m):
    assert (E+S*a)%e==S*m%e==0
    if i==0:
        assert ((E+S*a)//e)%2==1 and (S*m//e)%2==0
    value=coord(e)[i]
    for p in ((2,5) if i else (2,3,5,11,23)):
        while value%p==0: value//=p
    return (leg(value,q1),leg(value,q2),jacobi(5 if i else 3036,value))


rows=[phase_row(2,1,0,1),phase_row(21,1,0,1),
      phase_row(64,0,0,2),phase_row(128,0,1,4)]
assert rows==[(1,-1,-1),(-1,1,-1),(-1,-1,-1),(-1,1,-1)]
assert tuple(prod(row[i] for row in rows[:3]) for i in range(3))==(1,1,-1)
print("direct original Z phase addresses",adds,"two actual odd valuations and phase rows")


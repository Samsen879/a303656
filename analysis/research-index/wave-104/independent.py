from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from itertools import product
from math import ceil, floor, gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

def source(name):
    with redirect_stdout(StringIO()):
        return run_path(name)

original=source("sources/pr-765/verify.py")
early=source("sources/pr-946/verify.py")
C,U,W=original["C"],original["U"],original["V"]
P,G,R=original["P"],original["G"],original["R"]
K=C-U*R
Q=P//127
D=16*Q*Q
assert C-W*R==U and D==early["D"] and K==early["K"]
assert G==early["G"]==8*(3*P)**2 and P==127*103*131*151
labels=((C,C),(C-U*(R-1),C-W*R),(C-U*R,C-W*(R-1)))
assert labels==((C,C),(K+U,U),(K,U+W))
print("Literal exponent pairs",labels)

def res(mu,m):
    mod=G*m
    h,h1,h2=[(pow(3,a,mod)+pow(5,b,mod))%mod for a,b in labels]
    dx=[divmod((h-z)%mod,G) for z in (h1,h2)]
    assert all(r==0 for q,r in dx)
    return tuple((D*mu+q)%m for q,r in dx)

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def local(x,p):
    v=0
    while x and x%p==0:
        x//=p
        v+=1
    return v,x

def chi(x,p):
    x %= p
    return 0 if not x else (1 if x in {a*a%p for a in range(p)} else -1)

locs=103,131,151
mods=64,27,103,127,131,151
L=lcm(*mods)
mus=[(2+L*k)**2+179**2 for k in (0,1)]
assert mus==[32045,199924424027428862852141]
assert G*D*mus[0]==early["gap"]
assert G*D*((2+L*2**100)**2+179**2)<2**512<5**513 and C>513
assert all(prime(p) and p%4==3 for p in (3,103,127,131,151))
for mu in mus:
    assert tuple(D*mu%m for m in mods)==(16,2,0,73,0,0)
    assert all(res(mu,p)==tuple((D*mu+original["delta"](i,p))%p for i in (0,1))
               for p in (64,25,103,131,151))
for p,ref,n in ((103,(94,20),52),(131,(130,39),66),(151,(60,72),76)):
    assert D%(p*p)==0
    a,b=res(32045,p)
    assert (a,b)==ref
    q=b*pow(a,-1,p)%p
    dirs=sum(chi(1+s*s,p)==chi(q,p) for s in range(p))+(chi(q,p)==1)
    assert dirs==n
    assert chi(q,p)==(1 if p==103 else -1)
    # Check all actual normalized coordinate residues, not just one example.
    X=[(x,y) for x,y in product(range(p),repeat=2) if (x*x+y*y)%p==a]
    Y=[(x,y) for x,y in product(range(p),repeat=2) if (x*x+y*y)%p==b]
    determinants={(x*v-y*u)%p for (x,y),(u,v) in product(X,Y)}
    assert (0 in determinants)==(p==103)
    for (x,y),(u,v) in product(X,Y):
        re,im=(x*u+y*v)%p,(x*v-y*u)%p
        if p in (131,151):
            assert re and im
    print("Rank",p,(0,a,b),q,chi(q,p),dirs,"det-unit",0 not in determinants)
assert (D%131**2,D%151**2)==(0,0)
assert [36-(3**a+5**b) for a,b in ((2,2),(0,2),(2,0))]==[2,10,26]

def dirgate(d,k,ps,rho):
    v,u=local(d,5)
    return (d%8==5 and v==1-k and chi(u,5)==1-2*k
            and all(chi(d,p)==chi(rho[p],p) for p in ps))

def defect(e,k,ps,rho):
    v,u=local(e,5)
    return (e%8==1 and v%2==1-k and chi(u,5)==1
            and all(chi(e,p)==chi(rho[p]-1,p) for p in ps))

reps={}
for x,y in product(range(1,38),repeat=2):
    n=x*x+y*y
    if n<=1405 and all(n%(d*d) for d in range(2,isqrt(n)+1)):
        reps.setdefault(n,tuple(sorted((x,y))))
for k,mu in enumerate(mus):
    assert res(mu,64)==(20,9) and res(mu,25)==((5,9) if k==0 else (19,23))
    rho={p:(lambda a,b:b*pow(a,-1,p)%p)(*res(mu,p)) for p in locs}
    assert list(rho.values())==[55,92,122]
    ds=[min(d for d in reps if dirgate(d,k,ps,rho)) for ps in (locs[1:],locs)]
    es=[next(e for e in range(1,1346) if defect(e,k,ps,rho)) for ps in (locs[1:],locs)]
    assert (ds,es)==(([1405,1405],[105,1345]) if k==0 else ([157,373],[1,321]))
    print("Direction/defect gates",k,[(d,reps[d]) for d in ds],es)

def minimum_tests():
    norms={}
    for x,y in product(range(-12,13),repeat=2):
        N=x*x+y*y
        if 0<N<=128:
            norms.setdefault(N,[]).append((x,y))
    tests=0
    for A,B in product(norms,repeat=2):
        bests={}
        for (a,b),(c,d) in product(norms[A],norms[B]):
            x,y=c*a+d*b,d*a-c*b
            g=gcd(A,x,y)
            den=A//g
            defect0=(x//g)**2+(y//g)**2-den*den
            assert defect0*A==den*den*(B-A)
            bests[den]=defect0
        common=gcd(A,B)
        b=A//common
        sf=prod(p for p in range(2,b+1) if prime(p) and local(b,p)[0]%2)
        target=isqrt(b*sf)
        assert target*target==b*sf and min(bests)==target
        assert bests[target]==((B-A)//common)*sf
        for p in range(2,max(A,B)+1):
            if not prime(p):
                continue
            a,b=local(A,p)[0],local(B,p)[0]
            v=(max(0,a-b)+1)//2
            exponents={local(den,p)[0] for den in bests}
            assert exponents==(set(range(v,a+1)) if p%4==1 else {v})
        tests+=1
    assert tests==len(norms)**2
    print("Minimum denominator, split range, 2-adic fixed parity",tests,"norm pairs")

minimum_tests()
assert ((3*2-4*(-1))//5,(4*2+3*(-1))//5)==(2,1)
assert all((3*x-4*y)%5 or (4*x+3*y)%5 for x,y in ((1,0),(-1,0),(0,1),(0,-1)))
print("Fixed ratio (3+4i)/5: norm-1 integer miss, norm-5 integral orientation")
mu=mus[0]
rows=[]
for p in range(2,10001):
    if not prime(p) or all(res(mu,p)):
        continue
    a,b=res(mu,p**6)
    assert a and b
    rows.append((p,local(a,p)[0],local(b,p)[0]))
assert rows==[(2,2,0),(5,1,0),(13,1,1),(29,1,0)]
print("Native nonzero valuations through 10000",rows)

with TemporaryDirectory(prefix="wave104-") as tmp:
    exe=Path(tmp)/"batch"
    run(["cc","-O2","batch-gcd.c","-lgmp","-o",str(exe)],check=True)
    out=run([str(exe),*map(str,(C,K,U,W,G,G*D*mu))],capture_output=True,text=True,check=True).stdout
lines=out.splitlines()
S=int(lines[0].split()[1])
GCDs=[tuple(map(int,row.split())) for row in lines[1:]]
assert GCDs==[(3,-1,52,13),(3,1,290,1),(5,-1,116,1),(5,1,26,13)]
F0,rem=divmod(S,13)
assert rem==0 and F0.bit_length()==908
assert sha256(str(F0).encode()).hexdigest()=="a0a55906575a42c57bab5d339510683dba77d36086a11488a13b822f630a435f"
a,b=res(mu,S)
assert a==b and gcd(a,S)==13
a,b=res(mu,9*751)
assert a==b and gcd(a,9*751)==gcd(F0,9*751)==1
Z=5*29*9*751*F0
rho={p:(lambda a,b:b*pow(a,-1,p)%p)(*res(mu,p)) for p in locs}
j=next(j for j in range(1,48) if defect(j*Z,0,locs,rho))
E=j*Z
assert j==47 and E.bit_length()==933
print("Exact full batch gcd S",S)
print("Short modulus extractions",GCDs)
print("Defect",j,E.bit_length(),sha256(str(E).encode()).hexdigest())

def ln_tail(x):
    r=F(x-1,x+1)
    t=r
    s=F(0)
    for j in range(80):
        s+=2*t/(2*j+1)
        t*=r*r
    return s,s+2*t/(161*(1-r*r))

L2,H2=ln_tail(2)
def binary_log(n):
    k=n.bit_length()-1
    l,h=ln_tail(F(n,1<<k))
    return k+l/H2,k+h/L2
a,b=binary_log(5)
u,v=binary_log(3)
loE,hiE=binary_log(E)
loG,hiG=binary_log(26*G)
lo=(C*a-(K+U)*v+loE-1)/2
hi=(C*b-(K+U)*u+hiE-1)/2
caplo,caphi=C*a+1-hiG,C*b+1-loG
assert floor(lo)==floor(hi)==7438339405218720462491
assert ceil(caplo)==ceil(caphi)==46871357944725056243735
assert floor(caplo-hi)==floor(caphi-lo)==39433018539506335781242
print("Outward binary bounds and exact floor gap",floor(lo),ceil(caphi),floor(caplo-hi))

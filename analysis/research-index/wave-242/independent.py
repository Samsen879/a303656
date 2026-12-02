"""Independent local digit, dyadic quotient and finite-field norm arithmetic."""
from ast import Assign, Call, literal_eval, parse
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path

def val(x,p):
    e=0
    while x%p==0:
        e+=1
        x//=p
    return e

def kernel(a,p,e):
    x=a%p**e
    if not x:
        return F(1) if e%2==0 else F(1,p)
    return F(p+1,p) if val(x,p)%2==0 else F(0)
# Count all physical targets for an exact two-lift posterior; also
# average exceptional factors by a different finite uniform lift.
for p in (3,7):
    for r in (2,3):
        for a in range(p**r):
            assert sum(kernel(a+p**r*j,p,r+2) for j in range(p*p))/p**2==kernel(a,p,r)
    post=(1,1+p)
    dead=[t for t in range(p*p) if all(kernel(t-s,p,2)==0 for s in post)]
    assert len(dead)==p-2 and all((t-1)%p==0 for t in dead)
L=2940465204810
assert L==2*3**2*5*7*29*271*379*1567
p=20771
assert (val(pow(3,p-1,p**3)-1,p),val(pow(5,p-1,p**3)-1,p))==(1,2)
p=23
step=22*9*(43*59*127)**2*p
d=[(pow(b,L*step,p**3)-1)%p**3 for b in (3,5)]
assert d==[8*p*p,12*p*p]
s0=3**10+5**8
n=1339546211
M=216*prod((7,19,31,11,71,379,271,1567,163,811,431,827,2287))*(43*59*127)**3
mods=(M,p*p)
targets=(n,s0+p)
Q=prod(mods)
target=sum(y*(Q//m)*pow(Q//m,-1,m) for y,m in zip(targets,mods))%Q
for x,y in product(range(p),repeat=2):
    z=s0+3**10*d[0]*x+5**8*d[1]*y
    assert (target-z)%p**2==p
assert 3**10*d[0]%p**3
print("flat multiplier, extinction count and native subfiber verified")

assert 12288*3145728==38654705664
S=(pow(3,92378,256)+pow(3,22610,256))%256//2
assert S==25
def chi(f):
    return (-1)**((f*f-1)//8)
orders=(3,5,7,11,13,17,19)
primes=(73,1181,29,5501,53,956353,5301533)
assert gcd(2,prod(orders))==1
for f in range(1,128,2):
    vals=[(pow(f*pow(3,k,128),2,128)+pow(S*pow(f*pow(3,k,128),-1,128),2,128))%128
          for k in (0,1)]
    assert vals==([114,50] if chi(f)==1 else [50,114])
    for L in range(128):
        phases=[k for k,w in enumerate(vals) if (L+w)%128==54]
        assert bool(phases)==(L in (4,68))
        if phases:
            assert (-1)**phases[0]==(1 if L==68 else -1)*chi(f)
for p,l in zip(primes,orders):
    for f in (1,3,5,7,9):
        for d in (-1,1):
            wanted={f*f*pow(9,k,p)%p for k in range(2*l) if (-1)**k==d*chi(f)}
            assert len(wanted)==l
            assert all(chi(f)*pow(f,2*l,p)%p==d*pow(z,l,p)%p for z in wanted)
print("opposite-boundary necessary windows and all seven quotient signs verified")

def literals(path):
    data={}
    for s in parse(Path(path).read_text()).body:
        if isinstance(s,Assign) and len(s.targets)==1:
            k=getattr(s.targets[0],"id",None)
            if k=="J":
                data[k]=literal_eval(s.value.args[0].value)
            if k in ("u","v","w","z"):
                data[k]=literal_eval(s.value.args[0])
    return data
Fv=literals("sources/2104/verify.py")
J=Fv["J"]
A,V,B,Z=[Fv[k] for k in ("u","v","w","z")]
t=5**10
from math import comb
G=[comb(27,i)*t**(27-i)-(comb(20,i)*t**(20-i) if i<=20 else 0) for i in range(28)]
G[0]+=3**540-3**113+7986363
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c
def add(*rows):
    return [sum(r[i] for r in rows if i<len(r)) for i in range(max(map(len,rows)))]
assert add(mul(A,A),mul(V,V),[0]+mul(B,B),[0]+mul(Z,Z))==J
assert J[0]%2==0 and J[1]%2
assert F(J[0],J[-1])>0
def rem(a,b,p):
    a=[x%p for x in a]
    while len(a)>=len(b):
        pos=len(a)-len(b)
        k=a[-1]*pow(b[-1],-1,p)%p
        for j,v in enumerate(b):
            a[pos+j]=(a[pos+j]-k*v)%p
        a.pop()
    return a+[0]*(len(b)-1-len(a))
def det(a,p):
    d=1
    for k in range(len(a)):
        j=next(i for i in range(k,len(a)) if a[i][k]%p)
        if k!=j:
            a[k],a[j]=a[j],a[k]
            d=-d
        x=a[k][k]
        d=d*x%p
        for i in range(k+1,len(a)):
            f=a[i][k]*pow(x,-1,p)%p
            a[i]=[(z-f*w)%p for z,w in zip(a[i],a[k])]
    return d
def norm_mod(a,b,p):
    cols=[rem([0]*j+a,b,p) for j in range(len(b)-1)]
    return det(list(map(list,zip(*cols))),p)
p=37
ap,am=[[a+s*6*v for a,v in zip(A,V)] for s in (1,-1)]
bp,bm=[[a+s*6*v for a,v in zip(B,Z)] for s in (1,-1)]
v1=norm_mod([-x for x in mul(mul(G,bp),bm)],ap,p)
v2=norm_mod([0]+[-x for x in mul(mul(G,ap),am)],bp,p)
assert pow(v1,18,37)==pow(v2,18,37)==36
print("independent multiplication norm vetoes at 37",v1,v2)

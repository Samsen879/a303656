"""Alternate rational Pell-ring, residue, and native integer-window checks."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from json import loads
from math import gcd, isqrt, lcm
from pathlib import Path

source=Path("sources/1606/frozen_orbit.py").read_text()
constants={}
for node in parse(source).body:
    if isinstance(node,Assign) and isinstance(node.targets[0],Name):
        key=node.targets[0].id
        if key in {"R","M","K","T"}:
            constants[key]=literal_eval(node.value)
R,M,K,T=(constants[key] for key in ("R","M","K","T"))
origin=Path("receipts/nine-and-47.stdout").read_text()
assert f"R = {R}\n" in origin and f"M = {M}\n" in origin
a,b,s,h,d0=2977540,595508,780987795287,4019400,77
t,A,lam,mu=F(53,12),F(-120435875,72),F(-9686810,3),5455555
step=2*h*203**2
assert step==331270909200 and h%9==step%9==0
derivative=-400*t/(t*t-11)**2
assert mu==lam+1000*b*b/(derivative*A)
assert ((t*mu+A)*h/d0,F(mu*h,d0))==(1170462195875,284779971000)
dp,dq=(t*mu+A)*step/d0,F(mu*step,d0)
assert dp.denominator==dq.denominator==1
assert gcd(int(dp),int(dq),203**2)==203**2
assert a*step%1276000==0 and step%2==0

C1=int(12*72*A)
G=abs((6*C1*h)**2*(1+250*h*h)-(3*C1*h*(mu-lam))**2)
G=int(G)
R0=abs((7*a*b-48*s)**2*(s*s-b*b)-250*b*b*(7*a*b*h)**2)
mod=lcm(7*1276000,7*R0,864*d0*G)
assert G and R0 and R>2**200

def fermat_pow(e,m=None):
    def matmul(a,b):
        out=tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
        return tuple(x%m for x in out) if m else out
    step=(39480499,250*2496966,2496966,39480499)
    out=(1,0,0,1)
    for digit in bin(e)[2:]:
        out=matmul(out,out)
        if digit=="1":
            out=matmul(out,step)
    return out[0],out[2]

def value(u,v,offset):
    z=2*u*v
    x=h+step*offset
    assert z%7==0
    X,Y=24*(z//7)+a*(v+x),b*u+s
    W=v*(2*u+lam)+mu*x
    p,q=((t*W+A*(v+x))/d0,W/d0)
    assert p.denominator==q.denominator==1
    D=2*(X*X+Y*Y)
    gate=D*(200*z*z+36+11*D)-16
    assert D%40==2 and gate%100==0
    assert [gate//100%j for j in (8,5,11,29)]==[1,1,5,7]
    assert (X-Y)%2
    return int(p),int(q),X,Y,gate

u,v=fermat_pow(R+M*K,mod)
p,q,X,Y,_=value(u,v,0)
assert (gcd(p,q,G),gcd(X,Y,R0))==(203,1)
assert G%203==0
for n in range(4):
    pp,qq,xx,yy,_=value(u,v,n)
    assert (pp-p,qq-q,xx-X,yy-Y)==(n*dp,n*dq,n*a*step,0)
    assert gcd(pp,qq,203**2)==203
    assert gcd(xx,yy,2*203)==1

p73=4259**2
assert fermat_pow(M,p73)==(1,0)
u73,v73=fermat_pow(R,p73)
z73=2*u73*v73%p73
assert (1000*z73**4+360*z73*z73+73)%p73==4259*4017
u,v=fermat_pow(144)
for n,want in enumerate((29,87,29,29)):
    p,q,X,Y,Fgate=value(u,v,n)
    assert gcd(p,q)==want and gcd(X+Y,X-Y)==1 and isqrt(Fgate)**2!=Fgate
print("1606/1611 matrix orbit, inherited 9/47 R,M, e73, full residue step, and exact offsets")

# Bivariate symbolic reduction in Q[U,x,V]/(250 V^2-U^2+1).
class Poly(dict):
    def __add__(self,rhs):
        rhs=poly(rhs)
        out=Counter(self)
        out.update(rhs)
        return Poly({p:c for p,c in out.items() if c})
    __radd__=__add__
    def __neg__(self):
        return Poly({p:-c for p,c in self.items()})
    def __sub__(self,rhs):
        return self+-poly(rhs)
    def __mul__(self,rhs):
        rhs=poly(rhs)
        out=Counter()
        for (i,j,k),a in self.items():
            for (x,y,z),b in rhs.items():
                if k+z==2:
                    out[(i+x+2,j+y,0)]+=a*b/250
                    out[(i+x,j+y,0)]-=a*b/250
                else:
                    out[(i+x,j+y,k+z)]+=a*b
        return Poly({p:c for p,c in out.items() if c})
    __rmul__=__mul__
    def __pow__(self,n):
        out=poly(1)
        for _ in range(n):
            out=out*self
        return out
    def parts(self):
        return tuple(Poly({(i,j,0):z for (i,j,k),z in self.items() if k==v}) for v in (0,1))

def poly(x):
    return x if isinstance(x,Poly) else Poly({(0,0,0):F(x)}) if x else Poly()
U,x,V=(Poly({k:F(1)}) for k in ((1,0,0),(0,1,0),(0,0,1)))
Z=2*U*V
W=(2*U+lam)*V+mu*x
P=t*W+A*(V+x)
X=F(24,7)*Z+a*(V+x)
Y=b*U+s
D=2*(X**2+Y**2)
Kz=200*Z**2+36
N=P**2-11*W**2
J=N*D-Kz*W**2
H=2*P*W
H0,H1=H.parts()
Q=H0-H1*V
den=H*Q
E,O=(((P**2+11*W**2)*D+Kz*W**2)*Q).parts()
Ne,No=N.parts()
Je,Jo=J.parts()
jlead=F(1954896651577800000,81000)*x**2-F(35401728032391830449580317631,81000)
olead=F(1097447623981350878600,27)*x
assert F(1954896651577800000,81000)/F(49,360)==500*b*b
pe=F(1,23373000)*(38831616*U**4+26369951771520*U**3
             +62281416863380437984*U**2+147316310290505777120711480*U
             +1257252565219358400000*x**2+89630142443091805076991871556525)
po=F(449440,7)*x*(4393*U+1675576980)
c=-F(241795015783550468750,9)*x
assert -F(241795015783550468750,9)*h==-107985654048933639343750000
checks=[(Ne-F(49,360)*U**4,3,9),(No,2,6),(Je-jlead*U**4,3,11),
        (Jo-olead*U**3,2,8),(den-F(53,375)**2*U**8,7,21),
        (E-den*pe,7,23),(U*(O-den*po)-c*den,7,23)]
for f,du,weight in checks:
    assert all(k==0 and i<=du and 3*i+j<=weight for i,j,k in f)
    assert sum(map(abs,f.values()))<10**100
print("1606/1611 exact sparse Pell-ring expansion, leading residual and irrational constant")

# Uniform counting and rounding constants.
assert all(abs(n)<10**30 for n in [jlead[(0,0,0)],jlead[(0,2,0)],olead[(0,1,0)]])
assert 16*23373000**2*(2*10**20+16)<10**50
assert 2*(3**96*2+10)+1000 < 2**200//4
assert F(1,3)-F(1,32)==F(29,96)

# Independent exact stopping and retained #1592 scoring.
s,j=1209,427
C,U,w=2**(s-1),2**j,3*2**364
eta=F(18480,C)+F(160000*U,C)*(1+2*(s-1)*F(7,10))+F(25000*w*U,C)
eta+=F(50000,U)*(5+2*j*F(7,10))
assert eta<F(9,10)*F(1,2**400)
assert 100+10*2**257-2**(s-5)<-500
assert 7+4*w*w-2**(s-1)<-500
assert 6+6*w*w-2**s<-500
assert eta+3*F(1,2**500)<F(1,2**400) and 2*w*w+217-2**s<-60
rows=loads(Path("sources/1592/slice-totals.json").read_text())
v=[int(row["score"]) for row in rows]
assert [i for i,x in enumerate(v) if x==max(v)]==[71,179]
eps=F(1,10**18)
B=217*F(1188,5)**2
e=3107461996*eps
rhs=(27*B*144*(F(315*372,w)+F(1,2**400)))**8*w**5
assert (e-eps)**24<rhs<e**24
den=3220063*10**15
scores=[F(x,den)+eps+(F(243,250) if i%2 else 1)*e for i,x in enumerate(v)]
ceil18=lambda x:-(-x.numerator*10**18//x.denominator)
assert tuple(map(ceil18,(max(scores[::2]),max(scores[1::2]),sum(scores)/216+eps)))==(
    225004953862798,226889986320740,224205091256709)

def orbit(a,m):
    values={}
    x=1
    while x not in values:
        values[x]=len(values)
        x=x*a%m
    return tuple(values)[values[x]:]

@lru_cache(None)
def r2(n):
    if n<=0:
        return int(n==0)
    total=0
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            ds=(d,) if n==d*d else (d,n//d)
            total+=sum(1 if z%4==1 else -1 for z in ds if z%2)
    return 4*total

kernel=Counter((x*x+y*y)%216 for x in range(216) for y in range(216))
a,b=(orbit(base,1512) for base in (3,5))
labels=[3**c+5**d for c,d in product(range(11),range(8)) if 3**c+5**d<=32768]
for r,raw,cross0,energy0 in [(71,2580096,F(13708,1755),F(2057,15795)),
                              (179,2570832,F(55012,1755),F(4279,31590))]:
    weights=Counter()
    for x,y in product(a,b):
        weights[(x+y)%7]+=kernel[(r-x-y)%216]
    h=F(sum(weights.values()),216*len(a)*len(b))
    H=[h*F(8,7)-F(w,216*len(a)*len(b)) for w in (weights[i] for i in range(7))]
    nz=sum(H[1:])/6
    g=[0]+[v-nz for v in H[1:]]
    assert (h,H[0],nz)==(F(5,6),F(113,126),F(311,378))
    assert sum(x*x for x in g)/7==F(1,567)
    assert sum((x-h)**2 for x in H)/7==F(29,11907)
    actual=range(r+216*((16384-r)//216+1),32769,216)
    V={n:sum(r2(n-t) for t in labels) for n in actual}
    assert sum(v*v for v in V.values())==raw
    W=[n for n in actual if n%7]
    center=sum(g[n%7] for n in W)/len(W)
    assert sum(V[n]*(g[n%7]-center) for n in W)==cross0
    assert sum((g[n%7]-center)**2 for n in W)==energy0
print("1607 independent exact 1209 stop, all 216 scores, and both actual mod-7 controls")

from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt

class K(tuple):
    def __new__(cls,x=0,y=0): return tuple.__new__(cls,(Q(x),Q(y)))
    def __add__(self,v):
        v=v if isinstance(v,K) else K(v)
        return K(self[0]+v[0],self[1]+v[1])
    __radd__=__add__
    def __neg__(self): return K(-self[0],-self[1])
    def __sub__(self,v): return self+-v
    def __rsub__(self,v): return -self+v
    def __mul__(self,v):
        v=v if isinstance(v,K) else K(v)
        x,y=self
        z,t=v
        return K(x*z+y*t,x*t+y*z+y*t)
    __rmul__=__mul__
    def norm(self):
        x,y=self
        return x*x+x*y-y*y
    def __truediv__(self,v):
        v=v if isinstance(v,K) else K(v)
        x,y=v
        return self*K(x+y,-y)*(1/v.norm())
    def __pow__(self,n):
        if n<0: return (K(1)/self)**(-n)
        out=K(1)
        for _ in range(n): out*=self
        return out

W=K(0,1)
R=2*W-1
assert R**2==K(5)
def form(c,den): return [K(x,y)/den for x,y in c]
g1=form([(94,133),(-880,-1756),(5640,7260),(-8800,-17560),(9400,13300)],3)
g2=form([(746,860),(2960,3200),(4440,4560),(2960,2960),(740,740)],1)
g3=form([(-142,-173),(-4344,-6716),(17892,-64842),
         (91224,141036),(-62622,-76293)],361)
G=(g1,g2,g3)
def invariants(g):
    a,b,c,d,e=g
    return (12*a*e-3*b*d+c*c,
            72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3)
I,J=67680*W**2,34905600*W**3
assert all(invariants(g)==(I,J) for g in G)
assert (4*I**3-J**2)/W**6==K(2**17*3**6*5**3*7**2*37)
assert g2[0].norm()==4*61*1879

# K[T]/(T^3-3*I*T+J), coefficients in increasing order.
def mul(a,b):
    c=[K()]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    for j in (4,3):
        c[j-2]+=3*I*c[j]
        c[j-3]-=J*c[j]
    return tuple(c[:3])

def zg(g):
    a,b,c,d,e=g
    return ((3*b*b-8*a*c)/3,4*a/3,K())

z1,z2,z3=map(zg,G)
r,A,B=240*W,-120*W,12*W

# Interpolate values at T=r and T=A+B*sqrt(1110).
def interpolate(x,y,z):
    h=(x-y-(r-A)*z/B)/((r-A)**2-1110*B**2)
    g=z/B-2*h*A
    return y-g*A-h*(A*A+1110*B*B),g,h

m=interpolate(K(26880,53760),
              K(Q(96709120,19),Q(156557440,19)),
              K(Q(-3005312,19),Q(-4851968,19)))
assert mul(m,m)==mul(z1,mul(z2,z3))
assert all((z[0]+r*z[1])!=K() and (z[0]+A*z[1],B*z[1])!=(K(),K())
           for z in (z1,z2,z3))
u,v,h=m
x=u+v*r+h*r*r
y=u+v*A+h*(A*A+1110*B*B)
z=v*B+2*h*A*B
n=y*y-1110*z*z
mi=interpolate(K(1)/x,y/n,-z/n)
assert mul(m,mi)==(K(1),K(),K())
q=mul(mul(z2,z3),mi)
a,b,c,d,e=g1
H=[z1,(4*(b*c-6*a*d)/6,4*b/6,K()),
   ((4*c*c-48*a*e-6*b*d)/18+2*I/9,4*c/18,K(Q(-2,9)))]
gamma=[mul(q,h)[2] for h in H]
assert gamma==form([(1876,3516),(-14768,-19968),(18760,44280)],513)
assert gcd(*(int((513*h).norm()) for h in gamma))==304

def vp(x,p):
    if not x: return float("inf")
    n,d=x.numerator,x.denominator
    e=0
    while n%p==0: n//=p; e+=1
    while d%p==0: d//=p; e-=1
    return e

def red(x,n): return x.numerator*pow(x.denominator,-1,n)%n
def redK(x,n): return K(*(red(v,n) for v in x))

def local(p,j):
    pi=R if p==5 else K(p)
    q=p*p if j is None and p!=5 else p
    def vu(x):
        assert x!=K()
        if p==5:
            e=vp(x.norm(),p)
            a,b=redK(x/pi**e,p)
            return e,int(a+3*b)%p
        e=min(vp(c,p) for c in x)
        a,b=x/pi**e
        if j is None: return e,redK(K(a,b),8 if p==2 else p)
        r,M=j,p
        while not (t:=red(a+b*r,M)):
            r=next(r+k*M for k in range(p)
                   if ((r+k*M)**2-(r+k*M)-1)%(p*M)==0)
            M*=p
        k=vp(Q(t),p)
        return e+k,(t//p**k)%p
    def char(u):
        n=red(u.norm(),p) if isinstance(u,K) else u
        val=pow(n,(p-1)//2,p)
        assert val in (1,p-1)
        return 1 if val==1 else -1
    return vu,char,q

def ev(g,x):
    if x is None: return g[0]
    y=K()
    for c in g: y=y*x+c
    return y

def sign(x,rho):
    a,b=x
    a,b=2*a+b,rho*b
    sg=lambda u:(u>0)-(u<0)
    return (sg(a) or sg(b)) if a*b>=0 else sg(a)*sg(a*a-5*b*b)

# A witness None means (1:0). An integer or fraction x means (x:1).
rows=[
    (2,None,(0,0,0),-1),(3,None,(1,0,1),1),
    (5,None,(0,None,0),1),(7,None,(0,0,1),1),
    (19,5,(0,None,0),1),(19,15,(0,None,6),1),
    (37,None,(2,None,0),1),
    (61,18,(0,Q(1,3),2),1),(61,44,(4,None,2),1),
    (1879,423,(0,1,1),1),(1879,1457,(4,1,0),1)]
for p in {2,3,5,7,19,37,61,1879}:
    assert all(p%d for d in range(2,isqrt(p)+1))
    roots=[j for j in range(p) if (j*j-j-1)%p==0] if p!=5 else []
    assert {j for l,j,_,_ in rows if l==p}==set(roots or [None])

all8=[K(x,y) for x,y in product(range(8),repeat=2)]
units=[z for z in all8 if any(x%2 for x in z)]
sq8={redK(x*x,8) for x in units}

def square(x,p,vu,char):
    if x==K(): return True
    e,u=vu(x)
    return e%2==0 and (u in sq8 if p==2 else char(u)==1)

for a,b,DD in [
    (-60,-210,[s*d for s in (-1,1) for d in (1,2,3,6,7,14,21,42)]),
    (120,4440,[1,6,37,222]),
]:
    for d in DD:
        assert b%d==0
        g=[K(d),K(),a*W,K(),(b//d)*W**2]
        for p in (2,3,5,7,37):
            vu,char,_=local(p,None)
            assert any(square(ev(g,x),p,vu,char) for x in (0,None,W,K(1)/W))

first=g2[0]
out=[]
for p,j,xx,target in rows:
    vu,char,q=local(p,j)
    assert all(square(ev(g,x),p,vu,char) for g,x in zip(G,xx))
    v=ev(gamma,xx[0])
    e,u=vu(first)
    h,w=vu(v)
    if p==2:
        assert (e,h)==(1,3)
        norm8={redK(x*x-first*y*y,8) for x in units for y in all8}
        b=redK(v/(-first)**h,8)
        assert b==K(1,5) and len(norm8)==24 and K(1) in norm8
        value=1 if b in norm8 else -1
    else:
        value=(-1)**((e*h*((q-1)//2))%2)*char(u)**(h%2)*char(w)**(e%2)
    assert value==target
    out.append(value)
for rho in (-1,1):
    assert sign(first,rho)==1
    assert all(sign(ev(g,x),rho)==1 for g,x in zip(G,(0,0,1)))

for d,r,s,z in [(3,5*W,3-W,15-5*W),(-6,W,W**2,13+23*W)]:
    assert z*z==d*r**4-60*W*r*r*s*s+(-210//d)*W**2*s**4
print("local symbols:",out)
print("pairing=-1; two independent rank directions modulo torsion: PASS")


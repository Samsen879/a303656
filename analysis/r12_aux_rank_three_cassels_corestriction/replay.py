from fractions import Fraction as Q
from itertools import product
from math import gcd, inf, isqrt, lcm

class K(tuple):
    def __new__(cls,x=0,y=0): return tuple.__new__(cls,(Q(x),Q(y)))
    def __add__(x,y):
        y=y if isinstance(y,K) else K(y)
        return K(x[0]+y[0],x[1]+y[1])
    __radd__=__add__
    def __neg__(x): return K(-x[0],-x[1])
    def __sub__(x,y): return x+-y
    def __rsub__(x,y): return y+-x
    def __mul__(x,y):
        y=y if isinstance(y,K) else K(y)
        a,b=x
        c,d=y
        return K(a*c+222*b*d,a*d+b*c)
    __rmul__=__mul__
    def norm(x): return x[0]**2-222*x[1]**2
    def __truediv__(x,y):
        y=y if isinstance(y,K) else K(y)
        return x*K(y[0],-y[1])*(1/y.norm())
    def __pow__(x,n):
        if n<0: return (K(1)/x)**(-n)
        z=K(1)
        for _ in range(n): z*=x
        return z

O,one,rho=K(),K(1),K(0,1)
A,B,C=K(740,50),K(52150,3500),K(150,10)
I,J=16*A*A-48*B,-128*A**3+576*A*B
def form(rows,d=1): return [K(x,y)/d for x,y in rows]
g1=form([(1195,80),(-7740,-520),(17300,1160),(-15480,-1040),(4780,320)])
g2=form([(31009,2006),(-689952,-45308),(4605716,303704),
         (-9659328,-634312),(6077764,393176)],676)
g3=form([(4171,280),(44376,2980),(167916,11280),
         (266256,17880),(150156,10080)],6)
G=(g1,g2,g3)
def inv(g):
    a,b,c,d,e=g
    return 12*a*e-3*b*d+c*c,72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
assert all(inv(g)==(I,J) for g in G)
assert (4*I**3-J**2).norm()==2**36*3**8*5**14*7**4

def mul(a,b):
    c=[O]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    for j in (4,3):
        c[j-2]+=3*I*c[j]
        c[j-3]-=J*c[j]
    return tuple(c[:3])
def zi(g):
    a,b,c,d,e=g
    return (3*b*b-8*a*c)/3,4*a/3,O
z1,z2,z3=map(zi,G)
r,M,N=-4*A,2*A,12*C
def pack(x,y,z):
    h=(x-y-(r-M)*z/N)/((r-M)**2-5*N*N)
    k=z/N-2*h*M
    return y-k*M-h*(M*M+5*N*N),k,h
x=K(83160000,Q(16744000,3))
y=K(Q(194441101600,13),Q(13050032000,13))
z=K(Q(90618982400,13),Q(6081948000,13))
m=pack(x,y,z)
assert mul(m,m)==mul(z1,mul(z2,z3))
for f,d,h in ((z1,2,Q(2)),(z2,14,Q(2,7)),(z3,6,Q(2,3))):
    assert f[0]+r*f[1]==d*B*h*h
n=y*y-5*z*z
mi=pack(one/x,y/n,-z/n)
assert mul(m,mi)==(one,O,O)
a,b,c,d,e=g1
H=[z1,(4*(b*c-6*a*d)/6,4*b/6,O),
   ((4*c*c-48*a*e-6*b*d)/18+2*I/9,4*c/18,K(Q(-2,9)))]
q=mul(mul(z2,z3),mi)
gam=[mul(q,h)[2] for h in H]
assert gam==form([(56988,3818),(-164868,-11078),(106176,7116)],351)
den=lcm(*(v.denominator for g in G+(gam,) for x in g for v in x))
assert den==18252 and gcd(*(int((den*x).norm()) for x in gam))==843648
assert g2[0].norm()==Q(403681,2704)

def vp(x,p):
    if not x: return inf
    a,b=x.numerator,x.denominator
    e=0
    while a%p==0: a//=p; e+=1
    while b%p==0: b//=p; e-=1
    return e
def red(x,m): return x.numerator*pow(x.denominator,-1,m)%m
def r2(x,e): return red(x[0],2**((e+1)//2)),red(x[1],2**(e//2))
U=[K(i,j) for i,j in product(range(8),range(4))]
S2={r2(x*x,5) for x in U if int(x[0])%2}
def sq2(x):
    if x==O: return True
    e=vp(x.norm(),2)
    return e%2==0 and r2(x/rho**e,5) in S2

def local(p,rt):
    ram=222%p==0
    q=p if ram or rt is not None else p*p
    def vu(x):
        if ram:
            e=vp(x.norm(),p)
            return e,(x/rho**e)[0]
        e=min(vp(t,p) for t in x)
        a,b=x/K(p)**e
        if rt is None: return e,K(a,b).norm()
        r,m=rt,p
        while not (z:=red(a+b*r,m)):
            r=next(r+j*m for j in range(p) if ((r+j*m)**2-222)%(m*p)==0)
            m*=p
        f=vp(Q(z),p)
        return e+f,Q(z//p**f)
    def ch(x):
        y=pow(red(x,p),(p-1)//2,p)
        assert y in (1,p-1)
        return 1 if y==1 else -1
    def sq(x):
        if p==2: return sq2(x)
        e,u=vu(x)
        return e%2==0 and ch(u)==1
    def hil(x,y):
        if p!=2:
            e,u=vu(x)
            f,v=vu(y)
            return (-1)**((e*f*((q-1)//2))%2)*ch(u)**(f%2)*ch(v)**(e%2)
        x=x/rho**(2*(vp(x.norm(),2)//2))
        y=y/rho**(2*(vp(y.norm(),2)//2))
        squares={K(i,j)**2 for i,j in product(range(16),range(8))}
        coeff=(one,-x,-y)
        for i,c in enumerate(coeff):
            a,b=[coeff[j] for j in range(3) if j!=i]
            if {r2(a*v,7) for v in squares}&{r2(-c-b*v,7) for v in squares}:
                return 1
        return -1
    return sq,hil

def ev(g,x):
    a=O
    for c in g: a=a*x+c
    return a
rows=[
 (2,None,(K(2,5),rho,K(4,1)),1),(3,None,(0,0,0),1),
 (5,None,(rho,0,0),1),(7,None,(0,2,0),1),
 (13,1,(0,1,0),-1),(13,12,(0,0,1),1),(37,None,(0,0,2),1),
 (403681,41269,(0,0,0),1),(403681,362412,(0,2,Q(1,2)),1)]
for p in (2,3,5,7,13,37,403681):
    assert all(p%d for d in range(2,isqrt(p)+1))
    roots=[r for r in range(p) if (r*r-222)%p==0] if 222%p else []
    assert {r for v,r,_,_ in rows if v==p}==set(roots or [None])
for p,r,ts,h in rows:
    sq,hil=local(p,r)
    assert all(sq(ev(g,t)) for g,t in zip(G,ts))
    assert hil(g2[0],ev(gam,ts[0]))==h
def positive(x,sg):
    a,b=x
    b*=sg
    return (a or b)>0 if a*b>=0 else (a>0)==(x.norm()>0)
for sg in (1,-1):
    assert positive(g2[0],sg)
    assert all(positive(ev(g,t),sg) for g,t in zip(G,(0,0,0 if sg==1 else rho)))
assert sum(h==-1 for _,_,_,h in rows)==1

# Elements of L are pairs in the basis (1,sqrt(5)).
def lm(x,y):
    a,b=x
    c,d=y
    return a*c+5*b*d,a*d+b*c
def ld(x,y):
    a,b=y
    v,w=lm(x,(a,-b))
    n=a*a-5*b*b
    return v/n,w/n
SL={(r2(a*a+b*b,5),r2(2*a*b+b*b,5))
    for a,b in product(U,repeat=2) if int(a[0])%2 or int(b[0])%2}
def sqL(x):
    a,b=x
    a,b=a-b,2*b  # integral basis (1,(1+sqrt(5))/2)
    e=min(vp(a.norm(),2),vp(b.norm(),2))
    return e%2==0 and (r2(a/rho**e,5),r2(b/rho**e,5)) in SL

e=(-A/2,C)
reps=[(one,(one,O))]
gens=[(B,(-e[0],-e[1]))]
for x in (K(2),K(5)):
    assert sq2(x*(x*x+A*x+B))
    gens.append((x,(x-e[0],-e[1])))
for x,z in gens:
    reps += [(x*y,lm(z,w)) for y,w in reps[:]]
assert len(reps)==8
assert not any(sq2(x/y) and sqL(ld(z,w))
               for i,(x,z) in enumerate(reps) for y,w in reps[:i])

pi=15+rho
Z=(22-rho,K(2))
W=(42-rho,K(6))
for d,z,want in ((1,(one,O),0),(2,Z,1),(7,W,1)):
    masks=[]
    for bits in product((0,1),repeat=6):
        k=one
        for b,x in zip(bits,(-one,149+10*rho,K(2),K(5),K(7),pi)):
            if b: k*=x
        if any(sq2(x/d) and sqL(ld(v,(k*z[0],k*z[1]))) for x,v in reps):
            masks.append(bits)
    assert len(masks)==32 and {b[-1] for b in masks}=={want}
assert Z[0]**2-5*Z[1]**2==2*(11-rho)**2
assert W[0]**2-5*W[1]**2==7*(6-rho)**2
def cor(z): return lm(z,tuple(K(a,-b) for a,b in z))
assert cor(Z)==tuple(2*x for x in lm((K(11),K(2)),(K(11),K(2))))
assert cor(W)==tuple(42*x for x in lm((K(6),one),(K(6),one)))
assert cor((-e[0],-e[1]))==(K(-350),O)
assert 222%5==2 and 80%25==5
print("PASS: Cassels–Tate -1; rank <= 3; corestriction table")

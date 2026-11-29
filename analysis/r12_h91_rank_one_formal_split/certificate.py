from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, inf, isqrt, lcm

class K(tuple):
    def __new__(cls,x=0,y=0): return tuple.__new__(cls,(F(x),F(y)))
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
A,B,C,pi=K(740,50),K(52150,3500),K(150,10),K(15,1)
Bd=A*A-4*B
assert Bd==20*C*C
I,J=16*A*A-48*B,-128*A**3+576*A*B

def lm(x,y):
    a,b=x
    c,d=y
    return a*c+5*b*d,a*d+b*c

def ld(x,y):
    a,b=y
    u,v=lm(x,(a,-b))
    n=a*a-5*b*b
    return u/n,v/n

def sqQ(x):
    if x<0: return None
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    return F(a,b) if (a*a,b*b)==(x.numerator,x.denominator) else None

def sqK(x):
    a,b=x
    if not b:
        u=sqQ(a)
        if u is not None: return K(u)
        u=sqQ(a/222)
        return None if u is None else K(0,u)
    n=sqQ(x.norm())
    if n is not None:
        for m in (n,-n):
            u=sqQ((a+m)/2)
            if u: return K(u,b/(2*u))
    return None

def sqL(x):
    a,b=x
    if b==O:
        u=sqK(a)
        if u is not None: return u,O
        u=sqK(a/5)
        return None if u is None else (O,u)
    n=sqK(a*a-5*b*b)
    if n is not None:
        for m in (n,-n):
            u=sqK((a+m)/2)
            if u is not None and u!=O: return u,b/(2*u)
    return None

def sc(a,g): return [a*x for x in g]
def add(g,h): return [x+y for x,y in zip(g,h)]
def mul(g,h):
    f=[O]*(len(g)+len(h)-1)
    for i,x in enumerate(g):
        for j,y in enumerate(h): f[i+j]+=x*y
    return f

def inv(g):
    a,b,c,d,e=g
    return (12*a*e-3*b*d+c*c,
            72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3)

def conic(d,z,c,P):
    a,b=z
    x,y,w=P
    assert a*a-5*b*b==d*c*c and x*x-d*y*y==-b*C*w*w
    X,Y,U=[-x,2*d*y,-d*x],[y,-2*x,d*y],[w,O,-d*w]
    v=sc(one/c,Y)
    u=sc(one/b,add(X,sc(-a,v)))
    g=sc(one/d,add(sc(-A/2,mul(U,U)),
        add(sc(a,add(mul(u,u),sc(5,mul(v,v)))),sc(10*b,mul(u,v)))))
    i,j=inv(g)
    scale=j*I/(i*J)
    assert sqK(scale) is not None
    g=sc(one/scale,g)
    assert inv(g)==(I,J)
    return g

def pure(d):
    b=Bd/d
    g=[d-2*A+b,-4*A+4*b,-2*A+6*b,4*b,b]
    assert inv(g)==(I,J)
    return g

Te=(A/2,-C)
Z,W=(22-rho,K(2)),(42-rho,K(6))
S2,S7,S14=(pi*Z[0],pi*Z[1]),(pi*W[0],pi*W[1]),lm(Z,W)
f2=conic(2,S2,pi*(11-rho),(pi*rho,11*pi,one))
f7=conic(7,S7,pi*(6-rho),(pi*K(162,-6),pi*K(6,-6),K(12,1)))
f14=conic(14,S14,(11-rho)*(6-rho),(K(24,-24),K(12,-12),K(18,-1)))
k2,k3=pure(2),pure(3)
h14=conic(6,lm(W,(5*rho/3,K(-10))),35*(6-rho)/3,
          (K(246,-38),K(6,7),K(14,-1)))
h23=conic(42,(6*Te[0],6*Te[1]),C,(rho*C,2*C,K(3)))
h2=conic(21,lm(Z,(5*rho,K(-30))),10*(11-rho),
         (K(10254,494),K(14,4),K(23,7)))
h7=conic(6,lm(W,(5*rho,K(-30))),35*(6-rho),(K(198,9),K(3,-1),one))

def zi(g):
    a,b,c,d,e=g
    return (3*b*b-8*a*c)/3,4*a/3

r,M,N=-4*A,2*A,12*C
def at(g):
    a,b=zi(g)
    return a+b*r,(a+b*M,-b*N)

for g,d,z in ((f2,2,S2),(f7,7,S7),(f14,14,S14),
              (k2,1,(K(2),O)),(k3,1,(K(3),O))):
    u,v=at(g)
    w=ld(v,lm(z,Te))
    s,t=sqK(u/(d*B)),sqL(w)
    assert s is not None and s*s==u/(d*B)
    assert t is not None and lm(t,t)==w

def gamma(g1,g2,g3):
    (u,v),(w,x),(y,z)=map(at,(g1,g2,g3))
    n1,n2=u*w*y,lm(v,lm(x,z))
    m1,m2=sqK(n1),sqL(n2)
    assert m1 is not None and m1*m1==n1
    assert m2 is not None and lm(m2,m2)==n2
    c1,c2=w*y/m1,ld(lm(x,z),m2)
    a,b,c,d,e=g1
    h0,h1=zi(g1)
    H=[(h0,h1,O),(4*(b*c-6*a*d)/6,4*b/6,O),
       ((4*c*c-48*a*e-6*b*d)/18+2*I/9,4*c/18,K(F(-2,9)))]
    out=[]
    for u,v,w in H:
        g=c1*(u+v*r+w*r*r)
        h,k=lm(c2,(u+v*M+w*(M*M+5*N*N),-v*N-2*w*M*N))
        out.append((g-h+(r-M)*k/N)/((r-M)**2-5*N*N))
    return out

def vp(x,p):
    if not x: return inf
    a,b=x.numerator,x.denominator
    e=0
    while a%p==0: a//=p; e+=1
    while b%p==0: b//=p; e-=1
    return e

def red(x,m): return x.numerator*pow(x.denominator,-1,m)%m
def r2(x,e): return red(x[0],2**((e+1)//2)),red(x[1],2**(e//2))
Q2={r2(K(i,j)**2,5) for i,j in product(range(8),range(4)) if i%2}
Q7={K(i,j)**2 for i,j in product(range(16),range(8))}

@lru_cache(None)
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
        f=vp(F(z),p)
        return e+f,F(z//p**f)
    def ch(x):
        z=pow(red(x,p),(p-1)//2,p)
        assert z in (1,p-1)
        return 1 if z==1 else -1
    def sq(x):
        if x==O: return True
        if p==2:
            e=vp(x.norm(),2)
            return e%2==0 and r2(x/rho**e,5) in Q2
        e,u=vu(x)
        return e%2==0 and ch(u)==1
    def hil(x,y):
        if p!=2:
            e,u=vu(x)
            f,v=vu(y)
            return (-1)**((e*f*((q-1)//2))%2)*ch(u)**(f%2)*ch(v)**(e%2)
        c=one,-x/rho**(2*(vp(x.norm(),2)//2)),-y/rho**(2*(vp(y.norm(),2)//2))
        # Primitive norm conic. A unit variable's derivative has valuation <=3.
        for i,z in enumerate(c):
            a,b=[c[j] for j in range(3) if j!=i]
            if {r2(a*v,7) for v in Q7}&{r2(-z-b*v,7) for v in Q7}:
                return 1
        return -1
    return sq,hil

def ev(g,x,z):
    n=len(g)-1
    return sum(a*x**(n-i)*z**i for i,a in enumerate(g))

def positive(x,s):
    a,b=x
    b*=s
    return (a or b)>0 if a*b>=0 else (a>0)==(x.norm()>0)

probes=[K(i) for i in range(60)]+[K(i,j) for i,j in product(range(12),range(1,18))]
def witness(g,sq,h=()):
    for x in probes:
        for c,d in ((x,one),(one,x)):
            a=ev(g,c,d)
            if a!=O and sq(a) and (not h or ev(h,c,d)!=O): return c,d
    raise AssertionError("missing local witness")

@lru_cache(None)
def roots(p):
    return [r for r in range(p) if (r*r-222)%p==0] if 222%p else []

def pairing(G,primes,negative):
    g1,g2,g3=G
    h=gamma(*G)
    den=lcm(*(x.denominator for g in G+(h,) for y in g for x in y))
    c=gcd(*(int((den*t).norm()) for t in h))
    n=g2[0].norm()
    for N in (den*abs(c),n.numerator,n.denominator,int((4*I**3-J**2).norm())):
        N=abs(N)
        assert N
        for p in primes:
            assert all(p%d for d in range(2,isqrt(p)+1))
            while N%p==0: N//=p
        assert N==1
    out=[]
    for p in primes:
        for r in roots(p) or [None]:
            sq,hil=local(p,r)
            X=witness(g1,sq,h)
            for g in (g2,g3): witness(g,sq)
            if hil(g2[0],ev(h,*X))<0: out.append((p,r))
    for s in (-1,1):
        X=witness(g1,lambda x:positive(x,s),h)
        for g in (g2,g3): witness(g,lambda x:positive(x,s))
        assert positive(g2[0],s) or positive(ev(h,*X),s)
    assert out==negative
    return (-1)**len(out)

assert pairing((f2,f14,h14),(2,3,5,7,13,37,403681),[(13,1)])==-1
assert pairing((k2,k3,h23),(2,3,5,7,37,3889843),
               [(2,None),(3,None),(3889843,3022139)])==-1
assert pairing((f2,k3,h2),(2,3,5,7,37,79,131,3889843),
               [(2,None),(3,None),(131,109),(3889843,3022139)])==1
assert pairing((f7,k3,h7),(2,3,5,7,37,3889843),[])==1

def plus(P,Q,a,b,p=0):
    if P is None: return Q
    if Q is None: return P
    x,y=P
    z,w=Q
    if x==z and ((y+w)%p==0 if p else y+w==O): return None
    n,d=(3*x*x+2*a*x+b,2*y) if x==z else (w-y,z-x)
    m=n*pow(d,-1,p)%p if p else n/d
    u=m*m-a-x-z
    v=m*(x-u)-y
    return (u%p,v%p) if p else (u,v)

def times(n,P,add):
    Q=None
    while n:
        if n%2: Q=add(Q,P)
        n//=2
        if n: P=add(P,P)
    return Q

def group(p,a,b):
    assert b*(a*a-4*b)%p
    return [None]+[(x,y) for x,y in product(range(p),repeat=2)
                   if (y*y-x*(x*x+a*x+b))%p==0]

P=K(5),K(375,25)
assert P[1]**2==P[0]*(P[0]**2+A*P[0]+B)
for p,r,n in ((13,1,20),(17,16,16)):
    a,b,x,y=[(int(v[0])+r*int(v[1]))%p for v in (A,B,*P)]
    assert (r*r-222)%p==0 and len(group(p,a,b))==n
    if p==13:
        add31=lambda U,V:plus(U,V,a,b,p)
        assert times(20,(x,y),add31) is None
        assert times(4,(x,y),add31) is not None

assert len(group(31,230,-21000))==24
assert all(times(12,R,lambda U,V:plus(U,V,230,-21000,31)) is None
           for R in group(31,230,-21000))
assert roots(31)==[6,25]
for r,n in ((6,7),(25,14)):
    a,b,x,y=[(int(v[0])+r*int(v[1]))%31 for v in (A,B,*P)]
    add31=lambda U,V:plus(U,V,a,b,31)
    assert times(n,(x,y),add31) is None
    assert all(times(j,(x,y),add31) is not None for j in range(1,n))

def at31(x,r):
    d=lcm(*(t.denominator for t in x))
    a,b=(int(d*t) for t in x)
    e=vp(F(d),31)
    m=31
    for _ in range(e+1):
        r=next(r+j*m for j in range(31) if ((r+j*m)**2-222)%(31*m)==0)
        m*=31
    z=(a+b*r)%m
    assert z%31**e==0
    return (z//31**e)*pow(d//31**e,-1,31**2)%31**2

x,y=times(14,P,lambda U,V:plus(U,V,A,B))
assert [at31(-x/y,r) for r in (6,25)]==[775,682]
print("PASS: Pfaffian 1, rank 1, split logarithms (25,22) at 31")

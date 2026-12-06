from math import gcd, isqrt
from fractions import Fraction as Fr

def N(z):
    return z[0]**2+z[1]**2

def mul(z,w):
    x,y=z
    a,b=w
    return x*a-y*b,x*b+y*a

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def sc(k,z):
    return k*z[0],k*z[1]

def bar(z):
    return z[0],-z[1]

def inv(z,q):
    return sc(pow(N(z),-1,q),bar(z))

def crt(x,m,y,n):
    return x+m*((y-x)*pow(m,-1,n)%n)

Q=103*131*151
P=127*Q
G=72*P**2
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(P+1)//2

def diff(q):
    n=G*q
    h=[(pow(3,a,n)+pow(5,b,n))%n for a,b in
       ((C,C),(K+U,U),(K,U+W))]
    ds=[divmod((h[0]-x)%n,G) for x in h[1:]]
    assert all(rem==0 for _,rem in ds)
    return tuple(d for d,_ in ds)

p,q=19427,23
M=675000972338472822528
r0,s0=23116972699994078524,334106340319952614135
assert diff(q)==(17,4) and 2*4*pow(17,-1,q)%q==14
assert (14*14-2*14)%q==7

L=M*q
B=5*L
R,S=crt(crt(r0,M,14,q),L,4,5),crt(crt(s0,M,0,q),L,0,5)
eps=1-S,R-2
K0=B*N(eps)
c=abs(eps[0]-2*eps[1]-5)
assert c and gcd(gcd(c,2+eps[1]),K0)==1
c0=c
while gcd(c0,K0)>1:
    c0//=gcd(c0,K0)
step=K0*c0
a0=crt(0,K0,-1-eps[1],c0)
assert max(step,a0,N(eps),L)<2**400
assert C>10000 and G<2**64 and max(K+U,U+W)<=C-8

def family(t):
    lam=(a0+step*t,1)
    beta=add(mul((2,1),lam),eps)
    m=N(lam)
    r,s=mul(beta,bar(lam))
    assert m%2 and gcd(gcd(m,r),s)==1
    assert gcd(m,r*r+s*s)==m and gcd(r,s)==1
    assert s and (r-14*m)%q==s%q==0
    assert (r-r0*m)%M==(s-s0*m)%M==0
    assert 100*abs(r-2*m)<m and 100*abs(s-m)<m
    return lam,beta,m,r,s

v0=(34067174218295160770//2,70239850202420745448//2)
vbase=(crt(v0[0],M,1,q),crt(v0[1],M,0,q))
lam,beta,m,r,s=family(100)

def local(k):
    D,E=diff(8*k)
    n=N(v0)
    A=(D//4*pow(n,-1,k)-1)%k
    B=m*m*E-m*r*(D//2)+(2*m*r-r*r-s*s)*n
    c=2 if k%2==0 else 1
    assert B%c==0
    return mul((A,B//c*pow(2*m*s*n//c,-1,k)%k),v0)

qs=(64,27,103,127,131,151)
marks=(16,2,0,73,0,0)
assert tuple(N(local(k))%k for k in qs)==marks
early=add(local(p*p),sc(2,v0))
assert all(x%p==0 for x in early) and any(x%(p*p) for x in early)

# 同余差值下完整运行有理坐标重建。
D,E=[4*L*2**1800+x for x in diff(4*L)]
vres=tuple(x%L for x in mul(vbase,inv(lam,L)))
aim=mul((isqrt(D//4),0),bar(lam))
u=tuple(x+L*((y//m-x)//L) for x,y in zip(vres,aim))
v,w=mul(lam,u),mul(beta,u)
n=N(v)
A=Fr(D,4*n)-1
B=(Fr(E,n)-2*Fr(r,m)*A-Fr(r*r+s*s,m*m))/(2*Fr(s,m))
z=mul((A,B),v)
assert N(add(z,sc(2,v)))-N(z)==D
assert N(add(z,w))-N(z)==E
assert 0<N(z)<D and N(v)%23==1
assert tuple(N(z).numerator*pow(N(z).denominator,-1,k)%k
             for k in qs)==marks
assert N(z).denominator%23==0 and G%23

# 实际 3、5 标签的整数正控。
h=[3**a+5**b for a,b in ((4,3),(0,0),(2,1))]
assert h==[206,2,14]
z,v,w=(-8,-2),(-4,3),(-8,0)
assert sc(25,w)==mul((32,24),v)
assert gcd(25,32*32+24*24)==25 and (h[0]-h[1])%25
assert tuple(k+N(x) for k,x in
             zip(h,(z,add(z,sc(2,v)),add(z,w))))==(274,)*3
assert h[0]<274<=2*h[0]
print("PASS",a0.bit_length(),step.bit_length(),m.bit_length(),diff(23))

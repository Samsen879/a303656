from math import gcd

w = 145136801226917022041956472894336429954
c = [812631197371, -3224504217296, 1221894193504,
     3974918284800, 1342345691025, 6000380000,
     1590050000, 19580000000, 3025000000]
R = 64000000 * sum(a*w**i for i,a in enumerate(c))
R //= 2**12 * 3**2 * 5**6 * 43 * 9438893953

def value(j, n, m):
    def mul(u, v):
        a,b = u
        c,d = v
        return (a*c+250*b*d)%m, (a*d+b*c)%m
    def power(u, k):
        v = (1,0)
        while k:
            if k & 1:
                v = mul(v,u)
            u = mul(u,u)
            k //= 2
        return v
    a,b = mul(power((7969,504),j), power((39480499,2496966),n))
    d = a*a-250*b*b
    u = a*b+w*d
    return (11*u*u+(200*b*b+36*d)*u-16*d*d) % m

def jacobi(a, m):
    a, sign = a % m, 1
    while a:
        while a % 2 == 0:
            a //= 2
            if m % 8 in (3,5):
                sign = -sign
        a,m = m,a
        if a % 4 == m % 4 == 3:
            sign = -sign
        a %= m
    return sign if m == 1 else 0

for j,n,sign,h,u in [(7,0,-1,0,1), (7,44,1,2,4),
                     (7,1064,-1,4,4), (9,9,-1,0,4)]:
    assert gcd(value(j,n,R),R) == 1 and jacobi(value(j,n,R),R) == sign
    assert value(j,n,5**(h+1)) == u*5**h

def trim(a):
    a=[x%R for x in a]
    while a and not a[-1]: a.pop()
    return a
def divmodpoly(a,b):
    a=trim(a); b=trim(b); q=[0]*max(len(a)-len(b)+1,0)
    inv=pow(b[-1],-1,R)
    for k in range(len(q)-1,-1,-1):
        t=a[k+len(b)-1]*inv%R
        q[k]=t
        for i,c in enumerate(b): a[i+k]=(a[i+k]-t*c)%R
    return trim(q),trim(a)

A=11*w*w+36*w-16
f=trim([687500*w*w+2200000*w-1000000,-5500*w-8800,
        8011-17800*w-5500*w*w,22*w+36,A])
a,b=f,trim([i*f[i] for i in range(1,len(f))])
while b:
    a,b=b,divmodpoly(a,b)[1]
assert len(a)==2
r=-a[0]*pow(a[1],-1,R)%R
Q,rem=divmodpoly(f,[r*r,-2*r,1])
assert not rem and len(Q)==3
C,B,A=Q

def mul(P,Q):
    a,b=P; c,d=Q
    return ((a*c+250*b*d)%R,(a*d+b*c)%R)
def add(P,Q): return tuple((a+b)%R for a,b in zip(P,Q))
def sub(P,Q): return tuple((a-b)%R for a,b in zip(P,Q))
def norm(P): a,b=P; return (a*a-250*b*b)%R
def inv(P):
    a,b=P
    t=pow(norm(P),-1,R)
    return (a*t%R,-b*t%R)
def power(P,k):
    y=(1,0)
    while k:
        if k&1: y=mul(y,P)
        P=mul(P,P); k//=2
    return y
def ratio(j,n):
    P=mul(power((7969,504),j),power((39480499,2496966),n))
    return mul(mul(P,P),(pow(norm(P),-1,R),0))
def read(P):
    return mul(add(add(mul(left,P),mul(right,inv(P))),
                   (2*(250*A-C),0)),(pow(250,-1,R),0))
left,right=(250*A+C,B),(250*A+C,-B)
rho=mul(right,inv(left))
xr=mul((r,1),inv((r,-1)))
eta=(11,4*pow(5,-1,R))
assert rho==mul(mul((eta[0],-eta[1]),inv(eta)),power(inv(xr),2))
X0=ratio(7,44)
rhs=mul(rho,inv(X0))
for x in (X0,rhs):
    assert gcd(norm(sub(x,xr)),R)==1
assert gcd(norm(sub(X0,rhs)),R)==1 and read(X0)==read(rhs)
assert read(X0)[1]==0 and jacobi(read(X0)[0],R)==1
for j,n in ((7,0),(7,1064),(9,9)):
    y=read(ratio(j,n))
    assert y[1]==0 and gcd(y[0]-read(X0)[0],R)==1
    assert jacobi(y[0],R)==-1
from math import lcm
threshold=lcm(*range(1,65537))
assert threshold.bit_length()==94449
assert gcd(norm(sub(power((39480499,2496966),100000*threshold),(1,0))),R)==1
print("unit Hensel split, four exact Jacobi controls and uniform order >65536 passed")

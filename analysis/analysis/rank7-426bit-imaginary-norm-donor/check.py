from base64 import b64decode
from hashlib import sha256
from math import gcd, isqrt
from zlib import decompress

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
s=isqrt(C)+452
P=s*s-C
assert P.bit_length()==426 and P%8==7 and P>4*s and gcd(C,s)==1
A=isqrt(P//3)
assert (4*A*(1+A.bit_length())).bit_length()==222

certificate="""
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
"""
raw=decompress(b64decode("".join(certificate.split()),validate=True))
assert len(raw)==1650 and sha256(raw).hexdigest()==(
    "a36b602309c4e647f52463483d2c97ec4f4e64dd25ac41f0584eb06fde7bdd86")
stream=iter(raw)

def read(w):
    return int.from_bytes(bytes(next(stream) for _ in range(w)),"big")

def add(U,V,n,a):
    if U is None:
        return V
    if V is None:
        return U
    x,y=U
    u,v=V
    if x==u:
        if (y+v)%n==0:
            return None
        assert y==v
        t=(3*x*x+a)*pow(2*y,-1,n)%n
    else:
        t=(v-y)*pow(u-x,-1,n)%n
    z=(t*t-x-u)%n
    return z,(t*(x-z)-y)%n

def scale(U,e,n,a):
    V=None
    for b in bin(e)[2:]:
        V=add(V,V,n,a)
        if b=="1":
            V=add(V,U,n,a)
    return V

# Each row proves n prime from the next prime q by the Hasse bound.
n=P
for _ in range(14):
    u,m,a=(read(next(stream)) for _ in range(3))
    t=-(u//2)-1 if u%2 else u//2
    w=(n.bit_length()+7)//8
    x,y=read(w),read(w)
    assert 0<=a<n and 0<=x<n and 0<=y<n and gcd(n,6)==1
    q,r=divmod(n+1-t,m)
    assert r==0 and (isqrt(isqrt(n))+2)**2<q<n
    b=(y*y-x*x*x-a*x)%n
    assert gcd(4*a**3+27*b*b,n)==1
    U=scale((x,y),m,n,a)
    assert U is not None and scale(U,q,n,a) is None
    n=q
assert next(stream,None) is None

# Terminal Pocklington certificate.
p=16283699
assert n==1737340413709 and n-1==4*3*17*523*p
assert p*p>n and all(p%d for d in range(2,isqrt(p)+1))
assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//p,n)-1,n)==1

def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c

def div(x,y,exact):
    a,b=mul(x,(y[0],-y[1]))
    m=y[0]*y[0]+y[1]*y[1]
    if exact:
        assert a%m==b%m==0
        return a//m,b//m
    return (2*a+m)//(2*m),(2*b+m)//(2*m)

def recover(s,P,j,x,y):
    C=s*s-P
    assert j>0 and j%2 and x*x+P*y*y==C**j
    a,b=(x,s*y),(C**((j-1)//2),y)
    z,w=a,b
    while w!=(0,0):
        u,v=mul(div(z,w,False),w)
        z,w=w,(z[0]-u,z[1]-v)
    U,V=div(a,z,True),div(b,z,True)
    r,t=div(U,(V[0],-V[1]),True)
    assert r*r+t*t==C
    return tuple(sorted(map(abs,(r,t))))

assert recover(8,47,5,1137,52)==(1,4)
for j in (1,3):
    for y in range(isqrt(17**j//47)+1):
        x=isqrt(17**j-47*y*y)
        assert x*x+47*y*y!=17**j
assert recover(4,7,1,3,0)==(0,3)
assert 8**2-31==33 and 33%9==6 and (-31)%3==2
print("426-bit prime donor, exponent-one obstruction, and controls verified")

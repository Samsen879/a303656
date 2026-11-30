from hashlib import sha256
from math import gcd, isqrt

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def gg(a,b):
    while b!=(0,0):
        c,d=mul(a,(b[0],-b[1]))
        k=b[0]**2+b[1]**2
        u,v=mul(((2*c+k)//(2*k),(2*d+k)//(2*k)),b)
        a,b=b,(a[0]-u,a[1]-v)
    return a

def extract(n,A,rho,X,Z):
    assert (rho*rho+A)%n==0 and gcd(n,A)==1
    assert (X*X-A*Z*Z+n)%(n*n)==0
    d=gcd(n,X,Z)
    assert n%(d*d)==0
    m=n//(d*d)
    if m==1:
        return d,0
    rA=(X//d)*pow(Z//d,-1,m)%m
    assert rA*rA%m==A%m
    r=rho*pow(rA,-1,m)%m
    assert (r*r+1)%m==0
    u,v=gg((m,0),(r,1))
    assert u*u+v*v==m
    return d*u,d*v

# Even inert valuation. The Gram anchor fails, but the certificate works.
assert 13*73-30**2==49 and pow(73,3,7)==6
assert extract(49,13,6,210,21)==(7,0)

# Split positive and odd-inert negative controls.
rho=-17*pow(24,-1,593)%593
assert sorted(map(abs,extract(593,17,rho,351353,41076)))==[8,23]
assert 161==7*23 and pow(17,3,7)==6
assert all((x*x-17*z*z+161)%49
           for x in range(49) for z in range(49))

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and C%8==1
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")

N=C-2370**2
a,b=N,pow(2,(N-1)//4,N)
assert (b*b+1)%N==0
while b*b>N:
    a,b=b,a%b
x,y,z=b,isqrt(N-b*b),2370
assert x*x+y*y+z*z==C and gcd(x,y)==gcd(z,C)==1

def dot(v,w):
    return sum(a*b for a,b in zip(v,w))

r,s,u,v=1,0,0,1
a,b=x,y
while b:
    q,t=divmod(a,b)
    a,b=b,t
    r,s,u,v=u,v,r-q*u,s-q*v
assert r*x+s*y==1
a,b=(y,-x,0),(-z*r,-z*s,1)
while True:
    if dot(a,a)>dot(b,b):
        a,b=b,a
    A,B,H=dot(a,a),dot(a,b),dot(b,b)
    q=(2*B+A)//(2*A)
    if not q:
        break
    b=tuple(w-q*u for u,w in zip(a,b))

assert A*H-B*B==C and gcd(C,A*B*H)==1
rho=(x*a[1]-y*a[0])*pow(z,-1,C)%C
assert (rho*rho+A)%C==0 and A%8==5
assert (H+pow(B*pow(rho,-1,C),2,C))%C==0
print("controls recovered; literal 2-adic pass; C² certificate not found")

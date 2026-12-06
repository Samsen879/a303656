from math import gcd, isqrt
from hashlib import sha256

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def gauss(a,b,c):
    def gram(u,v):
        return c*c*dot(u,v)+dot(u,(a,b))*dot(v,(a,b))
    x,y = (1,0),(0,1)
    while True:
        if gram(y,y)<gram(x,x):
            x,y = y,x
        A,B,D = gram(x,x),gram(x,y),gram(y,y)
        if 2*abs(B)<=A:
            assert abs(x[0]*y[1]-x[1]*y[0])==1
            return x,(A,B,D)
        k = (2*B+A)//(2*A)
        y = tuple(v-k*u for u,v in zip(x,y))

def rotate(v,n):
    d = dot(n,n)
    z = tuple(2*dot(n,v)*a-d*b for a,b in zip(n,v))
    assert dot(z,z)==d*d*dot(v,v)
    den = d//gcd(d,*(2*a*b for a in n for b in n))
    return d,z,den

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
c = 2370
N = C-c*c
r = pow(2,(N-1)//4,N)
assert r*r%N==N-1
u,a = N,r
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
v = (a,b,c)
assert dot(v,v)==C

(u,vv),(A,M,D) = gauss(a,b,c)
S = u*u+vv*vv
L = a*u+b*vv
assert gcd(u,vv)==1 and 2*abs(M)<=A<=D
assert A==c*c*S+L*L and A.bit_length()==427

w = (isqrt(A)-L)//c
d,z,den = rotate(v,(u,vv,w))
assert den.bit_length()==397
assert 0<abs(z[2])<d and all(x%d for x in z)
assert gcd(d,C)==1
assert S-2*abs(L)>c*c

B = 1<<275
H = isqrt(c*c+2*B)
p = 495794496071076853988764209667103927113091
q = 354253112728459971228542741093207657125626
assert gcd(p,q)==1 and q>H and b-H*abs(q*a-p*b)>q*B
assert abs(L)<B

d,z,_ = rotate((12,21,1),(-7,6,1))
assert all(x%d==0 for x in z)
assert tuple(x//d for x in z)==(-19,-15,0)
assert 85-2*42==1
print("397-bit rotation checked; integral displacement gap > 2^275")

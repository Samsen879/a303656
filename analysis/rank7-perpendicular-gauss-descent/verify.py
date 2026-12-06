from hashlib import sha256
from math import gcd, isqrt

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]
                 for i in range(3))

def bezout(a,b):
    u,v,x,y=1,0,0,1
    while b:
        q,r=divmod(a,b)
        a,b=b,r
        u,x=x,u-q*x
        v,y=y,v-q*y
    return a,u,v

def reduce(v):
    x,y,z=v
    g,r,s=bezout(x,y)
    assert gcd(g,z)==1
    a,b=(y//g,-x//g,0),(-z*r,-z*s,g)
    piv=[]
    while True:
        if dot(a,a)>dot(b,b):
            a,b=b,a
        A,B,H=dot(a,a),dot(a,b),dot(b,b)
        piv.append(A)
        q=(2*B+A)//(2*A)
        if not q:
            break
        b=tuple(y-q*x for x,y in zip(a,b))
    assert cross(a,b) in (v,tuple(-x for x in v))
    assert A*H-B*B==dot(v,v) and 2*abs(B)<=A<=H
    return a,(A,B,H),piv

def gm(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u

def div(z,w,exact=False):
    k=dot(w,w)
    u,v=gm(z,(w[0],-w[1]))
    if exact:
        assert u%k==v%k==0
        return u//k,v//k
    return (2*u+k)//(2*k),(2*v+k)//(2*k)

def gg(a,b):
    while b!=(0,0):
        q=gm(div(a,b),b)
        a,b=b,(a[0]-q[0],a[1]-q[1])
    return a

def recover(v,w):
    n=dot(v,v)
    d=isqrt(dot(w,w))
    assert dot(v,w)==0 and d>0 and d*d==dot(w,w)
    a=(w[0],w[1],w[2]-d)
    D=dot(a,a)
    if not D:
        assert v[2]==0
        return v[:2]
    U,V,W=(D*x-2*dot(a,v)*y for x,y in zip(v,a))
    assert W==0 and U*U+V*V==n*D*D
    h=gcd(D,gcd(U,V))
    z=(U//h,V//h)
    D//=h
    g=gg(z,(D,0))
    assert dot(g,g)==D
    out=div(z,gm(g,g),True)
    assert dot(out,out)==n
    return out

assert sorted(map(abs,recover((2,3,6),(15,26,-18))))==[0,7]
assert dot((2,3,6),(2,3,6))==49 and pow(13,3,7)==6
assert dot((1,4,12),(1,4,12))==161==7*23 and pow(17,3,7)==6

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
D=C-2370**2
x,y=D,pow(2,(D-1)//4,D)
assert (y*y+1)%D==0
while y*y>D:
    x,y=y,x%y
v=(y,isqrt(D-y*y),2370)
W=[v]
for e in (1,-1):
    normal=(1,-1,e)
    k,r=divmod(dot(v,normal),3)
    assert r==0
    W.append(tuple(x-2*k*y for x,y in zip(v,normal)))

for v,want in zip(W,(86,76,83)):
    a,(A,B,H),piv=reduce(v)
    assert dot(v,v)==C and len(piv)==want
    assert all(gcd(C,k)==1 and isqrt(k)**2!=k for k in piv+[H])
    assert gcd(v[2],C)==1
    root=(v[0]*a[1]-v[1]*a[0])*pow(v[2],-1,C)%C
    assert (root*root+A)%C==0
    print(len(piv),(A.bit_length(),abs(B).bit_length(),H.bit_length()))
print("C UNKNOWN")

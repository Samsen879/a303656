from hashlib import sha256
from math import gcd, isqrt

def conj(z):
    return z[0],-z[1]

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def norm(z):
    return z[0]**2+z[1]**2

def quotient(z,w,exact):
    a,b=mul(z,conj(w))
    t=norm(w)
    if exact:
        assert a%t==b%t==0
        return a//t,b//t
    return (2*a+t)//(2*t),(2*b+t)//(2*t)

def gauss_gcd(z,w):
    while w!=(0,0):
        a,b=mul(quotient(z,w,False),w)
        z,w=w,(z[0]-a,z[1]-b)
    return z

def cancel(z,w):
    C,r=divmod(norm(z),norm(w))
    assert r==0 and C>0
    g=gauss_gcd(z,w)
    Z=quotient(z,g,True)
    W=quotient(w,g,True)
    u,v=quotient(Z,conj(W),True)
    assert u*u+v*v==C
    return tuple(sorted((abs(u),abs(v))))

def recover(N,c,j,X,Y):
    C=N+c*c
    assert j>0 and j%2==1 and X*X-N*Y*Y==C**j
    return cancel((X,c*Y),(C**((j-1)//2),Y))

def square(n):
    return n>=0 and isqrt(n)**2==n

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
# Prior ECPP certifies this same N.
assert N%8==5 and (C%8,c%4)==(1,2) and gcd(N,c)==1
assert C%N==c*c and not square(C)

assert recover(109,6,1,9271,888)==(1,12)
assert recover(5,16,1,21,6)==(6,15)  # 261=3^2*29

assert 233==229+2**2
assert 15**2-229==-4 and 15+isqrt(229)+1<32
assert isqrt(64*233//229)==8
for Y in range(9):
    for S in (1,-1):
        assert not square(229*Y*Y+S*4*233)
assert recover(229,2,3,5259,256)==(8,13)

assert 70**2-29*13**2==-1
X,Y=33*(70**2+29*13**2),33*2*70*13
assert X*X-29*Y*Y==33**2 and Y>0 and 33%9==6
print("literal input and all four controls verified")

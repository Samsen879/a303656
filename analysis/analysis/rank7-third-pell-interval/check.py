from hashlib import sha256
from math import gcd, isqrt

def cover(M,h,K,steps):
    D=M*M-h*h
    s=isqrt(D)
    assert s*s<D and D>0 and gcd(M,h)==1 and h%4==2
    A,B,cap=1,0,0
    history=[]
    for m in range(1,steps+1):
        A,B=M*A+D*B,A+M*B
        g=gcd(A,B)
        assert g==1<<(m-int(m%3!=0))
        a,b=A//g,B//g
        R=a*a-D*b*b
        assert gcd(a,b)==1 and R*g*g==h**(2*m)
        L=max(1,(3*b*K+s-1)//s)
        U=s*b//(3*R)
        history.append((L,U,R))
        if R<=K or L>cap+1 or U<L:
            break
        cap=max(cap,U)
    return cap,history

def pell_control(D):
    # A positive Pell solution is a convergent by Legendre's bound.
    s=isqrt(D)
    assert s*s<D
    m,q,t=0,1,s
    x,X,y,Y=1,0,0,1
    while True:
        x,X,y,Y=t*x+X,x,t*y+Y,y
        if x*x-D*y*y==1:
            return x,y
        m=t*q-m
        q,r=divmod(D-m*m,q)
        assert r==0
        t=(s+m)//q

def blocks(C,N,x,y):
    assert x*x-C*N*y*y==1
    d,e=gcd(x-1,C),gcd(x+1,C)
    assert d*e==C and gcd(d,e)==1
    return tuple(sorted((d,e)))

def mul(a,b):
    u,v=a
    x,y=b
    return u*x-v*y,u*y+v*x

def coordinates(C,N,x,y):
    assert x*x-C*N*y*y==-1
    a,b=(C,0),(x%C,1)
    while b!=(0,0):
        u,v=mul(a,(b[0],-b[1]))
        d=b[0]**2+b[1]**2
        q=((2*u+d)//(2*d),(2*v+d)//(2*d))
        s,t=mul(q,b)
        a,b=b,(a[0]-s,a[1]-t)
    assert a[0]**2+a[1]**2==C
    return tuple(sorted(map(abs,a)))

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
N=C-2370**2
M,h=(C+N)//2,(C-N)//2
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
assert h==2808450 and isqrt(C*N)==M-1 and gcd(M,h)==1
for K,bits,stop in ((1,16608,22),(h*h-1,15816,21)):
    cap,hist=cover(M,h,K,22)
    assert len(hist)==stop and cap.bit_length()==bits
    assert hist[-1][0]>cap+1 and all(R>K for _,_,R in hist)
    assert cap==hist[-2][1]
    print("literal K, covered endpoint bits, first gap",K,bits,stop)

assert pell_control(145*109)==(58932603809,468768456)
assert blocks(145,109,58932603809,468768456)==(5,29)
assert 145==109+6**2==1**2+12**2
assert pell_control(33*29)==(14849,480)
assert blocks(33,29,14849,480)==(1,33) and 33%9==6

assert coordinates(53,17,30,1)==(2,7)
assert 53==17+6**2
cap,hist=cover(1027,18,1,2)
assert cap==1 and hist[0]==(1,1,324)
assert 1027**2-(1027**2-18**2)==hist[0][2]
print("controls: saturated factor, uniform sign, and exact Gaussian recovery")

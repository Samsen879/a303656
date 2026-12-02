from hashlib import sha256
from math import gcd, isqrt

def jac(a,n):
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                s = -s
        if a % 4 == n % 4 == 3:
            s = -s
        a,n = n%a,a
    return s if n == 1 else 0

def anchor_gate(C,c,d,x,y,D):
    N,B = C-c*c,C-d*d
    M = N*B
    assert C%8==1 and c%4==2 and d%4==0 and N>1 and B>1
    assert gcd(C,c*d)==gcd(N,B)==gcd(D,2*M*C)==gcd(x,y)==1
    assert gcd(y,M)==1 and x*x+C*y*y==M*D*D
    for a,n in ((c,N),(d,B)):
        r=x*pow(y,-1,n)%n
        i=r*pow(a,-1,n)%n
        assert (i*i+1)%n==0
    w=x*pow(c*d*D,-1,C)%C
    assert (w*w-1)%C==0
    F=gcd(w+1,C)
    assert gcd(F,C//F)==1
    assert jac(w,C)==jac(x,C)*jac(c*d*D,C)==(-1 if D%4==1 else 1)
    assert F%4==C//F%4==(-1 if D%4==1 else 1)%4
    return F,C//F

def reflection(C,v,h,k):
    c=v[2]
    t,r=divmod(sum(a*b for a,b in zip(v,h)),3)
    assert r==0 and sum(a*a for a in v)==C
    w=tuple(a-2*t*b for a,b in zip(v,h))
    f=tuple(3*(j==k)-2*h[k]*h[j] for j in range(3))
    d=w[k]
    X=C*f[2]-3*c*d
    Y=v[1]*f[0]-v[0]*f[1]
    assert sum(a*a for a in w)==C
    assert gcd(*(a for j,a in enumerate(w) if j!=k))==1
    return d,X,Y

def rotate(C,x,y,D,u,v):
    assert gcd(u,v)==1
    A,B,L=u*u-C*v*v,2*u*v,u*u+C*v*v
    X,Y,Z=A*x-C*B*y,B*x+A*y,L*D
    g=gcd(X,Y,Z)
    return X//g,Y//g,Z//g

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not rem and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
c=2370
N=C-c*c
I=pow(2,(N-1)//4,N)
assert (I*I+1)%N==0
u,a=N,I
while a*a>N:
    u,a=a,u%a
b=isqrt(N-a*a)
assert a*a+b*b==N
for k in (1,2):
    d,x,y=reflection(C,(a,b,c),(1,-1,1),k)
    B=C-d*d
    assert gcd(N,B)==1 and B.bit_length()==831+(k==2)
    assert (x-c*I*y)%N==0 and x*pow(y,-1,9)%9==5
    assert anchor_gate(C,c,d,x,y,3)==(C,1)
    X,Y,D=rotate(C,x,y,3,1,2*N*B)
    assert anchor_gate(C,c,d,X,Y,D)==(C,1)
    print("literal",k,B.bit_length(),D%4,"root mod 9",5)

assert anchor_gate(33,2,4,19,2,1)==(3,11)
M=29*17
X,Y,D=rotate(33,19,2,1,3,2*M)
assert anchor_gate(33,2,4,X,Y,D)==(1,33)
assert D%4==3 and 33%9==6
d,x,y=reflection(41,(1,6,2),(-1,1,-1),1)
assert (d,x,y)==(4,58,11)
assert anchor_gate(41,2,4,x,y,3)==(41,1)
assert 41==4**2+5**2
print("controls: factor 33=3*11, true norm 41=4^2+5^2")

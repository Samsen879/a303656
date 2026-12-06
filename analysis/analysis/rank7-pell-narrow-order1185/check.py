from hashlib import sha256
from math import gcd, isqrt

def seed(C,N,c):
    assert C==N+c*c and gcd(c,N)==1 and c%4==2
    D=C*N
    k=c//2
    M=(C+N)//2
    assert D%4==1 and gcd(k,D)==1
    assert N*N-D==-4*N*k*k and M*M-D==4*k**4
    r=(1-N)//2
    s=(1-M)//2

    def f(t):
        return t*t-t-(D-1)//4

    assert f(r)==-N*k*k and f(s)==k**4
    assert (s-r)%k**2==0 and gcd(2*s-1,k)==1
    assert (2*r-1)%N==0
    t=(N-1)//2
    assert t*t+(D-1)//4==N*(M-1)//2 and 2*t+1==N
    return k,r%k

def leg(a,p):
    r=pow(a%p,(p-1)//2,p)
    assert r in (1,p-1)
    return 1 if r==1 else -1

def sign(D,x,y,p):
    def mul(z,w):
        a,b=z
        u,v=w
        return (a*u+D*b*v)%p,(a*v+b*u)%p

    a=(x%p,y%p)
    b=(1,0)
    for t in bin((p-leg(D,p))//2)[2:]:
        b=mul(b,b)
        if t=="1":
            b=mul(b,a)
    assert b in ((1,0),(p-1,0))
    return 1 if b[0]==1 else -1

def blocks(C,N,x,y):
    assert x*x-C*N*y*y==1 and x>1 and y>0
    d,e=gcd(x-1,C),gcd(x+1,C)
    assert gcd(d,e)==1 and d*e==C
    return tuple(sorted((d,e)))

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c                     # previously ECPP-certified prime
D=C*N
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
assert (C%8,N%8)==(1,5) and leg(c,N)==-1 and isqrt(C)**2<C
assert seed(C,N,c)==(1185,16)
assert tuple(leg(C,p) for p in (3,5,79))==(-1,1,-1)

# Exact rational norm-one point with a mismatch, but no integral unit.
a,b,w=1+4*D,4,1-4*D
assert a*a-D*b*b==w*w and gcd(a,w,b)==1 and abs(w)>1
assert sign(D,a*pow(w,-1,5),b*pow(w,-1,5),5)==-1

x,y=58932603809,468768456
assert seed(145,109,6)[0]==3
assert sign(145*109,x,y,3)==-1 and leg(145,3)==1
assert blocks(145,109,x,y)==(5,29)
assert 145==1**2+12**2

x,y=237391919070784001,2524160769590880
assert seed(1769,5,42)[0]==21
assert blocks(1769,5,x,y)==(1,1769)
assert 1769*8191323**2-5*154075280**2==1
assert tuple(sign(1769*5,x,y,p) for p in (3,7,13))==tuple(
    leg(1769,p) for p in (3,7,13))
assert 1769==13**2+40**2

x,y=13908609,45904
assert blocks(1505,61,x,y)==(5,301)
assert sign(1505*61,x,y,19)==leg(1505,19)==1
assert leg(1505*61,11)==-1 and leg(1505,11)==1
assert sign(1505*61,x,y,11)==-1
print("literal norm-1185 relation, p=5 model, and all controls verified")

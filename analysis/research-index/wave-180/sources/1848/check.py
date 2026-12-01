from hashlib import sha256
from itertools import combinations
from math import gcd

def leg(x,p):
    r=pow(x%p,(p-1)//2,p)
    assert r in (1,p-1)
    return 1 if r==1 else -1

def red(a,r,b):
    while True:
        t=(2*r+a)//(2*a)
        r,b=r-t*a,b-2*t*r+t*t*a
        if a<=b:
            return a,abs(r) if a==b or 2*abs(r)==a else r,b
        a,r,b=b,-r,a

def form(D,a,r):
    b,t=divmod(r*r+D,a)
    assert t==0 and gcd(a,2*r,b)==1
    return a,r,b

def egcd(a,b):
    x,y,u,v=1,0,0,1
    while b:
        q,r=divmod(a,b)
        a,b=b,r
        x,u=u,x-q*u
        y,v=v,y-q*v
    return (a,x,y) if a>0 else (-a,-x,-y)

def square(D,F):
    a,r,b=F
    assert F==form(D,a,r)
    # Ideal-square columns in the basis (1, sqrt(-D)).
    V=((a*a,0),(a*r,a),(r*r-D,2*r))
    index=gcd(*(x*v-y*u for (x,y),(u,v) in combinations(V,2)))
    t,d=0,0
    for x,y in V:
        e,j,k=egcd(d,y)
        t,d=j*t+k*x,e
    assert d and t%d==0 and index%(d*d)==0
    a=index//(d*d)
    return red(*form(D,a,t//d%a))

def kernel(C,f,u,v):
    a=u*u+C*v*v
    assert gcd(a,v*f)==1
    return form(C*f*f,a,f*u*pow(v,-1,a)%a)

def ambiguous(D,S):
    a,r,b=S
    if r==0:
        d,e=a,b
    elif 2*r==a:
        d,e=a//2,2*b-a//2
    else:
        assert a==b
        d,e=a-r,a+r
    assert d*e==D and gcd(d,e)==1
    return tuple(sorted((d,e)))

def verify(C,f,W,target):
    D=C*f*f
    a,r,b=W
    assert W==form(D,a,r) and gcd(a,f)==1
    assert square(D,square(D,W))==target
    down=form(C,a,r*pow(f,-1,a)%a)
    return ambiguous(C,square(C,down))

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C%8==1 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
f=65
D=C*f*f
assert [(leg(-C,p),leg(2,p)) for p in (5,13)]==[(1,-1),(1,-1)]
for p,u,v in ((5,1,13),(13,41,5)):
    target=red(*form(D,p*p,0))
    assert square(D,kernel(C,f,u,v))==target
    print("literal target",p,"is a kernel square")

# W must be a supplied fourth-root form with leading coefficient coprime to 65.
def literal_extract(W,p):
    assert p in (5,13)
    d,e=verify(C,f,W,red(*form(D,p*p,0)))
    assert 1<d<=e<C and d%4==e%4==1
    return d,e

for C0,f0,u,W,expected in (
    (145,17,1,(19,-3,2206),(5,29)),
    (73,37,3,(83,24,1211),(1,73)),
    (777,97,2,(293,-27,24954),(21,37)),
):
    assert leg(-C0,f0)==1 and leg(u*u+C0,f0)==-1
    target=square(C0*f0*f0,kernel(C0,f0,u,1))
    assert verify(C0,f0,W,target)==expected
    print("control",C0,expected)

C0,f0=145,17
assert verify(C0,f0,(37,-4,1133),
              red(*form(C0*f0*f0,f0*f0,0)))==(1,145)
assert 145==1**2+12**2 and 73==3**2+8**2 and 777%9==3

"""Independent exact gate arithmetic and literal finite controls."""
from fractions import Fraction as F
from math import gcd, isqrt, prod

def root(n,k):
    x=1<<((n.bit_length()+k-1)//k)
    while True:
        y=((k-1)*x+n//x**(k-1))//k
        if y>=x:
            assert x**k<=n<(x+1)**k
            return x
        x=y

# Partial summation derivative adds -a; integrating its log term adds
# 5a/2, leaving b+3a/2 = 17/5.
a,b=F(6,5),F(8,5)
assert b-a+F(5,2)*a==F(17,5)
# Avoid logarithmic floating approximations in the outward bound.
assert 10**2<F(47,10)**3
low=F(1000001,1000000)*F(32,5)*F(47,10)*(F(4,5)+F(23,350))
assert low+F(1,10)<F(263,10)
assert 10*1300*73*7<2**23 and F(1,3)>F(1,73)
u=F(512,125)*F(1000001,70000000)
assert 1/(1-2*u)<F(8,7) and F(9,5)/(1-u)<2
joint=-(-155939673538953189365634//695533608)
for s,head,paid,cap in ((108,joint,709067509,224202202345969),
                        (109,224201827084073,448302719,224202275386794)):
    x=2**s
    Z=x//16
    W=root(Z**3,4)
    assert (1024*x)**3*x*x<10**5*Z**6
    assert 7**10*x**5>(5*40001)**10*10**5 and x*x>10**2*2**3*101**6
    assert F(69,100)*(s-4)>70
    h=max(128,F(25*(s-1),36))
    assert F(51,50)*F(8,7)*h<=F(49,4)**2
    C=F(2*x,3)
    assert F(104,69)*(Z+W)+F(128,345)*x+230<F(x,2)
    assert F(x,32)>320+10*2**33
    beta=F(271012667259755671613,10**24-291803558458345998)
    t=F(75,2**24)
    assert F(225,8)*t*F(49,4)<F(23,4)*beta
    tail=F(26563,1000*root(x*x,3))+F(5,W)+F(5,4*Z)
    R=(24*tail+F(3936,25*Z))/F(157,50)**2+(20000*(1+F(25*s,18))+512)/C
    phi=18*h/C
    assert phi<F(1,16)
    eps=F(1,2**220)
    den=1+F(1,10**18)
    lin=den*((R+phi+3*eps)/t**2+6*eps/t)
    sq=(2*den/t)**2*F(225,10**6)*phi
    def passes(k):
        v=F(k,10**18)-lin
        return v>0 and v*v>sq
    assert not passes(paid-1) and passes(paid) and head+paid+2==cap
    print("product-mark gate",s,paid,cap,224202369437801-cap)

# All next-digit lines at the three special clocks, not just a
# character comparison for candidate slopes.
L=2940465204810
s0=3**10+5**8
for p,q in ((431,43),(827,59),(2287,127)):
    read=lambda b,e,m:[pow(b,e+L*j,m) for j in range(q)]
    X,Y=read(3,10,p),read(5,8,p)
    A,B=read(3,10,q*q),read(5,8,q*q)
    fibers=[set() for _ in range(q)]
    for x,u in zip(X,A):
        for y,v in zip(Y,B):
            assert (u+v-s0)%q==0
            fibers[(u+v-s0)%(q*q)//q].add((x+y)%p)
    assert min(map(len,fibers))>1
    print("min distinct visible values on special line",p,q,min(map(len,fibers)))
excluded={3,7,11,19,31,71,379,271,1567,163,811,431,827,2287,43,59,127}
ps=[]
for p in range(3,100001,4):
    if p not in excluded and all(p%d for d in range(2,isqrt(p)+1)):
        assert L%p and (pow(3,p-1,p*p),pow(5,p-1,p*p))!=(1,1)
        ps.append(p)
assert len(ps)==4791
for p in (43,59,127,20771,40487):
    for m in (F(0),F(1,2),F(1)):
        assert (1-m)*(1+F(1,p))+m*F(1,p)==1+F(1,p)-m
print("independent prime nonflatness and private update passed",len(ps))

# Recompute the tangent square quotient without the explicit square
# multiplier used in the pinned verifier.
t=5**10
C=(3**540+5**270+7986363-3**113-5**200)//(441*39929)
factors=[5,13,39929,841097,3265261230241,979672971239795730861721653419]
B=prod(factors)
z,r=divmod(1262378016842056331057095518900*(27*t**26-20*t**19),B)
assert r==0 and isqrt(z)**2==z and B%4==3 and gcd(C,B)==1
def jacobi(a,n):
    signs=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                signs=-signs
        if a%4==n%4==3:
            signs=-signs
        a,n=n%a,a
    return signs if n==1 else 0
assert [jacobi(p,C) for p in factors]==[1,1,-1,1,1,1]
assert [jacobi(B,p) for p in (11,19)]==[1,-1]
print("independent tangent square quotient and characters passed")

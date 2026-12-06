from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt

def red(a,r,b):
    while True:
        k=(2*r+a)//(2*a)
        r,b=r-k*a,b-2*k*r+k*k*a
        if a<=b:
            return a,abs(r) if a==b or 2*abs(r)==a else r,b
        a,r,b=b,-r,a

def form(N,d,r):
    b,t=divmod(r*r+N,d)
    assert not t and gcd(d,2*r,b)==1
    return d,r,b

def egcd(a,b):
    x,y,u,v=1,0,0,1
    while b:
        q,r=divmod(a,b)
        a,b=b,r
        x,u=u,x-q*u
        y,v=v,y-q*v
    return (a,x,y) if a>0 else (-a,-x,-y)

def square(N,F):
    a,r,b=F
    # Columns of the squared ideal in the basis (1, sqrt(-N)).
    V=((a*a,0),(a*r,a),(r*r-N,2*r))
    index=gcd(*(x*v-y*u for (x,y),(u,v) in combinations(V,2)))
    t,d=0,0
    for x,y in V:
        e,j,k=egcd(d,y)
        t,d=j*t+k*x,e
    assert d and t%d==0 and index%(d*d)==0
    a=index//(d*d)
    return red(*form(N,a,t//d%a))

def leg(x,p):
    s=pow(x%p,(p-1)//2,p)
    assert s in (1,p-1)
    return 1 if s==1 else -1

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
# N primality is the independently certified input.
assert C.bit_length()==N.bit_length()==832 and N%8==5
assert gcd(c,N)==1 and 2*C<3*N and C<N*N
assert pow(2,C-1,C)!=1
identity=(1,0,N)
tau=(2,1,(N+1)//2)
assert red(*form(N,C,c))==identity
assert square(N,tau)==identity and leg(2,N)==-1
print("literal: principal norm-C ideal, nontrivial nonsquare dyadic class")

def control(N,c,d,e,injective):
    C=N+c*c
    I=(1,0,N)
    assert N%8==5 and all(N%p for p in range(2,isqrt(N)+1))
    assert C==d*e and gcd(d,e)==gcd(N,c)==1
    assert (2*C<3*N)==injective
    assert red(*form(N,C,c))==I
    for m in (d,e):
        assert leg(m,N)==(1 if m%4==1 else -1)
    A,B=(square(N,form(N,m,c%m)) for m in (d,e))
    assert (len({I,A,B})==3)==injective
    print("control",C,"N",N,"odd projections",A,B)
    return A,B

assert control(109,6,5,29,True)==((5,-1,22),(5,1,22))
assert control(29,2,3,11,True)==((5,-1,6),(5,1,6))
assert control(13,14,11,19,False)==((1,0,13),(1,0,13))
assert 145==1**2+12**2 and 33%9==6
assert 3**2+13==2*11 and (3-14)%11==0

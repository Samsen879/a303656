from hashlib import sha256
from math import gcd, isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert E>46 and E%64==S%64==0 and BASE[0]**2>2**50

def mul(a,b,m=None):
    x,y = a
    u,v = b
    c,d = x*u+10*y*v,x*v+y*u
    return (c,d) if m is None else (c%m,d%m)

def eta(n,m=None):
    a,b = (1,0),(19,6)
    while n:
        if n&1:
            a = mul(a,b,m)
        b = mul(b,b,m)
        n //= 2
    return a

def Q(x):
    return 16*x**4-20*x*x+5

assert eta(5)==(BASE[0],5*BASE[1])
for n in (64,128):
    q1,q2 = Q(eta(n//2)[0]),Q(eta(n//4)[0])
    assert pell(n)[1]%(q1*q2)==0 and gcd(q1,q2)==1

a,b,H = 56,325,43192
A,B,C = 17600*b*b+2*a*b,a*(2*b-a),356*a*b
assert H*H==A+B+C and -2*b < -a < 0
assert (11-3*127)%5==0

def crt(x,m,y,n):
    return x+m*((y-x)*pow(m,-1,n)%n)

U=V=0
M=1
for p,j,sign,q0,z0,want in (
    (98561,E//2,1,22530,16110,(1865548864,5425191684)),
    (4481,E//4,-1,2297,4023,(18416910,7710605)),
):
    assert all(p%d for d in range(2,isqrt(p)+1)) and H%p
    m=p*p
    assert Q(eta(j,m)[0])%m==q0*p
    x,z=pell(E,m)
    assert z==z0*p
    r=next(i for i in range(1,p) if i*i%p==10)
    r+=p*((-(r*r-10)//p)*pow(2*r,-1,p)%p)
    assert r*r%m==10

    c,d=H*H%m,5*(A-B)*x*z%m
    plus,minus=(c+r*d)%m,sign*(c-r*d)%m
    u=(plus+minus)*pow(2,-1,m)%m
    v=(plus-minus)*pow(2*r,-1,m)%m
    assert (u,v)==want
    assert (v%p==0 and u%p) if sign==1 else (u%p==0 and v%p)

    x2,z2=pell(2*E,m)
    rhs=((A+B)*x2+C,5*(A-B)*z2)
    assert mul((u,v),(u,v),m)==tuple(H*H*q%m for q in rhs)
    U,V=crt(U,M,u,m),crt(V,M,v,m)
    M*=m

assert (U,V,M)==(152008764393696049,
                48815167796747342,195056348658689281)
print("actual two-layer partial CRT (HU, HV, modulus)", U,V,M)
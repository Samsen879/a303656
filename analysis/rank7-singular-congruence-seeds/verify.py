from math import gcd
from hashlib import sha256

def bezout(a,b):
    u,v,r,s=1,0,0,1
    while b:
        q,t=divmod(a,b)
        a,b=b,t
        u,v,r,s=r,s,u-q*r,v-q*s
    return (a,u,v) if a>=0 else (-a,-u,-v)

def lift(n,A,rho,x,z):
    assert n>1 and n%2==1 and gcd(n,A)==1
    assert (rho*rho+A)%n==0
    x,z=x%n,z%n
    h,r=divmod(x*x-A*z*z+n,n)
    assert r==0
    g=gcd(n,x,z)
    if h%g:
        return g,h,None
    c,u,v=bezout(2*x,-2*A*z)
    gg,s,_=bezout(c,n)
    assert gg==g
    m=n*n
    X=(x-n*(h//g)*s*u)%m
    Z=(z-n*(h//g)*s*v)%m
    assert (X*X-A*Z*Z+n)%m==0
    if g==1:
        root=rho*z*pow(x,-1,n)%n
        assert (root*root+1)%n==0
    return g,h,(X,Z)

assert 49==7**2 and pow(13,3,7)==6
assert lift(49,13,6,14,21)==(7,-112,(1484,2373))
assert lift(49,13,6,7,0)==(7,2,None)

n=2093
assert n==2**2+8**2+45**2==7*23*13
assert n%49!=0 and 7%4==3
assert lift(n,17,-34*pow(45,-1,n)%n,322,161)==(161,-160,None)

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
A=168700429250132714315983936330070789330557271860361580784892105753352754474736939768334243970494970874940131203316297178734045
rho=8537627870327261738247067702770417971957780356579456892153535850626088317674450793835516629989099799361656097178248382901896219848382228664629927641787453286364687830520905253900093914707418551680111660978193433661718057062184766555176533379100057199
assert lift(C,A,rho,0,0)==(C,1,None)
assert gcd(C,(rho*rho-A)%C)==1
print("positive, negative, and literal seed checks passed; C UNKNOWN")

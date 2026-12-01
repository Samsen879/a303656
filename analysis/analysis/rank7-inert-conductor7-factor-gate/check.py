from hashlib import sha256
from math import gcd

def leg(x):
    r=pow(x%7,3,7)
    assert r in (1,6)
    return 1 if r==1 else -1

def factors(C,S,z,y):
    assert C%56==1 and S>0 and gcd(S,14*C)==gcd(z,y)==1
    assert z*z+C*y*y==S*S and (z-y)*(z+y)%7==0 and leg(S)==1
    assert leg(S-z)==leg(S+z)==-1
    d,e=gcd(S-z,C),gcd(S+z,C)
    assert 1<d<C and 1<e<C and d*e==C and gcd(d,e)==1
    assert leg(d)==leg(e)==-1
    return tuple(sorted((d,e)))

def quartic(C,a,z,y):
    d,e=factors(C,a*a,z,y)
    assert d%4==e%4==1
    if (z+y)%7:
        z=-z
    u=(z+y)//7
    assert 7*u-y==z and gcd(u,y)==1
    assert 49*u*u-14*u*y+(C+1)*y*y==a**4
    return d,e

def line(C,u,v):
    assert gcd(u,v)==1
    S,z,y=u*u+C*v*v,u*u-C*v*v,2*u*v
    g=gcd(S,z,y)
    return S//g,z//g,y//g,g

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
assert C%56==1 and leg(-C)==-1 and leg(2)==1
assert 49*(C+1)-7**2==49*C and gcd(49,14,C+1)==1
assert leg(4+C)==-1 and (4-C-3)%7==(-4-3)%7==0

S,z,y,g=line(C,2,1)
assert (S,z,y,g)==(C+4,4-C,4,1)
assert (z+y)%7==0 and leg(S)==-1

assert quartic(1513,11,32,3)==(17,89)
assert 1513==27**2+28**2
assert quartic(561,5,8,1)==(17,33) and 561%9==3

# A primitive fourth-power value with the wrong orientation.
C0=1513
a,u=(C0+1)//2,(C0-1)//2
z,y=u*u-C0,2*u
assert a**4==z*z+C0*y*y and gcd(z,y)==1 and gcd(a,14*C0)==1
assert gcd(a*a-z,C0)==C0 and (z-y)*(z+y)%7!=0

# Relaxation can return 3 mod 4 blocks.
S,z,y,g=line(57,3,5)
assert g==6 and factors(57,S,z,y)==(3,19) and 57%9==3
print("literal conductor and all strict controls verified")

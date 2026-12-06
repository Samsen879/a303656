from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")

def mul(a,b,m):
    x,y = a
    u,v = b
    q,r = x*u+10*y*v,x*v+y*u
    return (q,r) if m is None else (q%m,r%m)

def eta(n,m=None):
    a,b = (1,0),(19,6)
    while n:
        if n&1:
            a = mul(a,b,m)
        b = mul(b,b,m)
        n //= 2
    return a

def U4(x):
    return 16*x**4-12*x*x+1

assert eta(5) == (BASE[0],5*BASE[1])
assert 19**2-10*6**2 == 1
assert 360**2*17600+35200**2 == 2**12*5**7*11
for n in (1,2,6):
    x,y = eta(n)
    gx,gz = pell(n)
    assert eta(5*n) == (gx,5*gz)
    assert 5*gz == y*U4(x) and U4(x)>5*y and y*y<gz

for p,z0,pt in ((29,11,(26,16)),(59,44,(46,8))):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert pow(5,(p-1)//2,p)==1
    assert pow(10,(p-1)//2,p)==p-1
    assert eta(E,p)==pt and eta(S,p)==(1,0)
    assert U4(pt[0])%p==0 and pt[1]
    assert eta(2*E,p)!=(1,0) and eta(10*E,p)==(1,0)
    assert pell(E,p**2)==(1,z0*p) and pell(S,p**2)==(1,0)
    print("fifth-cofactor prime",p,"exact frozen v_p(Z)=1")

for p in (7,23):
    assert p%4==3
    assert pow(5,(p-1)//2,p)==pow(10,(p-1)//2,p)==p-1
    x,y = eta(E,p**3)
    assert y%(p*p)==0 and y%p**3 and U4(x)%p
    _,z = pell(E,p**3)
    assert z%(p*p)==0 and z%p**3

print("old support below sqrt(Z); both new cofactor controls passed")
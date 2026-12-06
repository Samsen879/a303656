from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert E%64 == S%64 == 0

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

def U(x):
    return 16*x**4-12*x*x+1

def Q(x):
    return 16*x**4-20*x*x+5

assert mul((3,1),(3,1),None)==(19,6)
assert eta(5)==(BASE[0],5*BASE[1])
for j in (1,2,6,32,64):
    x,y = eta(j)
    X,Z = pell(j)
    assert X==x*Q(x) and 5*Z==y*U(x)
    assert U(2*x*x-1)==U(x)*Q(x) and Q(x)>x

odd = E//64
assert odd%2
for p,z0,point in ((29,11,(26,16)),(59,44,(46,8))):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert (p+1)%5==0 and pow(10,(p-1)//2,p)==p-1
    assert eta(E,p)==point and U(point[0])%p==0 and point[1]
    assert eta(S,p)==(1,0)
    assert pell(E,p*p)==(1,z0*p) and pell(S,p*p)==(1,0)
    assert U(eta(2*odd,p)[0])%p==0
    assert all(Q(eta((1<<j)*odd,p)[0])%p for j in range(1,6))

p = 31
assert pow(10,15,p)==1 and eta(E,p)==(6,22)
assert U(6)%p==0 and eta(S,p)==(1,0)
assert pell(E,p**3)==(1,25*p*p) and pell(S,p*p)==(1,0)

def root(a,r,p,h):
    m = p
    assert (r*r-a)%p==0 and r%p
    for _ in range(1,h):
        r += m*((-(r*r-a)//m)*pow(2*r,-1,p)%p)
        m *= p
    return r

b,a,H = 325,56,43192
A,B,C = 17600*b*b+2*a*b,a*(2*b-a),356*a*b
assert H*H==A+B+C and H%p

M = p**4
r = root(10,14,p,4)
x,z = pell(2*E,M)
c,d = (A+B)*x+C,5*(A-B)*z
rp,rm = [root((c+e*d*r)%M,H%p,p,4) for e in (1,-1)]
got = []
for e in (1,-1):
    u = (rp+e*rm)*pow(2,-1,M)%M
    v = (rp-e*rm)*pow(2*r,-1,M)%M
    assert mul((u,v),(u,v),M)==(c%M,d%M)
    got.append((u,v))
assert got==[(43192,139345),(431489,776854)]
assert got[0][0]%p and got[0][1]%(p*p)==0
assert got[1][0]%(p*p)==0 and got[1][1]%p
print("actual split roots mod 31^4:",got)
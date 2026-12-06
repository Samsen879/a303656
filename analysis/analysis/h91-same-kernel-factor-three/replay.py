from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell, W, E, S = (ns[k] for k in ("pell", "W", "E", "S"))
assert 2*pell(2)[0]-1 > 10**15 and 2*E % S and 5*E % S

def poly(*cs):
    return tuple(F(cs[i]) if i < len(cs) else F(0) for i in range(6))

def add(a, b):
    return tuple(x+y for x,y in zip(a,b))

def scale(a, k):
    return tuple(k*x for x in a)

def mul(a, b):
    return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(6))

def inv(a):
    assert a[0] == 1
    c = [F(1)]
    for i in range(1,6):
        c.append(-sum(a[j]*c[i-j] for j in range(1,i+1)))
    return tuple(c)

def sqrt(a):
    assert a[0] == 1
    c = [F(1)]
    for i in range(1,6):
        c.append((a[i]-sum(c[j]*c[i-j] for j in range(1,i)))/2)
    return tuple(c)

def series(v):
    u = poly(0,1)
    h = mul(u,v)
    def Q(z):
        return add(add(poly(1),scale(z,178)),mul(z,z))
    def a(z):
        z = mul(z,inv(Q(z)))
        return scale(mul(z,z),17600)
    uh = mul(u,h)
    r = mul(Q(uh),inv(Q(u)))
    s = inv(scale(add(sqrt(add(poly(1),a(u))),
                      sqrt(add(poly(1),a(uh)))),F(1,2)))
    rr,ss,h2 = mul(r,r),mul(s,s),mul(h,h)
    return add(add(add(poly(1),scale(mul(rr,ss),-1)),
                   scale(mul(h2,add(ss,poly(-1))),2)),
               mul(mul(h2,h2),add(poly(1),scale(mul(ss,inv(rr)),-1))))

for v in (F(0),F(1,2),F(1)):
    assert series(poly(v))[:4] == (0,356,-86250-356*v,16292340+126736*v)
assert series(poly(0,1)) == (0,356,-86250,16291984,-2327515539,182813292304)

C,A,D,M = [k*550**2 for k in (356,86250,16292340,126736)]
K = -2327515539*550**2
L = 182813292304*550**2 + C-D
assert L == 55296092596800000
assert 100*(550**2*5*10**12+2*C+A) < M*10**15
assert 100*D < M*10**15 and D > 2*M and D+2*M < 10**15
assert 550**2*5*10**18+A+C < 2*10**24

def rad(j):
    a = pell(j)[0]**2 + 44
    return a, a*a+1100

uv = rad(1)[1]*rad(3)[1]
assert isqrt(uv)**2 != uv

def tau(j):
    assert j > 0
    return 2*pell(2*j)[0]

scale_int = 10**1000
for n,ell in ((2,4),(3,5),(3,6),(4,7),(4,8),(5,8),
              (5,9),(6,10),(6,11),(6,12),(7,11),(7,12)):
    I = C*tau(2*ell-n)-C*tau(ell-n)-A*tau(2*ell-2*n)+D*tau(2*ell-3*n)
    if ell == 2*n:
        I += K
    a,U = rad(n)
    b,V = rad(n+ell)
    part = 1100**2*250*pell(2*ell)[1]**2-b*b*U-a*a*V
    root = isqrt(U*V*scale_int**2)
    lo = (part-I)*scale_int+2*a*b*root
    hi = lo+2*a*b
    if ell == 2*n or 3*ell > 5*n:
        assert 0 < lo < hi < scale_int
    else:
        assert -scale_int < lo < hi < 0
    print(n,ell,"+" if lo > 0 else "-")

for t,tt,p,expected in ((1,3,677,(27,246)),
                         (3,8,677,(246,630)),
                         (3,9,313,(299,302))):
    n,ell = E+S*t,S*(tt-t)
    assert 3*n < 2*ell and ell < 2*n
    assert all(p % j for j in range(2,isqrt(p)+1))
    x,y = (W(pell(E+S*j,p)[1]) % p for j in (t,tt))
    assert (x,y) == expected and x*y % p
    assert pow(x,(p-1)//2,p) != pow(y,(p-1)//2,p)
    print("frozen",t,tt,p,x,y)

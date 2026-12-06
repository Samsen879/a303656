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
sigma = 550**2

def poly(*cs):
    return tuple(F(cs[i]) if i < len(cs) else F(0) for i in range(10))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def scale(a,k):
    return tuple(k*x for x in a)

def mul(a,b):
    return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(10))

def inv(a):
    assert a[0] == 1
    c = [F(1)]
    for i in range(1,10):
        c.append(-sum(a[j]*c[i-j] for j in range(1,i+1)))
    return tuple(c)

def sqrt(a):
    assert a[0] == 1
    c = [F(1)]
    for i in range(1,10):
        c.append((a[i]-sum(c[j]*c[i-j] for j in range(1,i)))/2)
    return tuple(c)

r = inv(poly(1,178,1))
uQ = mul(poly(0,1),r)
s = inv(scale(add(poly(1),sqrt(add(poly(1),scale(mul(uQ,uQ),17600)))),F(1,2)))
f = add(poly(1),scale(mul(mul(r,r),mul(s,s)),-1))
g = scale(mul(poly(0,1),add(poly(1),scale(f,-1))),-356)
assert f == (0,356,-86250,16292340,-2327642275,182843997304,
             23345453158636,-13893037770166600,3541966952466574555,
             -604900434875565165700)
assert g[:6] == (0,-356,126736,-30705000,5800073040,-828640649900)
f,g = tuple(map(int,f)),tuple(map(int,g))

q0 = 2*pell(2)[0]-1
assert q0 == 6234839205156001
tail = 10**20

def unit_interval(terms,error):
    lo = hi = F(0)
    for exponent,coefficient in terms:
        a = F(coefficient,q0**exponent)
        b = F(coefficient,(q0+1)**exponent)
        lo += min(a,b)
        hi += max(a,b)
    lo -= error
    hi += error
    k = lo//1
    assert k < lo <= hi < k+1
    return k

pairs = ((f[7],-g[3]),(-f[7],g[4]))
largest = max(abs(c) for pair in pairs for c in pair)
err = F(sigma*(tail+largest),q0*q0)
for (a,b),want in zip(pairs,((-674059,0,-674059),(674058,0,674058))):
    assert min(abs(a),abs(b),abs(a+b))*q0 > tail+largest
    assert sigma*((abs(a)+abs(b))*q0+tail) < q0**3
    assert tuple(unit_interval([(1,sigma*c)],err)
                 for c in (a,b,a+b)) == want
    print("fixed exponent",want)

mid = g[4]-g[3]
assert mid*q0 > tail and sigma*(mid*q0+tail) < q0*q0
assert unit_interval([(1,sigma*mid)],F(sigma*tail,q0*q0)) == 0
K = f[9]+g[5]-f[7]-g[3]
assert K == -604886542666404944000
assert 7*10**30 < abs(K)*q0*q0
assert sigma*(abs(K)*q0*q0+7*10**30) < q0**4
assert q0*sum(map(abs,f[1:9]+g[1:6]))+abs(f[9])+6*10**30 < tail*q0

def rad(j):
    a = pell(j)[0]**2+44
    return a,a*a+1100

uv = rad(1)[1]*rad(5)[1]
assert isqrt(uv)**2 != uv

def trace(j):
    return 2*pell(2*j)[0] if j else 1

def integer(n,l):
    terms = [(f[j],2*l-j*n) for j in range(1,10)]
    terms += [(g[j],l-j*n) for j in range(1,6)]
    return sigma*sum(c*trace(h) for c,h in terms if h>=0)

B = 10**1800
cases = ((3,10,-674059),(4,13,0),(5,17,-674059),(6,20,-1),
         (7,23,0),(2,7,0),(4,14,0),(3,11,674058),(5,18,674058),
         (4,15,0),(6,22,0),(2,8,-1),(3,12,-1))
for n,l,k in cases:
    a,U = rad(n)
    b,V = rad(n+l)
    part = 1100**2*250*pell(2*l)[1]**2-b*b*U-a*a*V
    root = isqrt(U*V*B**2)
    lo = (part-integer(n,l))*B+2*a*b*root
    assert k*B < lo < lo+2*a*b < (k+1)*B
    print(n,l,k)

p = 677
assert all(p % d for d in range(2,isqrt(p)+1))
for t,tt,want in ((1,5,(27,217)),(2,9,(291,79)),(3,13,(246,231)),
                  (3,14,(246,27)),(3,15,(246,291))):
    assert 3*(E+S*t) < S*(tt-t) < 4*(E+S*t)
    a,b = (W(pell(E+S*j,p)[1]) % p for j in (t,tt))
    assert (a,b) == want and a*b % p and pow(a,338,p) != pow(b,338,p)
    print("frozen",t,tt,a,b)

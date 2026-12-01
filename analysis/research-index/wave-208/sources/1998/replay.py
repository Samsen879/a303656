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
    return tuple(F(cs[i]) if i<len(cs) else F(0) for i in range(8))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def mul(a,b):
    return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(8))

def inv(a):
    assert a[0] == 1
    c = [F(1)]
    for i in range(1,8):
        c.append(-sum(a[j]*c[i-j] for j in range(1,i+1)))
    return tuple(c)

def sqrt(a):
    assert a[0] == 1
    c = [F(1)]
    for i in range(1,8):
        c.append((a[i]-sum(c[j]*c[i-j] for j in range(1,i)))/2)
    return tuple(c)

def scale(a,k):
    return tuple(k*x for x in a)

r = inv(poly(1,178,1))
uQ = mul(poly(0,1),r)
s = inv(scale(add(poly(1),sqrt(add(poly(1),scale(mul(uQ,uQ),17600)))),F(1,2)))
f = add(poly(1),scale(mul(mul(r,r),mul(s,s)),-1))
g = scale(mul(poly(0,1),add(poly(1),scale(f,-1))),-356)
assert f == (0,356,-86250,16292340,-2327642275,182843997304,
             23345453158636,-13893037770166600)
assert g[:5] == (0,-356,126736,-30705000,5800073040)
f,g = tuple(map(int,f)),tuple(map(int,g))

q0 = 2*pell(2)[0]-1
assert q0 == 6234839205156001
assert 88*(q0+1) < 10*sigma*f[5] < 89*q0
assert 5000*100 < f[5] and 100*7*10**12 < g[2]*10**15
assert 100*(5*10**18+11*10**12) < abs(g[3])*10**15
assert 100*4*10**9 < f[5]*10**15
assert 100*g[2] < f[5] < g[2]*10**13
assert 101*sigma*max(g[2],-g[3]) < q0
assert 2*sigma*(f[5]+max(g[2],-g[3])*q0) < q0*q0
assert sigma*(g[2]-g[3]+6000) < q0
K = f[7]+g[4]-f[5]-g[2]
assert K == -13893214814217600
assert 6*10**24 < abs(K)*10**30 and 2*sigma*abs(K) < 10**30

def rad(j):
    a = pell(j)[0]**2+44
    return a,a*a+1100

uv = rad(1)[1]*rad(4)[1]
assert isqrt(uv)**2 != uv

def trace(j):
    return 2*pell(2*j)[0] if j else 1

def integer(n,l):
    terms = [(f[j],2*l-j*n) for j in range(1,8)]
    terms += [(g[j],l-j*n) for j in range(1,5)]
    return sigma*sum(c*trace(h) for c,h in terms if h>=0)

B = 10**1500
cases = ((3,7,8),(4,9,-1),(5,12,8),(8,19,0),(6,14,0),
         (2,5,-1),(4,10,-1),(3,8,-9),(4,11,-1),(5,13,-9),
         (6,16,-1),(2,6,-1),(3,9,-1))
for n,l,k in cases:
    a,U = rad(n)
    b,V = rad(n+l)
    part = 1100**2*250*pell(2*l)[1]**2-b*b*U-a*a*V
    root = isqrt(U*V*B**2)
    lo = (part-integer(n,l))*B+2*a*b*root
    assert k*B < lo < lo+2*a*b < (k+1)*B
    print(n,l,k)

for t,tt,p,want in ((1,4,677,(27,550)),(3,10,677,(246,425)),
                    (2,7,313,(69,158)),(3,12,313,(299,88))):
    n,l = E+S*t,S*(tt-t)
    assert 2*n < l < 3*n
    assert all(p%d for d in range(2,isqrt(p)+1))
    a,b = (W(pell(E+S*j,p)[1])%p for j in (t,tt))
    assert (a,b) == want and a*b%p
    assert pow(a,(p-1)//2,p) != pow(b,(p-1)//2,p)
    print("frozen",t,tt,p,a,b)

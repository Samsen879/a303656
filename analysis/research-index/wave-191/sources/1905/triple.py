from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell,W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
x,y = BASE
assert x*x-250*y*y == 1

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def raw(t,m):
    return W(pell(E+S*t,m)[1])%m

def P(x):
    return (x*x+178*x+1)**2+17600*x*x

for p,w in ((2,1),(3,2),(5,4),(11,5),(23,5)):
    assert pell(S,p) == (1,0) and raw(0,p) == w
for p in (37,89):
    assert pell(2*S,p) == (1,0)
assert P(1) == 2**4*5**5 and P(-1) == 2**6*3*11*23
assert 49284 == (2*3*37)**2 and 356 == 4*89

A,B = 77450,17545460
q = 1700375449
assert B*B-356*A*B+49284*A*A == 2**8*5**2*11*q and prime(q)
u = -B*pow(A,-1,q)%q
assert u == 423501935 and (u*u+356*u+49284)%q == 0
assert (u**3-2*u+356)%q == 0

roots = (465510272,1658367112,1494267923,1482980684)
assert len(set(roots)) == 4 and all(P(x)%q==0 for x in roots)
assert (roots[0]*roots[3]-roots[1]**2)%q == 0

z = 244232932
assert (z*z-250)%q == 0
def scalar(point):
    x,y = point
    return (x+z*y)%q

g,a = scalar(pell(2*S,q)),scalar(pell(2*E,q))
T = 70848977
assert (g,a) == (117037980,436579129)
assert T == 2473*28649 and prime(2473) and prime(28649)
assert pow(g,T,q) == 1 and all(pow(g,T//p,q)!=1 for p in (2473,28649))
tests = [pow(x*pow(a,-1,q)%q,T,q) for x in roots]
assert tests == [504337616,1196037833,1196037833,504337616]
print("exception roots",roots,"actual coset tests",tests)

p,d,t = 6829,683,648
assert prime(p) and prime(d)
assert pell(2*S*d,p) == (1,0) and pell(2*S,p) != (1,0)
assert [raw(t+3*i,p) for i in range(3)] == [0,0,1119]
assert pell(S*d,p*p)[1] == p*5504
v = [raw(4152605+i*d,p**3) for i in range(3)]
assert v == [120607754335,135335469382,298782967978]
assert all(x%p==0 for x in v)
assert [x//p%p for x in v] == [1321,0,5508] and v[1]//p**2 == 2902
assert pell(S*d*p,p*p)[1] == 0
assert [raw(t+i*d*p,p*p) for i in range(3)] == [776*p]*3
print("pair-only", [0,0,1119], "triple valuations", [1,2,1])
print("stable triple", [1,1,1])

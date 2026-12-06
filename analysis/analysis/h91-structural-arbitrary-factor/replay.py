from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell,W,E,S = (ns[k] for k in ("pell","W","E","S"))

def trim(a):
    while a and not a[-1]:
        a.pop()
    return a

def gcd_degree(a,b,p):
    a,b = list(a),list(b)
    while b:
        inv = pow(b[-1],-1,p)
        while a and len(a)>=len(b):
            d = len(a)-len(b)
            c = a[-1]*inv
            for i,x in enumerate(b):
                a[i+d] = (a[i+d]-c*x)%p
            trim(a)
        a,b = b,a
    return len(a)-1

p = 79
P = [1,356,49286,356,1]
assert P[2] == 178**2+2+17600
assert 31**2%p == 250%p
x,y = pell(2,p)
q = (x+31*y)%p
assert q

def compose(c,r):
    a = [0]*(4*r+1)
    for j,x in enumerate(P):
        a[r*j] = x*pow(c,j,p)%p
    return a

def derivative(a):
    return trim([j*x%p for j,x in enumerate(a) if j])

for r,j,n0,ell0 in ((2,7,1,4),(1,129,2,259),(2,261,3,392)):
    s = r+j
    A = compose(pow(q,-n0,p),r)
    B = compose(pow(q,-n0-ell0,p),s)
    assert gcd_degree(A,derivative(A),p)==gcd_degree(B,derivative(B),p)==0
    common = gcd_degree(A,B,p)
    assert len(B)-1-common >= 4*j
    print("ray",j,r,len(A)-1,len(B)-1,common,6*(r+s))

for t,tt,p,want in ((1,130,5483,(2724,4854)),
                    (1,131,65267,(45106,40616))):
    assert all(p%d for d in range(2,isqrt(p)+1))
    a,b = (W(pell(E+S*j,p)[1])%p for j in (t,tt))
    assert (a,b)==want and a*b%p
    assert pow(a,(p-1)//2,p)!=pow(b,(p-1)//2,p)
    print("orbit",t,tt,p,a,b)
assert 129*(E+S)<130*S<130*(E+S)

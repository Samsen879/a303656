"""Check literal Pell gates, bounded signed candidates, and Gaussian decoding."""
from ast import literal_eval
from fractions import Fraction
from hashlib import sha256
from math import isqrt
from pathlib import Path

source = Path("sources/1943/h91_crossphase.py").read_bytes()
assert sha256(source).hexdigest() == "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
data = dict(line.split(" = ", 1) for line in source.decode().splitlines()
            if line.startswith(("E = ", "S = ", "BASE = ")))
E, S, BASE = (literal_eval(data[key]) for key in ("E", "S", "BASE"))

def pell(n, m):
    def multiply(a, b):
        x, z = a
        y, w = b
        return ((x*y+250*z*w)%m, (x*w+y*z)%m)
    a = (1, 0)
    for bit in bin(n)[2:]:
        a = multiply(a, a)
        if bit == "1":
            a = multiply(a, BASE)
    return a

assert E%2 == S%2 == 0
assert pell(E//2,25) == (1,4) and pell(S//2,25) == (1,0)
assert pell(E,25) == (1,8) and pell(S,25) == (1,0)
assert pell(E,11) == pell(S,11) == (1,0)
assert (11%3, 3**2-11, Fraction(44,4)) == (2,-2,11)

def W(z):
    return (100*z*z+36)*z*z+5

def N(a):
    return a[0]**2+a[1]**2

def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def add(*args):
    return tuple(map(sum,zip(*args)))

def gaussian_gcd(a,b):
    while b != (0,0):
        t = mul(a,(b[0],-b[1]))
        q = tuple(round(Fraction(v,N(b))) for v in t)
        d = mul(q,b)
        v = tuple(x-y for x,y in zip(a,d))
        assert N(v)<N(b)
        a,b = b,v
    return a

def decode(z,s,R,J):
    A = 100*z*z+18
    assert A*A==100*W(z)-176
    P, P_rem = divmod(-3*R-4*s,10)
    B, B_rem = divmod(R+3*s,5)
    assert P_rem==B_rem==0
    B+=2*s*z*z
    assert B%2 and P*P+J*J==R*B
    g=gaussian_gcd((R,0),(P,J))
    assert N(g)==R
    rho=(g[0],-g[1])
    eta=tuple(v//R for v in mul((P,J),rho))
    assert mul(g,eta)==(P,J)
    assert (R+2*P-2*B,2*P+3*B)==(-s*(4*z*z+2),s*(6*z*z+1))
    out=add(mul(rho,rho),mul((3,0),mul(rho,eta)),mul((5,0),mul(eta,eta)))
    assert N(out)==W(z) and N(mul(out,(2,1)))==5*W(z)
    K,K_rem=divmod(11*R+s*A,10)
    assert K_rem==0 and K*K-11*J*J==W(z)
    return tuple(sorted(map(abs,out)))

def candidates(z,s):
    cap=isqrt((50*W(z)-16)//9)
    out=[]
    for R in range(2*s%10,cap+1,10):
        q=11*R*R+s*(200*z*z+36)*R-16
        if q>=0 and q%100==0 and (j:=isqrt(q//100))**2==q//100:
            out.append((R,j))
    return out

assert decode(4,1,202,105)==(30,159)
assert W(4)==26181 and W(4)%27==18
assert isqrt((50*W(12)-16)//9)==3398 and candidates(12,1)==[]
assert (2788,226) in candidates(12,-1)
assert decode(12,-1,2788,226)==(383,1390)
p=1439
assert all(p%d for d in range(2,isqrt(p)+1))
assert pow(11,(p-1)//2,p)==p-1
X,Z=pell(E+205*S,p*p)
assert (X*X-250*Z*Z)%p**2==1
assert W(Z)%p**2==276*p
print("Z=4 positive with v3(W)=2; Z=12 minus cap 3398 with no plus solution")
print("literal t=205: inert real norm veto, v1439(W)=1, quotient 276")

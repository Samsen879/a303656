from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

src = Path(sys.argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
)
ns = {}
exec(compile(src, sys.argv[1], "exec"), ns)
E, S, pell, W = (ns[k] for k in ("E", "S", "pell", "W"))
assert pell(E//2, 25) == (1, 4) and pell(S//2, 25) == (1, 0)
assert pell(E, 2)[1] == pell(S, 2)[1] == 0
assert pell(E, 11) == pell(S, 11) == (1, 0)

def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u

def conj(a):
    return a[0], -a[1]

def norm(a):
    return a[0]**2 + a[1]**2

def gcd_gauss(a, b):
    while b != (0, 0):
        n = norm(b)
        x, y = mul(a, conj(b))
        q = ((2*x+n)//(2*n), (2*y+n)//(2*n))
        u, v = mul(q, b)
        a, b = b, (a[0]-u, a[1]-v)
    return a

def recover(z, s, R, J):
    assert R > 0 and R % 10 == 2*s % 10
    assert 9*R*R <= 50*W(z)-16
    P = -(3*R+4*s)//10
    B = 2*s*z*z+(R+3*s)//5
    assert P*P+J*J == R*B
    G = gcd_gauss((R, 0), (P, J))
    assert norm(G) == R
    rho = conj(G)
    x, y = mul((P, J), rho)
    assert x % R == y % R == 0
    eta = x//R, y//R
    terms = (mul(rho,rho), mul((3,0),mul(rho,eta)), mul((5,0),mul(eta,eta)))
    pi = tuple(map(sum, zip(*terms)))
    assert norm(pi) == W(z) and norm(mul(pi,(2,1))) == 5*W(z)
    K = (11*R+s*(100*z*z+18))//10
    assert K*K-11*J*J == W(z)
    return pi, K

assert recover(4, 1, 202, 105) == ((30,159), 384)
assert W(4) % 27 == 18
assert recover(12, -1, 2788, 226) == ((383,-1390), 1625)
limit = isqrt((50*W(12)-16)//9)
assert limit == 3398
assert not any(isqrt(Q)**2 == Q for R in range(2,limit+1,10)
               if (Q := 11*R*R+(200*12**2+36)*R-16) >= 0)

p = 1439
assert pow(11, (p-1)//2, p) == p-1
assert W(pell(E+205*S, p*p)[1]) % (p*p) == 276*p
print("Protected checks, signed inverse, and frozen norm objection verified")


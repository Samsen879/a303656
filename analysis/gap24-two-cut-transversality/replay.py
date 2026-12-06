from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import factorial
from pathlib import Path
from runpy import run_path

p = Path("two_row.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "0ab48ff6513b98334e6e400ecb682a68cdb6f04c35d53930786f923beda0dee6"
)
g = run_path(str(p))
H,Z,d1,d2 = (g[k] for k in ("H","Z","d1","d2"))
rho = F(1,8192)

def atan_bounds(q):
    s = sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(20))
    return s,s+F(1,41*q**41)

a,b = atan_bounds(5)
c,d = atan_bounds(239)
pi0,pi1 = 16*a-4*d,16*b-4*c

# Bounds for N(sH,gapH)/H from alternating integrated sinc terms.
def bounds(s,gap):
    a,b = s,s+gap
    assert 0 < a <= b < 1
    lo = hi = F(0)
    for j in range(13):
        k = 2*j+2
        moment = (a**k+b**k-(b-a)**k)/((k-1)*k)
        low = moment*F(1,2*factorial(k-1))*(pi0/2)**(2*j)
        high = moment*F(1,2*factorial(k-1))*(pi1/2)**(2*j)
        if j == 12:
            hi += high
        elif j%2:
            lo -= high
            hi -= low
        else:
            lo += low
            hi += high
    return lo,hi

def enclose(x):
    q = 2**60
    n = x*q//1
    return F(n,q),F(n+1,q)

def energy(lo,hi,gap):
    return bounds(lo,gap[0])[0],bounds(hi,gap[1])[1]

for phase,u,v,sgn in (
    (73,(227093,52271),(2129,215),1),
    (181,(1508,431),(-1002126712756,-823980553345),-1),
):
    pen = g["g"]["pencil"]
    l = pen(d1+1080,u,phase,0,41,1,H//3)(73,False)
    r = pen(d1,v,phase,3,73,sgn,H//2)(41,False)
    L = g["shifted"](d2+1080,u,phase,0,41,73,1,H//3,l)
    R = g["shifted"](d2,v,phase,3,73,41,sgn,2*H//3,r)
    g1,g2 = F(r[2]-l[2],H),F(R[2]-L[2],H)
    assert F(1,8) < g1 < g2 < F(1,2) and g2-g1 > F(1,8)
    assert -3*l[4]*r[4] == -3*L[4]*R[4] < 0
    assert r[2] < L[2]-H
    U = l[2]-F(H,2)
    gs1,gs2 = enclose(g1),enclose(g2)
    lo,hi = F(1,4),F(19,40)
    for s,du,dv in product((lo,hi),(-rho,rho),(-rho,rho)):
        J = U+H*du,R[2]-H+H*(s+dv)
        for rows,want in (((l,r),(F(1,2)-du,F(1,2)-du+g1)),
                          ((L,R),(s+dv+g2,s+dv))):
            I = [(max(J[0],w[2]-H,w[5]+H),min(J[1],w[2])) for w in rows]
            assert tuple((b-a)/H for a,b in I) == want

    target = energy(F(1,2),F(1,2),gs1)
    assert energy(lo,lo,gs2)[1] < target[0] < target[1] < energy(hi,hi,gs2)[0]
    for _ in range(37):
        s = (lo+hi)/2
        a,b = energy(s,s,gs2)
        if b < target[0]:
            lo = s
        elif a > target[1]:
            hi = s
        else:
            raise AssertionError("insufficient bracket precision")

    for du,dv,positive in ((rho/2,rho/2,True),(-rho/2,-rho/2,False),
                           (rho/2,-rho/2,False),(-rho/2,rho/2,True)):
        a,b = energy(F(1,2)-du,F(1,2)-du,gs1)
        c,d = energy(lo+dv,hi+dv,gs2)
        assert (c > b) if positive else (d < a)
    print("PASS phase",phase)

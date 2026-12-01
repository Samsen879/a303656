from dataclasses import dataclass
from fractions import Fraction as Q

@dataclass(frozen=True)
class K:
    a: Q = Q(0)
    b: Q = Q(0)
    def __add__(u, v):
        v = v if isinstance(v, K) else K(Q(v))
        return K(u.a+v.a, u.b+v.b)
    __radd__ = __add__
    def __neg__(u):
        return K(-u.a, -u.b)
    def __sub__(u, v):
        return u + (-v)
    def __rsub__(u, v):
        return -u + v
    def __mul__(u, v):
        v = v if isinstance(v, K) else K(Q(v))
        return K(u.a*v.a+10*u.b*v.b, u.a*v.b+u.b*v.a)
    __rmul__ = __mul__
    def __truediv__(u, v):
        v = v if isinstance(v, K) else K(Q(v))
        return u*K(v.a, -v.b)*Q(1, v.a*v.a-10*v.b*v.b)
    def __pow__(u, k):
        return u*(u**(k-1)) if k else K(1)

def contact(r, w):
    def f(v):
        return v**4+356*v**3+49286*v*v+356*v+1
    assert w*w == f(r)
    a = (4*r**3+1068*r*r+98572*r+356)/(2*w)-2*r
    c = w-r*r-a*r
    d = 356-2*a
    e = 49286-a*a-2*c+2*r*d
    assert r != K() and d*r+e != K()
    for v in range(5):  # Difference has degree at most four.
        assert K(f(v)) == (v*v+a*v+c)**2+(v-r)**2*(d*v+e)
    return d, e

s = K(0, 1)
assert 6**2 % 13 == 10
assert all((3*i**4+712*i**3+49286*i*i-1) % 13 for i in range(13))

h, j = -28262555378, 85102651917
rho = Q(8802, 158778401)
assert contact(K(Q(-178,4401)), K(Q(-158778401,19368801))) == (
    K(rho*rho*h), K(rho*rho*j))
x, y, z, ell = 66301415287, -226100443024, -304805, -21094521295365506
H = y*y-h*z*z
assert H > 0 and h*x*x+j*H == 10*ell*ell
T, Y = (x*y-s*z*ell)/H, (s*ell*y-h*x*z)/H
assert Y*Y-h*T*T == K(j)
assert (2*h*T)**2-h*(2*Y)**2 == K(-4*h*j)

M = 3363711
d, e = contact((89+35*s)/39, -(974150+249200*s)/1521)
assert d == (1259015360+492209312*s)/M
assert e == (-464490308824160-149891921769632*s)/(M*M)
def mod(a, m):
    a = Q(a)
    return a.numerator*pow(a.denominator, -1, m) % m
u = (d+e)/10**5
assert (mod(u.a,8), mod(u.b,8)) == (3,6)
u = d/10**5
assert (mod(u.a,2), mod(u.b,2)) == (0,1)
A, B = d*M*M, e*M*M
assert ((A.a+A.b)%9, (B.a+B.b)%9) == (6,8)
g2 = K(39480499,12484830)**2
assert (g2.a%4, g2.b%4) == (1,0)
assert all(((a*a+10*b*b)%8, 2*a*b%8) not in ((3,0),(7,0))
           for a in range(8) for b in range(8))
assert 712*24**2+17604 == 654**2  # Demonstrated chart control.
print("PASS")

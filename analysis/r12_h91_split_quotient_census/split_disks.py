from fractions import Fraction as F
from math import isqrt

class K(tuple):
    def __new__(cls, a=0, b=0):
        return tuple.__new__(cls, (F(a), F(b)))
    def __neg__(u):
        return K(-u[0], -u[1])
    def __add__(u, v):
        v = v if isinstance(v, K) else K(v)
        return K(u[0]+v[0], u[1]+v[1])
    __radd__ = __add__
    def __sub__(u, v):
        return u + (-v)
    def __mul__(u, v):
        v = v if isinstance(v, K) else K(v)
        a,b = u
        c,d = v
        return K(a*c+222*b*d, a*d+b*c)
    __rmul__ = __mul__
    def __truediv__(u, v):
        a,b = v if isinstance(v, K) else K(v)
        return u*K(a,-b)*(1/(a*a-222*b*b))

A,B,C = K(740,50),K(52150,3500),K(150,10)
P = K(5),K(375,25)
assert P[1]*P[1] == P[0]*(P[0]*P[0]+A*P[0]+B)

def add(P,Q,a,b,p=0):
    if P is None or Q is None:
        return Q if P is None else P
    x,y = P
    u,v = Q
    if x == u and ((y+v)%p == 0 if p else y+v == K()):
        return None
    n,d = (3*x*x+2*a*x+b,2*y) if x == u else (v-y,u-x)
    m = n*pow(d,-1,p)%p if p else n/d
    X = m*m-a-x-u
    Y = m*(x-X)-y
    return (X%p,Y%p) if p else (X,Y)

def rd(u,p,r,k=1):
    a,b = u
    D = a.denominator*b.denominator
    a,b = int(a*D),int(b*D)
    U,m,q = 1,p**k,p
    while D%p == 0:
        D //= p
        U *= p
    while q < m*U:
        r = next(r+j*q for j in range(p) if ((r+j*q)**2-222)%(p*q)==0)
        q *= p
    v = (a+b*r)%q
    assert v%U == 0
    return v//U*pow(D,-1,m)%m

rows = []
for p,r,N in [(13,1,20),(17,16,16),(31,6,28),(31,25,28)]:
    assert (r*r-222)%p == 0
    a,b,c = [rd(t,p,r) for t in (A,B,C)]
    assert b*(a*a-4*b)%p
    pts = [(x,y) for x in range(p) for y in range(p)
           if (y*y-x*(x*x+a*x+b))%p==0]
    assert len(pts)+1 == N
    if p != 31:
        continue
    assert sum(y==0 for x,y in pts)==3
    V = tuple(rd(t,p,r) for t in P)
    orbit = [None]
    for _ in range(14):
        orbit.append(add(orbit[-1],V,a,b,p))
    assert orbit.index(None,1)==(7 if r==6 else 14)
    vals = []
    for U in orbit[:-1]:
        for T in (None,(0,0)):
            S = add(U,T,a,b,p)
            vals.append(None if S is None else (S[0]-5)*pow(c,-1,p)%p)
    rows.append(vals)
assert [divmod(i,2) for i,(a,b) in enumerate(zip(*rows)) if a==b] == [
    (0,0),(1,0),(13,0)]
Q = None
for _ in range(14):
    Q = add(Q,P,A,B)
z = -Q[0]/Q[1]
assert [rd(z,31,r,2) for r in (6,25)] == [775,682]
assert 5*(25-22)%31 == 15
assert (210*25**2-400*22**2)%31 == 22
c = 31**2*Q[0]
assert [rd(c,31,r) for r in (6,25)] == [pow(j*j,-1,31) for j in (25,22)]
print("PASS: three slope disks and leading residues")
pi=K(15,1)
assert pi*pi==3*K(149,10) and B==350*K(149,10)
assert B/(pi*pi)==K(F(350,3))
assert 31%5 and C[0]*C[0]-222*C[1]*C[1]==300

# Independent exact polynomial identities for the diagonal covers.
import sympy as S
z,x,t = S.symbols("z x t")
y=z*(x+280)-1400
D=x*x-(z*z+50)*x-280*z*z+2800*z-7000
M=(z*z+5*z+280)*x+280*z*z-1400*z-21000
assert S.rem((x+300)*(((x-75)*(x-70))**2-5*(y+75*(x-70))**2)
             -(z*z-10*z-50)*M*M,D,x)==0
assert S.expand(S.discriminant(D,x).subs(z,t-70))==t**4-280*t**3+30620*t*t-1554000*t+5550**2
assert [D.subs({x:a,z:-70}) for a in (-300,5250)]==[0,0]
assert S.factor((x*(x-70)*(x+300)-y*y))==S.factor((x+280)*D)
print("PASS: quotient and diagonal-cover maps")

from fractions import Fraction as F
from itertools import product
from math import isqrt

B = -208725
P, Q, T = (759,16698), (460,-1150), (0,0)
ds, ps = (1,10,11,110), (7,17,31)
c1,c2,c3,c4 = F(-34,5),F(-141,5),F(8,5),F(29,2)

def add(A,C,p):
    if A is None: return C
    if C is None: return A
    x,y = A
    u,v = C
    if x == u and (y+v)%p == 0: return None
    m = ((3*x*x+B)*pow(2*y,-1,p) if x == u
         else (v-y)*pow(u-x,-1,p)) % p
    z = (m*m-x-u) % p
    return z, (m*(x-z)-y)%p

def table(A,p):
    A = tuple(a%p for a in A)
    out = [None]
    while True:
        R = add(out[-1],A,p)
        if R is None: return out
        out.append(R)

def uvle(A,p):
    if A is None: return (1,0,1,0)
    def m(q):
        q = F(q)
        return q.numerator*pow(q.denominator,-1,p)%p
    x,y = A
    x0,z0 = m(F(x+235,25)),m(F(y,125))
    L = m(c1)*x0+2*m(c3)
    # Two projective charts for t=b/a, including t=infinity.
    a,b = (x0*x0-58)%p,(L+2*z0)%p
    if not (a or b):
        a,b = (L-2*z0)%p,(m(c1)**2-4*x0-4*m(c2))%p
    assert a or b
    S = (x0*b*b-m(c1)*a*b-2*a*a)*pow(2,-1,p)%p
    inv = pow(S,-1,p)
    u = (a*a+a*b-m(F(5,2))*b*b)*inv%p
    v = (a*b+m(F(1,2))*b*b)*inv%p
    ell = (a*a+a*b+3*b*b)*inv%p
    return u,v,ell,-u*v*pow(5,-1,p)%p

def mask(A,p,integral=False):
    u,v,ell,e = uvle(A,p)
    sq = {j*j%p for j in range(p)}
    if e == 0:
        assert ell*ell%p == 1
        if not integral: return 255
        vals = (-89*pow(2*sign*d,-1,p)%p in sq
                for d,sign in product(ds,(1,-1)))
    else:
        roots = [h for h in range(p) if h*h%p==(1+e)%p]
        vals = (any((sign*ell*ell-h)*pow(e*d,-1,p)%p in sq
                    for h in roots) for d,sign in product(ds,(1,-1)))
    return sum(1<<i for i,val in enumerate(vals) if val)

def joint(V,integral):
    out = 255
    for A,p in zip(V,ps):
        out &= mask(A,p,p in integral)
    return out

tables = [[table(A,p) for A in (P,Q,T)] for p in ps]
for p,N in zip(ps,(8,16,32)):
    assert 1+sum((y*y-x*(x*x+B))%p==0
                 for x,y in product(range(p),repeat=2)) == N
assert all(16%len(row)==0 for bundle in tables for row in bundle)

def state(i,j,k):
    return tuple(add(add(A[i%len(A)],C[j%len(C)],p),J[k],p)
                 for p,(A,C,J) in zip(ps,tables))

states = {state(i,j,k) for i,j,k in product(range(16),range(16),range(2))}
assert len(states)==128
assert {A for A in tables[0][0] if mask(A,7)} == {None,(0,0),(3,3),(5,2)}
for ints, total, counts in (
    ((),32,(32,32,32,32)), ((7,),32,(16,32,32,16)),
    ((17,),32,(32,16,16,32)), (ps,24,(16,12,12,16)),
):
    vals = [joint(V,ints) for V in states]
    assert sum(bool(x) for x in vals)==total
    assert tuple(sum(bool(x&(3<<(2*j))) for x in vals)
                 for j in range(4)) == counts

V = state(2,1,0)
assert V == ((5,2),(16,7),(22,8))
assert joint(V,()) == 90 and joint(V,(7,)) == 24

for A,p,h,z in zip(state(0,8,0),ps,(1,1,22),(1,15,4)):
    _,_,ell,e = uvle(A,p)
    assert h*h%p == (1+e)%p
    r = ((ell*ell-h)*pow(e,-1,p) if e else -89*pow(2,-1,p))%p
    assert r == z and pow(r,(p-1)//2,p)==1

x,y = map(F,Q)
for _ in range(3):
    m = (3*x*x+B)/(2*y)
    z = m*m-2*x
    x,y = z,m*(x-z)-y
x0,z0 = (x+235)/25,y/125
t = (2*z0+c1*x0+2*c3)/(x0*x0-4*c4)
S = (x0*t*t-c1*t-2)/2
u,v = (1+t-F(5,2)*t*t)/S,(t+t*t/2)/S
h2 = 1-u*v/5
assert h2>0 and isqrt(h2.numerator)**2 != h2.numerator
print("Joint reduction states and both rational controls verified")

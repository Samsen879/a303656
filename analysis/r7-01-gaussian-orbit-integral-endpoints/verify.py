from fractions import Fraction as F
from itertools import product
def g(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def cj(a): return a[0],-a[1]
def norm(a): return sum(x*x for x in a)
def div(a,b): return tuple(F(x,norm(b)) for x in g(a,cj(b)))
def powg(a,r):
    if r<0: a,r=cj(a),-r
    out=(1,0)
    for _ in range(r):out=g(out,a)
    return out
b=g((2,1),(3,2))
assert b==(4,7) and norm(b)==65
zeta=div(b,cj(b))
assert all(x.denominator==65 for x in zeta)
eta=div((2,1),(2,-1))
assert norm(eta)==1 and all(x.denominator==5 for x in eta)
def integral(x): return all(F(y).denominator==1 for y in x)
for r,sgn,k in product(range(-14,15),range(2),range(-5,6)):
    e=powg(eta,k)
    a=b if sgn==0 else cj(b)
    point=g(e,g(powg(zeta,r),a))
    if integral(point):
        assert r in ((-1,0) if sgn==0 else (0,1))
        assert point in (g(e,b),g(e,cj(b)))
bad=g(zeta,b)
assert not integral(bad) and g(cj(zeta),bad)==b
# When S omits both 5 and 13, conjugating only the 5-direction
# makes another true integral point outside the dihedral unit orbit.
other=g(cj((2,1)),(3,2))
assert integral(other) and norm(other)==norm(b) and other not in     {g(u,a) for u in [(1,0),(-1,0),(0,1),(0,-1)] for a in [b,cj(b)]}
print("PASS: Gaussian orbit endpoints, inverse-phase denominator repair, and scope control.")

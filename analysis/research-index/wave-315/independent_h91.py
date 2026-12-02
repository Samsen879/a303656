"""Independent genus-five profiles and symbolic eliminations."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd

class Poly:
    count=7
    def __init__(self,x):
        self.data=x if isinstance(x,dict) else {} if not x else {(0,)*self.count:x}
    def __add__(self,b):
        b=b if isinstance(b,Poly) else Poly(b)
        d=self.data.copy()
        for k,v in b.data.items(): d[k]=d.get(k,0)+v
        return Poly({k:v for k,v in d.items() if v})
    __radd__=__add__
    def __neg__(self):
        return Poly({k:-v for k,v in self.data.items()})
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return -self+b
    def __mul__(self,b):
        b=b if isinstance(b,Poly) else Poly(b)
        d={}
        for k,x in self.data.items():
            for j,y in b.data.items():
                h=tuple(a+b for a,b in zip(k,j))
                d[h]=d.get(h,0)+x*y
        return Poly({k:v for k,v in d.items() if v})
    __rmul__=__mul__
    def __pow__(self,n):
        assert n>=0
        out=Poly(1)
        for _ in range(n): out=out*self
        return out
    def __eq__(self,b):
        return self.data==(b.data if isinstance(b,Poly) else Poly(b).data)
    def coeff(self,i):
        return Poly({(0,)+k[1:]:v for k,v in self.data.items() if k[0]==i})

def var(i,n=1):
    return Poly({tuple(n if i==j else 0 for j in range(7)):1})

w=145136801226917022041956472894336429954
a0=11000*w*w+35600*w-15989
b0=40000*w*w-492800
c0=-640000
u=b0-F(a0*a0,3)
v=F(2*a0**3,27)-F(a0*b0,3)+c0
D=-27*v*F(11*(391600*w+782401),3)

def reduce(q,p):
    q=F(q)
    return q.numerator*pow(q.denominator,-1,p)%p
p=29
uu,vv=reduce(u,p),reduce(v,p*p)
assert (uu,vv,reduce(D,p*p))==(22,8*p,24*p)
assert all(reduce(x**3+u*x+v,19) for x in range(19))
sq={a*a%p for a in range(p)}
assert (-uu*pow(3,-1,p))%p not in sq and 32*uu%p not in sq and (-2)%p not in sq
assert all(reduce(3*x**4+6*u*x*x+12*v*x-u*u,p) for x in range(p))
assert 3%p!=0
print("literal 29-adic values",uu,vv,reduce(D,p*p),"projective quartic: no residue root")

parts=[(4,),(3,1),(2,2),(2,1,1),(1,1,1,1)]
even=[m for m in parts if all(d%2==0 for d in m)]
def cost(q): return sum(x-1 for x in q)
def proj(q,e): return sum(e-gcd(e,m) for m in q)
def admissible(es,pole,require=None):
    return [t for t in product(pole,*[parts]*(len(es)-1))
            if (require is None or require(t)) and sum(cost(q) for q in t)<=6
            and sum(proj(q,e) for q,e in zip(t,es))==4]
constant=admissible([3,2,2],even,lambda t:proj(t[1],2)==proj(t[2],2))
assert constant==[((2,2),(2,2),(2,2))]
finite=admissible([2,2,2,2],even)
square=Counter(tuple(sorted(q for q in row if cost(q))) for row in finite)
assert set(square)=={((2,2),(2,2),(2,2)),((2,1,1),(2,1,1),(2,2),(2,2))}
def z_poles(m,e):
    return sorted(r//gcd(r,e) for r in m for _ in range(gcd(r,e)))
linear=[m for m in even if all(x%2==0 for x in z_poles(m,2))]
assert linear==[(4,)] and z_poles((4,),2)==[2,2]
assert admissible([2,2,2,2],linear)==[]
assert admissible([2,3,2],linear)==[((4,),(3,1),(2,1,1))]
assert admissible([1,2,2,2,2],[(2,2)])==[]
assert admissible([1,3,2,2],[(2,2)])==[]
assert admissible([1,3,3],[(2,2)])==[((2,2),(3,1),(3,1))]
print("ramification profiles: square constant",constant,"square finite",sorted(square.items()))
print("nonsquare linear",admissible([2,3,2],linear),
      "nonsquare quadratic",admissible([1,3,3],[(2,2)]))

pairings=tuple(frozenset((frozenset((0,i)),frozenset(set(range(4))-{0,i}))) for i in (1,2,3))
for perm in permutations(range(4)):
    fixed=sum(j==i for i,j in enumerate(perm))
    image=tuple(pairings.index(frozenset(frozenset(perm[x] for x in pair)
                                       for pair in row)) for row in pairings)
    if fixed==2:
        assert sum(i==j for i,j in enumerate(image))==1
    if fixed==0 and all(perm[perm[i]]==i for i in range(4)):
        assert image==(0,1,2)

x,B,C,U,V,R,S=map(var,range(7))
f=x**3+U*x+V
df=3*x*x+U
h=x*x+B*x+C
curv=df*h-2*f*(2*x+B)
assert curv== -x**4+B*x**3+(3*C-3*U)*x*x+(-B*U-4*V)*x+U*C-2*B*V
assert (curv+(x*x+R*x+S)**2)==(B+2*R)*x**3+(3*C-3*U+R*R+2*S)*x*x+(-B*U-4*V+2*R*S)*x+U*C-2*B*V+S*S
sB=-U*B-4*V
eliminated=12*U*U*B*B-U*B**4-8*U*B*sB-24*V*B**3+12*sB*sB
assert eliminated==-U*B**4-24*V*B**3+32*U*U*B*B+128*U*V*B+192*V*V
pole=(x-B)*df-4*f
assert pole==-x**3-3*B*x*x-3*U*x-U*B-4*V
assert (-x**3-3*U*x-4*V)*(2*x)+(3*x*x+U)*(x*x+U)==(x*x-U)**2-8*V*x
cubic=(x-B)*df-2*f
assert cubic==x**3-3*B*x*x-U*x-B*U-2*V
assert 6*x*(x**3-U*x-2*V)-(3*x*x+U)*(3*x*x-U)==-(3*x**4+6*U*x*x+12*V*x-U*U)
roots=[y for y in range(p) if y*y%p==uu]
assert roots and all(reduce((F(y*y)-u)**2-8*v*y,p*p)!=0
                     for y in range(p*p) if y%p in roots)
assert all(((uu*b+16)**2+2*8**2)%p for b in range(p))
print("symbolic eliminations and both all-residue mod-29 obstructions matched")

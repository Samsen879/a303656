"""Exact H91 coefficients, branch incidence, and valuations independent of #2479."""
from fractions import Fraction as F
from itertools import product

w=145136801226917022041956472894336429954
a0=11000*w*w+35600*w-15989
b0=40000*w*w-492800
c0=-640000
u=b0-F(a0*a0,3)
v=F(2*a0**3,27)-F(a0*b0,3)+c0
J=-27*v
T=F(11*(391600*w+782401),3)
D=J*T
disc=-4*u**3-27*v*v

def mod(q,p):
    q=F(q)
    return q.numerator*pow(q.denominator,-1,p)%p

def f(x):
    return x**3+u*x+v

assert all(mod(f(x),19)!=0 for x in range(19))
assert mod(disc,7) not in {i*i%7 for i in range(7)}
assert (mod(u,29),mod(v,29),mod(D,29**2))==(22,0,24*29)
assert mod(-u/3,29) not in {i*i%29 for i in range(29)}
for p,expected in ((17,(-5,5)),(59,(4,-4))):
    assert mod(D*disc,p)
    traces=[p-sum(y*y%p==mod(s*f(x),p) for x,y in product(range(p),repeat=2))
            for s in (J,T)]
    assert tuple(traces)==expected
    print("literal twist traces",p,*traces)
assert {3*a+b for a,b in product((1,3),repeat=2)}=={4,6,10,12}
assert [(a,b) for a,b in product((0,2,4),repeat=2) if 3*a+b==10]==[(2,4)]
assert [(a,b) for a,b in product((0,2,4),repeat=2) if 3*a+b==12]==[(4,0)]
assert [(d,e) for d,e in product(range(4),repeat=2) if d+2*e==3]==[(1,1),(3,0)]
pairs=[(d,e) for d,e in product(range(3),repeat=2) if d+2*e==2]
assert pairs==[(0,1),(2,0)]
parity=[]
for d,e in pairs:
    finite=[(i,j,k) for i,j in product(range(3),repeat=2) for k in range(d if i==j else e)]
    extra=[(i,3,0) for i in range(3)]+[(3,3,0)]
    branch=finite+extra
    assert len(branch)==10
    checks=[sum(x in (i,3) and y in (j,3) for x,y,k in branch)%2
            for i,j in product(range(3),repeat=2)]
    if not any(checks): parity.append((d,e))
assert parity==[(2,0)]
print("genus-four (3,4) parity leaves diagonal counts",*parity)

# Integer sparse polynomial ring. t is the first index, with Laurent powers
# used for the independent triple/double calculation.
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

t,a,b,c,L,U,V=map(var,range(7))
q=a*t**2+b*t+c
def reduced(L,U,V):
    return (t*t+t+1)*q**3+L*t*t*q*q+(U*t-V*t**4)*q*(t-1)+(-c**3-a**3*t**6)*(t-1)**2
P=reduced(L,U,V)
assert P.coeff(1)==c*(3*c*(c+b)-U)
assert P.coeff(7)==a*(3*a*(a+b)-V)
assert reduced(L,3*c*(c+b),3*a*(a+b)).coeff(2)==c*c*(L+3*(a+b+c))
assert reduced(-3*(a+b+c),3*c*(c+b),3*a*(a+b))==b*(b*b-3*a*c)*t**3*(t-1)**2
bt,g,r,s,uu,vv=map(var,range(1,7))
ti=var(0,-1)
z=bt*t+g+r*ti+s*ti**2
R=t**6*(z**3+uu*z+vv)
assert R.coeff(8)==3*bt*bt*g
z0=bt*t+r*ti+s*ti**2
R0=t**6*(z0**3+uu*z0+vv)
assert R0.coeff(7)==bt*(3*bt*r+uu)
assert R0.coeff(4)==s*(6*bt*r+uu)
print("symbolic triple/double coefficients and double/double residual identity matched")

p=29
roots=[i for i in range(p) if mod(f(i),p)==0]
assert roots==[0,6,23]
assert all(mod(3*m*m+u,p) for m in roots)
cube={a**3%p:a for a in range(p)}
assert len(cube)==p
residues=0
for m in range(p):
    a=cube[mod(f(m),p)]
    assert mod(3*a*a-3*m*m-u,p)
    if a:
        b=mod((F(m*m)+u/3)/a-a,p)
        c=mod(F(b*b,3*a),p)
        l=m-a-b-c
        assert mod(c*(c+b)-l*l,p)
        residues+=1
assert residues==26

def valuation(a):
    a=F(a)
    assert a
    def iv(n):
        c=0
        while n%29==0: n//=29;c+=1
        return c
    return iv(a.numerator)-iv(a.denominator)

def lift(poly,deriv,r,N):
    assert mod(poly(r),p)==0 and mod(deriv(r),p)
    for j in range(1,N):
        pj=p**j
        r+=pj*(-mod(poly(r)/pj,p)*pow(mod(deriv(r),p),-1,p)%p)
        assert mod(poly(r),pj*p)==0
    return r

def right(m,a):
    b=(F(m*m)+u/3)/a-a
    c=b*b/(3*a)
    l=m-a-b-c
    return b,c,l,c*(c+b)-l*l
vals=[]
for s in range(1,4):
    a=p**s
    m=lift(lambda x:f(x)-a**3,lambda x:3*x*x+u,6,24)
    bb,cc,ll,diff=right(m,a)
    assert (valuation(bb),valuation(cc),valuation(diff))==(-s,-3*s,-4*s)
    vals.append(2*s)
    m=F(1,p**s)
    a=m*lift(lambda z:z**3-1-u/m**2-v/m**3,lambda z:3*z*z,1,24)
    bb,cc,ll,diff=right(m,a)
    assert (valuation(bb),valuation(cc),valuation(diff))==(s,3*s,4*s)
    assert not ll or valuation(ll)>=2*s+1
    vals.append(-2*s)
print("29-adic integral unit rows",residues,"separate finite lift k valuations",*vals)

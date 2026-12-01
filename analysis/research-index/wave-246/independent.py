from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
import os

# Invert the other divisor as a separate check against literal physical counts.
M=216*prod((7,19,31,11,71))
a=1339546211%M
q=43
X=10**12
Y=101*M
S=[3**c+5**8 for c in (10,12,16)]
n0=X+1+(a-X-1)%M
hits={}
mains={}
for u in range(44,87):
    if gcd(u,M*q)!=1:
        continue
    hits[u]=0
    for s in S:
        for t in S:
            if s==t:
                continue
            b=(t-n0)*pow(M,-1,q)%q
            j=((s-n0)*pow(M,-1,u)-b)*pow(q,-1,u)%u
            lo=n0+M*(b+q*j)
            period=M*q*u
            count=(X+Y-lo)//period-(X-lo)//period
            assert count==sum(n%u==s%u and n%q==t%q for n in range(n0,X+Y+1,M))
            hits[u]+=count
    mains[u]=F(606,q*u)
assert [u for u,v in hits.items() if v]==[47,67,85]
assert sum(hits.values())==3 and sum(bool(v) for v in hits.values())==3
support=sum(mains[u] for u,v in hits.items() if v)
assert support==F(7780434,11509595)
print("inverse CRT and physical adaptive mass",sorted(u for u,v in hits.items() if v),support)

# A separate degree-small norm determinant for the corrected resultant.
import sympy as sy
from sympy.polys.matrices import DomainMatrix
z=sy.Symbol("z")
domain=sy.QQ_I
def P(coeffs):
    return sy.Poly.from_list(list(reversed(coeffs)),z,domain=domain)
iu=sy.I
U=P([501228532251972,7584175557,22030,73357241204652567645542560])
V=P([1005558538971546,1956284379,2214,-258332181548692548])
W=P([6212112102,316809549,79153767])
Z=P([6849037377,354927825,161030268])
zz=P([0,1])
A,Abar=U+iu*V,U-iu*V
B,Bbar=W+iu*Z,W-iu*Z
J=A*Abar+zz*B*Bbar
g=(zz+5**10)**27-(zz+5**10)**20+3**540-3**113+7986363
s=P([68877+24750*iu,75002+33750*iu])
N=A+s*B
Db=zz*Bbar-s*Abar
assert Abar*N+B*Db==J
def quotient_norm(poly, axis):
    m=axis.degree()
    cols=[]
    for k in range(m):
        v=(poly*zz**k).rem(axis)
        cols.append([domain.convert(v.nth(i)) for i in range(m)])
    return DomainMatrix([list(row) for row in zip(*cols)],(m,m),domain).det()
def res_from_norm(a,b):
    return domain.convert(a.LC())**b.degree()*quotient_norm(b,a)
R=quotient_norm(zz*g,Db)*res_from_norm(J,B)/(quotient_norm(zz*g,N)*res_from_norm(J,Abar))
assert R!=0
norm=F(int(R.x.numerator),int(R.x.denominator))**2+F(int(R.y.numerator),int(R.y.denominator))**2
def vt(n,p):
    assert n
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k
e=vt(norm.numerator,2)-vt(norm.denominator,2)
unit=norm/F(2)**e
assert (e,unit.numerator*pow(unit.denominator,-1,8)%8)==(-116,5)
print("multiplication determinant dyadic norm",e,5)

# Digit search instead of derivative iteration.
def lift(fn,p,start,depth):
    a=start
    m=p
    while m<p**depth:
        a,= (a+k*m for k in range(p) if fn(a+k*m)%(m*p)==0)
        m*=p
    return a
p=17
depth=7
i=lift(lambda z:z*z+1,p,4,depth)
def val(poly,r):
    return int(poly.eval(r))
r=lift(lambda z:val(J,z),p,0,depth)
assert r%289==255
Ap,Ab=U+i*V,U-i*V
Bp,Bb=W+i*Z,W-i*Z
m=p**depth
c=(-val(Ap,r)*pow(val(Bp,r),-1,m)-9*r)%m
assert c%289==163 and vt(val(Ab,r),p)==1
for k in (1,2,3):
    sk=P([c+p**k,9])
    Nr=Ap+sk*Bp
    Dr=zz*Bb-sk*Ab
    a=lift(lambda z:val(Nr,z),p,0,depth)
    b=lift(lambda z:val(Dr,z),p,0,depth)
    assert vt(a-r,p)==k and vt(b-r,p)==k+1
    assert vt(val(-zz*g*J,b),p)==k+2
    if k>=2:
        assert vt(val(-zz*g*J,a),p)==k+1
print("literal branch perturbations at depths 1, 2, 3 verified")

# Rebuild the phase displacements by scanning the exact ratio inequalities.
here=Path.cwd()
os.chdir(here/"sources/2117")
raw=Path("wave242_opp.py").read_text()
ns={}
exec(raw.split("\ndef join(ps,ls):",1)[0],ns)
stock=[]
tested=(16417,40801,149873,205633,651169,1155169,1326817,2084833)
for value,power in ns["Q"]:
    divisor=next((p for p in tested if value%p==0),None)
    stock.extend([(divisor,1),(value//divisor,1)] if divisor else [(value,power)])
S0=ns["S"]
H=2*ns["V"]-ns["good"][43251087][1]
steps=[]
for value,power in stock:
    k=0
    while 3**(k+1)<=value:
        k+=1
    want=0 if value%8 in (1,7) else 1
    options=[]
    for j in range(max(0,k-3),k+4):
        if j%2==want:
            d=3**j
            if S0*(value**2+d**2)<=H*value*d:
                options.append(j)
    j,=options
    steps.append((power,j))
assert len(steps)==27
J0=ns["N"]+sum(e*j for e,j in steps)
assert J0==92376
assert {min(phi,J0-phi) for phi in range(46182,46195,2)}=={46182,46184,46186,46188}
assert min(46188,J0-46188)!=min(46186,J0-46186)
print("27 independent phase-step checks and four reciprocal classes",J0)

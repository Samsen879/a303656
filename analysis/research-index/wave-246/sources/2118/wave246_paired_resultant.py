from wave245_affine_plane import *
import sympy as sy

# The paired numerator is evaluated at the positive embedding, while the
# denominator is taken at the conjugate embedding.
a=sy.Poly(U.as_expr()+sy.I*V.as_expr(),x,domain=sy.QQ_I)
abar=sy.Poly(U.as_expr()-sy.I*V.as_expr(),x,domain=sy.QQ_I)
b=sy.Poly(W.as_expr()+sy.I*Z.as_expr(),x,domain=sy.QQ_I)
bbar=sy.Poly(W.as_expr()-sy.I*Z.as_expr(),x,domain=sy.QQ_I)
s=sy.Poly(68877+24750*sy.I+(75002+33750*sy.I)*x,x,domain=sy.QQ_I)
zz=sy.Poly(x,x,domain=sy.QQ_I)
n=a+s*b
db=zz*bbar-s*abar
j=J.set_domain(sy.QQ_I)
zg=zz*G.set_domain(sy.QQ_I)
assert abar*n+b*db==j
assert n.gcd(db).degree()==0
assert n.gcd(zg).degree()==db.gcd(zg).degree()==0
def res(f,g):
    return sy.QQ_I.convert(sy.resultant(f,g))
def rr(f,g):
    return res(f,g)/(f.rep.LC()**g.degree())
def norm(k):
    return F(int(k.x.numerator),int(k.x.denominator))**2+F(int(k.y.numerator),int(k.y.denominator))**2
from fractions import Fraction as F
scalar=rr(db,zg)*res(j,b)/(rr(n,zg)*res(j,abar))
det=norm(scalar)
def v2(j): return (j&-j).bit_length()-1
e=v2(det.numerator)-v2(det.denominator)
unit=det/F(2)**e
assert e==-116 and unit.numerator*pow(unit.denominator,-1,8)%8==5
for p,patterns in [(5,[1,5]),(11,[2,4])]:
    assert sorted(q.degree() for q,e in J.set_modulus(p).factor_list()[1] for _ in range(e))==patterns
lead=int(J.LC())
assert lead==73357241204652568100409148**2
r=hp(J,17,2,0)
assert r==255
assert (W+i17*Z).eval(r)%17==5
assert (U-i17*V).eval(r)%17==0 and (U-i17*V).eval(r)%289==255
assert J.diff().eval(r)%17==G.eval(r)%17==1
screen17=screen(17,4)
assert (0,1,0) not in screen17
assert sorted(a for l,a,b in screen17 if l==1 and b==9)==[4,10,11,12]
assert sorted(b for l,a,b in screen17 if l==1 and a==10)==[9,11,12]
assert (-int((U+4*V).nth(3))*pow(int((W+4*Z).nth(2)),-1,17))%17==9
for b in [9,11,12]:
    for f in pair(17,4,1,10,b):
        assert f.TC()==0 and f.nth(1)!=0
for a in [4,11,12]:
    u=pw(a,5-a,17)
    assert pow(-u*(2+u),8,17)==16
print("Corrected conjugate pairing, valuation gates and exact dyadic norm verified.")

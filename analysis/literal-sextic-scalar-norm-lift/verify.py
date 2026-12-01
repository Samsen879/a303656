import math
import sympy as q

x = q.Symbol("x")
J = q.Poly.from_list([
    1262378016842056331057095518900,
    11537212789122740103355209,96681450538372321944,
    73537484158587515568781932781316410294422,
    1112708390335816053880288912559075518,
    3232120046333129426631037033169,
    5381284837157576560703925766973939987866125002085904][::-1], x)
def pol(cs):
    return sum(c*x**i for i,c in enumerate(cs))
u=pol([501228532251972,7584175557,22030,73357241204652567645542560])
v=pol([1005558538971546,1956284379,2214,-258332181548692548])
w=pol([6212112102,316809549,79153767])
z=pol([6849037377,354927825,161030268])
a=q.Poly(u+q.I*v,x,extension=q.I)
b=q.Poly(w+q.I*z,x,extension=q.I)
assert q.expand(u*u+v*v+x*(w*w+z*z)) == J.as_expr()

def norm(r):
    return q.expand(r*q.conjugate(r))
nj=J.set_domain(q.QQ.algebraic_field(q.I))
na=q.resultant(nj,a)/J.LC()**3
nb=q.resultant(nj,b)/J.LC()**2
assert na and nb
assert q.simplify(norm(q.cancel(na/nb))-J.TC()/J.LC())==0
c0=21*(100+173*q.I)*(u.subs(x,0)+q.I*v.subs(x,0))
assert norm(c0)==441*39929*J.TC()
assert J.TC()//(13*17*39929) == math.isqrt(J.TC()//(13*17*39929))**2
assert J.TC() % (13*17*39929)==0

t=5**10
g=q.Poly((x+t)**27-(x+t)**20+3**540-3**113+7986363,x)
C,d=divmod(int(g.TC()),441*39929)
assert d==0 and C.bit_length()==832 and C%8==1
assert q.Poly(J,x,modulus=73).is_irreducible and (27**2+1)%73==0
assert J.count_roots(-q.oo,q.oo)==0
assert J.TC()%2==0 and J.nth(1)%2==1
assert math.gcd(C,int(J.discriminant()*J.LC()))==1
for p,degrees in [(11,[2,4]),(19,[2,4]),(43,[1,2,3])]:
    f=q.Poly(J,x,modulus=p)
    assert f.degree()==6 and f.gcd(f.diff()).degree()==0
    assert sorted(h.degree() for h,m in f.factor_list()[1] for _ in range(m))==degrees
assert 209%8==473%8==1

def check(base,arg,degree):
    assert base.degree()==degree and base.is_irreducible
    k=(37**degree-1)//2
    y=q.Poly(1,x,modulus=37)
    p=arg.rem(base)
    while k:
        if k%2:y=(y*p).rem(base)
        p=(p*p).rem(base)
        k//=2
    assert y==q.Poly(-1,x,modulus=37)

aa,ab,ba,bb=(q.Poly(f,x,modulus=37) for f in (u+6*v,u-6*v,w+6*z,w-6*z))
gp=g.set_modulus(37)
check(aa,-gp*ba*bb,3)
check(ba,-q.Poly(x,x,modulus=37)*gp*aa*ab,2)
print("Sextic norm ratio, scalar square class, factor degrees and ordinate vetoes verified.")

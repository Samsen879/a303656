from sympy import Poly, oo, symbols
from itertools import product
x=symbols("x")
def P(v):
    return Poly.from_list(v[::-1],x)
U=P([501228532251972,7584175557,22030,73357241204652567645542560])
V=P([1005558538971546,1956284379,2214,-258332181548692548])
W=P([6212112102,316809549,79153767])
Z=P([6849037377,354927825,161030268])
J=U*U+V*V+P([0,1])*(W*W+Z*Z)
t=5**10
G=Poly((x+t)**27-(x+t)**20+3**540-3**113+7986363,x)
H=-P([0,1])*G*J
assert J.count_roots(-oo,oo)==0 and Poly(J,x,modulus=73).is_irreducible
assert (27**2+1)%73==0
for a,b,d in [(U,V,3),(W,Z,2)]:
    f=Poly(a+6*b,x,modulus=37)
    assert f.degree()==d and f.is_irreducible

def powmod(f,e,q):
    out=Poly(1,x,modulus=q.get_modulus())
    f=f.rem(q)
    while e:
        if e&1:out=(out*f).rem(q)
        f=(f*f).rem(q)
        e//=2
    return out
def square_reads(f,h,p):
    if f.is_zero:return []
    return [(q,e,powmod(h,(p**q.degree()-1)//2,q))
            for q,e in f.factor_list()[1]]
def good(f,h,p):
    r=square_reads(f,h,p)
    return bool(r) and all(e==1 and c==1 for _,e,c in r)
def veto(f,h,p):
    return [q for q,e,c in square_reads(f,h,p) if e==1 and c==-1]
def pair(p,ii,l,a,b):
    num=l*(U+ii*V)+P([a,b])*(W+ii*Z)
    den=l*P([0,1])*(W-ii*Z)-P([a,b])*(U-ii*V)
    return num.set_modulus(p),den.set_modulus(p)
def fails(p,ii,l,a,b):
    n,d=pair(p,ii,l,a,b)
    return bool(veto(n,H.set_modulus(p),p) or veto(d,H.set_modulus(p),p))
for p,ii,affine in [(5,2,False),(17,4,True)]:
    pairs=[(1,k) for k in range(p)]+[(0,1)]
    assert all(fails(p,ii,l,k,k if affine else 0) for l,k in pairs)
for ii,result in [(2,[(1,1,1),(1,2,2),(1,3,3)]),
                  (-2,[(1,1,1),(1,2,2),(1,2,4),(1,4,4)])]:
    pts=[(1,a,b) for a,b in product(range(5),repeat=2)]+[(0,1,b) for b in range(5)]+[(0,0,1)]
    assert [z for z in pts if not fails(5,ii,*z)]==result

i=57
assert (i*i+1)%125==0 and i%5==2
n1,d2=U+i*V+P([2,2])*(W+i*Z),P([0,1])*(W-i*Z)-P([2,2])*(U-i*V)
n2,d1=U-i*V+P([2,2])*(W-i*Z),P([0,1])*(W+i*Z)-P([2,2])*(U+i*V)
h5=H.set_modulus(5)
assert n1.nth(3)%5==0 and n1.nth(3)%25!=0 and n1.nth(2)%5==2
assert good(n1.set_modulus(5),h5,5)
dr=Poly(d2.as_expr().subs(x,5*x)/25,x)
assert dr.set_modulus(5)==P([2,1,2]).set_modulus(5)
assert dr.set_modulus(5)==P([2,-4,2]).set_modulus(5)
assert dr.set_modulus(5).TC()%5
assert good(d2.set_modulus(5).exquo(P([0,0,1]).set_modulus(5)),h5,5)
assert n2.set_modulus(5).degree()==3 and good(n2.set_modulus(5),h5,5)
assert d1.set_modulus(5).degree()==4 and good(d1.set_modulus(5),h5,5)
assert G.TC()%5 and J.TC()%25==0 and J.TC()%125 and J.nth(1)%5
assert (-G.TC()*J.nth(1))%5==1 and H.LC()%5==1 and H.degree()%2==0
n,d=pair(17,4,1,2,2)
assert n.gcd(n.diff()).degree()==d.gcd(d.diff()).degree()==0
assert n.eval(-1)==0 and H.eval(-1)%17==7 and pow(7,8,17)==16
print("Projective residue covers, affine survivors, and split-5 finite controls passed.")

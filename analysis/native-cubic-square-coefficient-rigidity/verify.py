from fractions import Fraction as F
import sympy as s

x,y,u,v,z,w = s.symbols("x y u v z w", real=True)
H = x*x+y*y
h1,h2 = u*u+z*z,v*v+w*w
d1,d2 = H-h1,H-h2
G = x*v*y+x*x*v
f0 = G+s.I*(G+z*(h2-h1))
f1,f2 = f0+2*z*d1,f0+2*s.I*z*d2
R = s.expand(4*z*(G+z*d1))
N = lambda a: a*s.conjugate(a)
assert all(s.expand(N(f)-N(f0)-R*d)==0 for f,d in ((f1,d1),(f2,d2)))
assert R.subs(v,0)!=0 and R.coeff(y,2)==4*z*z
assert [s.Poly(R.coeff(y,k),x,u,v).total_degree() for k in (1,0)]==[2,3]

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
a,b,n,m = (E-K)//2,U//2,W//2,81004
assert 5**5>3**7 and 5**3<3**5
assert F(7*n,5)>2*a+4*b+m and F(5*n,3)<3*a-4*b-m
assert a>5*b and b>m and b%2==1
X,Yl,Yh,V,Z = F(4*E,5),F(9*E,8),F(7*E,6),F(3*K,4),F(7*(U+W),6)
assert min(Yl+V-2*X-2*Z,2*V-Yh-3*Z,Yl-X-3*Z,V-4*Z)>m
print("PASS")


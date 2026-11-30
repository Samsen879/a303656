from fractions import Fraction as F
import sympy as s

x,y,u,v,z,w = s.symbols("x y u v z w", real=True)
H = x*x+y*y
h1,h2 = u*u+z*z,v*v+w*w
J = s.I*x*v*y
f0 = z*(h2-h1)+J
f1,f2 = z*(4*H-3*h1-h2)+J,z*(4*H-h1-3*h2)+J
R = 8*z*z*(2*H-h1-h2)
N = lambda a: a*s.conjugate(a)
assert all(s.expand(N(f)-N(f0)-R*(H-h)) == 0
           for f,h in ((f1,h1),(f2,h2)))
assert s.expand(R.subs(v,0)) != 0
assert s.expand(R).coeff(y,2) == 16*z*z
assert s.Poly(R.subs(y,0),x,u,v).total_degree() == 2

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
assert 3**2>2**3 and 3**5<2**8 and 5**4>2**9 and 5**3<2**7
X,Yl,Yh,V,Z = F(4*E,5),F(9*E,8),F(7*E,6),F(3*K,4),F(7*(U+W),6)
assert min(Yl+V-2*X-2*Z, 2*V-Yh-3*Z, Yl-X-3*Z, V-4*Z) > 81004
assert 0<K<K+U<E and (E-U-W)//2>21132
print("PASS")


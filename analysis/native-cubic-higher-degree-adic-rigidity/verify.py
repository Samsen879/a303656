from fractions import Fraction as F
import sympy as s

x,y,u,v,z,w = s.symbols("x y u v z w", real=True)
H = x*x+y*y
h1,h2 = u*u+z*z,v*v+w*w
T = y+z
G = x*v*y+x*z*z+2*z*z*y+2*z**3
f0 = G+s.I*(G+z*(h2-h1))
f1,f2 = f0+2*z*(H-h1),f0+2*s.I*z*(H-h2)
R = s.expand(4*z*(G+z*(H-h1)))
N = lambda a: a*s.conjugate(a)

assert all(s.expand(N(f)-N(f0)-R*(H-h)) == 0
           for f,h in ((f1,h1),(f2,h2)))
assert s.expand(R-4*z*z*T*T-4*z*x*v*y
                -4*z*z*(x*x-u*u)-4*x*z**3) == 0

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
assert 3**2>2**3 and 3**5<2**8 and 5**4>2**9 and 5**3<2**7
X,Yl,Yh,V,Z = F(4*E,5),F(9*E,8),F(7*E,6),F(3*K,4),F(7*(U+W),6)
assert min(4*V-Yh-2*X-Z, Yl+2*V-3*X-Z, 3*V-Yh-X-2*Z,
           Yl+V-2*X-2*Z, 2*V-Yh-3*Z, Yl-X-3*Z, V-4*Z,
           V+Yl-2*X-Z, 2*V+2*Yl-4*X) > 250000
a,b,n = (E-K)//2,U//2,W//2
assert F(7*n,5)>2*a+4*b+81004 and F(5*n,3)<3*a-4*b-81004
assert a>5*b and b>81004 and (E-U-W)//2>21132
assert (pow(3,E,5**5)-pow(3,K+U,5**5))%5**5 == 5**4
assert (pow(5,E//2,3)+pow(5,U//2,3))%3 == 1
print("PASS")


from fractions import Fraction as Q
import sympy as s

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
X,Yl,Yh,V,Z = Q(4*E,5),Q(9*E,8),Q(7*E,6),Q(19*K,24),Q(7*(U+W),6)
assert 3**12>2**19 and 3**5<2**8 and 5**4>2**9 and 5**3<2**7
for k in range(5):
    assert min(k*V-(k+1)*X-5*Z+Yl,
               k*V-(k+2)*X-6*Z+2*Yl)>283004
for j in range(6):
    assert Yl+j*V-(j+1)*X-(5-j)*Z>145004
    if j<5:
        assert (j+2)*V-Yh-j*X-(5-j)*Z>145004
assert V-6*Z>145004 and V>61250+3*(E-K)+Q(7*(U+W),2)
a,b,n = (E-K)//2,U//2,W//2
assert 5**5>3**7 and 5**3<3**5
assert Q(7*n,5)>2*a+4*b+81004 and Q(5*n,3)<3*a-4*b-81004
assert a>5*b and b>81004 and (E-U-W)//2>21132
assert (pow(3,E,5**5)-pow(3,K+U,5**5))%5**5==5**4
assert (pow(3,E,5)-pow(3,K,5))%5==3

x,y,u,v,z,w = s.symbols("x y u v z w", real=True)
T = y+z
d1,d2 = x*x+y*y-u*u-z*z,x*x+y*y-v*v-w*w
f0 = z*(d1-T*T+s.I*(d2-T*T))
R = 4*z*z*T*T
N = lambda f: f*s.conjugate(f)
for l,d in ((2*z,d1),(2*s.I*z,d2)):
    assert s.expand(N(f0+T*T*l)-N(f0)-R*d)==0
assert s.Poly(N(f0.subs(y,-z)).expand(),x,u,v).total_degree()==4
print("PASS")


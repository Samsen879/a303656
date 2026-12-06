from fractions import Fraction as Q
import sympy as s

x,y,u,v,z,w,b,d = s.symbols("x y u v z w b d", real=True)
T = y+b*z+d*w
H = x*x+y*y
d1,d2 = H-u*u-z*z,H-v*v-w*w
f0 = z*(T*T-d1+s.I*(T*T-d2))
f1,f2 = f0+2*z*d1,f0+2*s.I*z*d2
R = 4*z*z*T*T
N = lambda f: f*s.conjugate(f)
assert all(s.expand(N(f)-N(f0)-R*g)==0
           for f,g in ((f1,d1),(f2,d2)))

B0 = b*z+d*w
for f,(a,c) in ((f0,(1,1)),(f1,(-1,1)),(f2,(1,-1))):
    rem = f.subs({x:0,u:0,v:0,y:-B0})
    assert s.expand(rem-z*(a*(z*z-B0*B0)+s.I*c*(w*w-B0*B0)))==0

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
X,Yl,Yh,V,Z = Q(4*E,5),Q(9*E,8),Q(7*E,6),Q(3*K,4),Q(7*(U+W),6)
assert 3**2>2**3 and 3**5<2**8 and 5**4>2**9 and 5**3<2**7
assert min(Yl+V-2*X-4*Z, 2*V-Yh-5*Z,
           Yl-X-5*Z, V-6*Z)>145004
assert (E-U-W)//2>21132 and 0<K<K+U<E
assert tuple(pow(3,e,5) for e in (E//2,(K+U)//2,K//2))==(3,2,1)
a,b,n = (E-K)//2,U//2,W//2
assert 5**5>3**7 and Q(7*n,5)>a+81004
assert a-b>81004 and b>81004
print("PASS")


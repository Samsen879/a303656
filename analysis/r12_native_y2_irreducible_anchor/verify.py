import sympy as s

x,y,u,v,z,w = s.symbols("x y u v z w", real=True)
i = s.I
d1,d2 = x*x+y*y-u*u-z*z, x*x+y*y-v*v-w*w
f0 = w*d1+i*z*d2-v*v*(z+i*w)
R = 4*v*v*z*w
N = lambda f: f*s.conjugate(f)
for f,d in ((f0+2*v*v*z,d1),(f0+2*i*v*v*w,d2)):
    assert s.expand(N(f)-N(f0)-R*d)==0
assert s.expand(f0.subs({v:0,w:-i*z})-i*z*(u*u+2*z*z))==0

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
assert K>12 and (U+W//2)%2==0
m = 3**6
y,z,w = [pow(5,e,m) for e in (E//2,U//2,(U+W)//2)]
assert (w*(y*y-z*z)%m, z*(y*y-w*w)%m)==(486,324)
print("PASS")

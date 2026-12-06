import sympy as s
x,y,u,v,z,w = s.symbols("x y u v z w", real=True)
i = s.I
d1,d2 = x*x+y*y-u*u-z*z, x*x+y*y-v*v-w*w
A,B = z+i*w, d1+i*d2-v*v*(1+i)
F0,F1,F2 = A*B, s.conjugate(A)*(B+2*v*v), A*(B+2*i*v*v)
R = 4*v*v*(z*z+w*w)
N = lambda f: f*s.conjugate(f)
for f,d in ((F1,d1),(F2,d2)):
    assert s.expand(N(f)-N(F0)-R*d)==0
assert s.hessian(B.subs(v,0),(x,y,u,z,w)).det()!=0

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
m = 3**6
Y,Z,V = [pow(5,e,m) for e in (E//2,U//2,(U+W)//2)]
def v3(n):
    assert n
    t = 0
    while n%3==0:
        n //= 3
        t += 1
    return t
assert [v3((Y*Y-t*t)%m) for t in (Z,V)]==[5,4]
assert W%2==0 and K>12
print("PASS")

import sympy as s

x,y,u,v,z,w = s.symbols("x y u v z w", real=True)
i = s.I
H = x*x+y*y
h1,h2 = u*u+z*z,v*v+w*w
r = h2-h1
P = 4*w*H-2*w*(h1+h2)-z*w*w-4*v*v*z
F = P+4*i*v*r
R = 64*v*v*z*w
N = lambda f: f*s.conjugate(f)

for sign,h in ((1,h1),(-1,h2)):
    G = F+8*v*v*z+sign*4*i*v*z*w
    assert s.expand(N(G)-N(F)-R*(H-h)) == 0
    assert s.expand((G-F)/v).subs(v,0) == sign*4*i*z*w
Q = s.cancel(F.subs(v,0)/w)
assert Q == s.conjugate(Q)
assert s.hessian(Q,(x,y,u,z,w)).det() == -3840

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
assert K > 0 and (U+W//2)%2 == 0
Z,V = pow(5,U//2,3),pow(5,(U+W)//2,3)
assert Z*Z%3 == V*V%3 == pow(5,E,3) == 1
assert (4*V-2*V*(Z*Z+V*V)-Z*V*V)%3 == (-Z)%3 != 0
print("PASS")

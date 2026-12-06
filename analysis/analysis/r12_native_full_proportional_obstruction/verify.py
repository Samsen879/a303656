import sympy as s

x,u,v,y,z,w = s.symbols("x u v y z w", real=True)
i = s.I
r = v*v+w*w-u*u-z*z
P = x*x+8*v*v-u*u
B,C = 6*(x+3*i*v), 6*(u+i*v)
A1,A2 = -v*r+i*B*P/2, -v*r-i*B*P/2
A0,R = -i*x*r, 36*v*v*P
N = lambda f: f*s.conjugate(f)
eq = lambda a,b: s.expand(a-b) == 0

assert s.hessian(P,(x,u,v)).det() == -64
assert eq(v*v*(N(B)-N(C)), R)
assert eq(N(y*v*B+A1)-N(y*v*B+A2), R*r)
assert all(eq(s.re(s.conjugate(B)*A), s.re(s.conjugate(C)*A0))
           for A in (A1,A2))
print("PASS")

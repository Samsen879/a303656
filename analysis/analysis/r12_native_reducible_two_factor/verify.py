import sympy as s

x,u,v,y,z,w = s.symbols("x u v y z w", real=True)
r = v*v+w*w-u*u-z*z
D0 = x*x-16*v*v
B,C = 60*(x+3*s.I*v),300*v
A1,A2 = -5*v*r+s.I*B*D0, -5*v*r-s.I*B*D0
A0 = -x*r
R = 3600*v*v*D0
N = lambda a: a*s.conjugate(a)

assert s.expand(v*v*(N(B)-N(C))-R) == 0
assert s.expand(N(y*v*B+A1)-N(y*v*B+A2)-R*r) == 0
assert all(s.expand(s.re(s.conjugate(B)*A)-C*A0) == 0
           for A in (A1,A2))
print("PASS")

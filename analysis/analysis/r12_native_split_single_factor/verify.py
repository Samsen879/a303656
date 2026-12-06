import sympy as s
x,u,v,y,z,w = s.symbols("x u v y z w", real=True)
i = s.I
r, L = v*v+w*w-u*u-z*z, x-u
B, C = 2*(u+2*i*x), 2*(u+x+i*x)
a1, a2 = -r+i*B*L/2, -r-i*B*L/2
a0, D = (-1+i)*r, 8*x*L
N = lambda f: f*s.conjugate(f)
eq = lambda f,g: s.expand(f-g) == 0
assert eq(N(B)-N(C), D)
assert eq(a1-a2, i*B*L)
assert eq(N(v*(y*B+a1))-N(v*(y*B+a2)), v*v*D*r)
assert all(eq(s.re(s.conjugate(B)*a), s.re(s.conjugate(C)*a0))
           for a in (a1,a2))
assert (s.re(B)**2-N(C)).subs({x:1,u:-2}).expand() == 8
print("PASS")

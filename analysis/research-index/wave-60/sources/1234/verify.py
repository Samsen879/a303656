import sympy as s
x,u,v,z,w = s.symbols("x u v z w", real=True)
i,Z = s.I,z+w
Q = (u+i*v)*(Z+i*v)+2*i*v*x
P = (u+i*v)*(Z-i*v)+i*v*x
eq = lambda a,b: s.expand(a-b) == 0
assert eq(Q*s.conjugate(Q)-P*s.conjugate(P),v*v*x*(3*x+6*u+2*Z))
b = -2*u-2*Z/3
assert eq(Q.subs(x,b),(u-i*v/3)*(Z-3*i*v))
assert eq(P.subs(x,b),(u+i*v/3)*(Z-3*i*v))

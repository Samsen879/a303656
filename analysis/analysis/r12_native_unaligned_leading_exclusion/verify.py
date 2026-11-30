import sympy as s

x,u,v,z,w,C,I,J = s.symbols("x u v z w C I J", real=True)
Z = z+w
a,b = u+s.I*v, Z+s.I*v
Q1,Q2 = a*b, a*s.conjugate(b)
N = lambda q: q*s.conjugate(q)
eq = lambda a,b: s.expand(a-b) == 0

assert eq(N(Q1), N(Q2))
assert eq(N(Q1)-N(Q1+s.I*v*x), -v**2*x*(x+2*(u+Z)))
assert eq(N(Q1)-N(Q1-s.I*v**2), v**3*(2*(u+Z)-v))
G1,G2 = C+s.I*I, C+s.I*J
assert eq((G1-G2)*(s.conjugate(G1)-G2), N(G1)-N(G2))

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
gap = (E-K)//2-U
assert not any(t%2 for t in (E,K,U,W))
assert 0 < K < K+U < E and K//2 > U+W
assert gap > 19000 and 3**19000 > 40*2**18981
print("PASS", gap)

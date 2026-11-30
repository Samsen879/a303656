import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
A = z + S.I*w
F = [A*(z*z-2*y*y+2*S.I*y*x),
     A*(z*z+2*S.I*y*u),
     A*(z*z+2*S.I*y*v)]
h = [x*x+y*y, u*u+z*z, v*v+z*z]
D = -4*(z*z+w*w)
N = lambda f: S.expand(f*S.conjugate(f))

assert all(S.expand(N(F[j])-N(F[0])-y*y*D*(h[0]-h[j])) == 0
           for j in (1,2))
f0 = F[0].subs(y,0)
assert S.gcd(S.re(f0),S.im(f0)) == z*z
assert all(S.cancel((F[j]-F[i])/y).subs(y,0).expand() != 0
           for i,j in ((0,1),(0,2),(1,2)))
assert all(S.Poly(f,y).degree() <= 2 and
           S.Poly(f,y).coeff_monomial(y*y).free_symbols <= {z,w}
           for f in F)
pt = dict(zip((x,u,v,y,z,w),(9,1,3,5,1,5)))
print([p.subs(pt) for p in h], (h[0]+N(F[0])/(y*y*D)).subs(pt))
# [106, 2, 10] 99/100


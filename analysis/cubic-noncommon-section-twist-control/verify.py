import sympy as S

x,u,v,y,z,w,s = S.symbols("x u v y z w s", real=True)
i = S.I
T,K = y-13*z, 3*z+i*(w-z)
h = [x*x+y*y, u*u+z*z, v*v+w*w]
G = (h[0]-h[1]-T*T)+i*(h[0]-h[2]-T*T)
F = [K*G, S.conjugate(K)*(G+2*T*T),
     K*S.conjugate(G+2*i*T*T)]
N = lambda f: S.expand(f*S.conjugate(f))
R = 4*N(K)*T*T

assert all(S.expand(N(F[j])-N(F[0])-R*(h[0]-h[j])) == 0
           for j in (1,2))
assert all(S.expand((F[j]-F[k]).subs(y,13*z)) != 0
           for j,k in ((1,0),(2,0),(2,1)))
assert all(S.Poly(f,y).degree() <= 2 and
           S.Poly(f,y).coeff_monomial(y*y).free_symbols <= {z,w}
           for f in F)
assert all(S.Poly(f,y).coeff_monomial(y).as_poly(x,u,v).total_degree() <= 1
           for f in F)
A = G.subs(y,13*z).expand()
assert S.hessian(A,(x,u,v)).rank() == 3
assert S.expand(S.Poly(F[2].subs(y,s+13*z),s).coeff_monomial(s*s)+2*i*K) == 0

pt = dict(zip((x,u,v,y,z,w),(81,81,81,125,5,25)))
den = S.sqrt(R.subs(pt))
xy = [(f.subs(pt)/den).expand().as_real_imag() for f in F]
assert den == 3000 and xy == [(-16,137),(172,-71),(184,-13)]
assert [a.subs(pt)+b*b+c*c for a,(b,c) in zip(h,xy)] == [41211]*3
assert 22186 < 41211 <= 44372
print('41211; both full norm identities; 3 distinct residue sections')

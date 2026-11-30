import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
i = S.I
Q = -u*u-v*v-w*w-2*z*z+2*z*x
g = -z*(u*u+z*z)-x*Q
F = [g+i*y*Q,
     g+i*y*(Q+2*z*x)+2*z*y*y,
     g+i*y*(Q-2*z*x+2*z*z)-2*z*y*y]
h = [x*x+y*y, u*u+z*z, v*v+w*w]
N = lambda a: S.expand(a*S.conjugate(a))

assert all(S.expand(N(F[j])-N(F[0])-(2*z*y)**2*(h[0]-h[j])) == 0
           for j in (1,2))
assert all(S.Poly(f,y).degree() <= 2 and
           S.Poly(f,y).coeff_monomial(y*y).free_symbols <= {z,w}
           for f in F)
assert all(S.cancel((F[j]-F[k])/y).subs(y,0).expand() != 0
           for j,k in ((1,0),(2,0),(2,1)))
pt = dict(zip((x,u,v,y,z,w),(1,1,3,25,1,5)))
n = (h[0]+N(F[0])/(2*z*y)**2).subs(pt)
assert 626 < n <= 1252 and n == S.Rational(1165857,1250)
print([a.subs(pt) for a in h], n)
# [626, 2, 34] 1165857/1250

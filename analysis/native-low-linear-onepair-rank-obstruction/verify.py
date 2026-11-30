import sympy as S

x, u, y, z = S.symbols("x u y z", real=True)
s = y - 7*z
i = S.I
A = x*x - u*u + 48*z*z + 22*z*s + i*(8*z*z - 2*z*s)
F = ((z+i*s)*A - 2*z*s*s, (z+i*s)*A, (z-i*s)*A)
D = 4*z*z
delta = x*x + y*y - u*u - z*z
norm = lambda f: S.expand(f*S.conjugate(f))

assert all(S.expand(norm(f)-norm(F[0])-s*s*D*delta) == 0 for f in F[1:])
assert all(S.Poly(f,y).degree() <= 2 for f in F)
assert all(S.Poly(f,y).coeff_monomial(y*y).free_symbols <= {z} for f in F)
f0 = F[0].subs(y,7*z)
assert S.gcd(S.re(f0),S.im(f0)) == z
assert S.expand(F[1]-F[0]-2*z*s*s) == 0
for a in F[:2]:
    assert S.cancel((F[2]-a)/s).subs(y,7*z).expand() != 0

point = {x:1,u:1,y:5,z:1}
coords = [(f/(2*z*s)).subs(point).expand().as_real_imag() for f in F]
assert coords == [(-5,-1),(-7,-1),(5,-5)]
assert [h+a*a+b*b for h,(a,b) in zip((26,2,2),coords)] == [52]*3
print(coords, 52)


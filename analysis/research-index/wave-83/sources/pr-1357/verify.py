import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
i = S.I
g, s, b = u*u-v*v+z*z-w*w, y+z, 2*z+w
A, B = z+i*b, 2*(u*u-x*x-z*z-b*b)-g
F = [g*A+i*s*B+4*i*z*s*A+4*i*z*s*s,
     g*A+i*s*B+(-4+4*i)*z*s*s,
     g*A+i*s*B+(4+4*i)*z*s*s]
h = [x*x+y*y, u*u+z*z, v*v+w*w]
R = (4*z*s)**2
N = lambda f: S.expand(f*S.conjugate(f))

assert all(S.expand(N(F[j])-N(F[0])-R*(h[0]-h[j])) == 0
           for j in (1,2))
assert all(S.Poly(f,y).degree() <= 2 and
           S.Poly(f,y).coeff_monomial(y*y).free_symbols <= {z,w} for f in F)
f0 = F[0].subs(y,-z)
assert S.expand(S.gcd(S.re(f0),S.im(f0))-g) == 0
assert S.expand(F[2]-F[1]-8*z*s*s) == 0
assert all(S.cancel((F[j]-F[0])/s).subs(y,-z).expand() != 0 for j in (1,2))

pt = dict(zip((x,u,v,y,z,w),(1,1,9,25,1,5)))
coords = [(f/(4*z*s)).subs(pt).expand().as_real_imag() for f in F]
labels = [q.subs(pt) for q in h]
assert [d+a*a+b*b for d,(a,b) in zip(labels,coords)] == [1131]*3
assert labels[0] < 1131 <= 2*labels[0]

E, U = 20186395111860173428050, 696150
K = E-U*(127*103*131*151+1)//2
xx, uu, vv = [pow(3, e//2, 5) for e in (E,K+U,K)]
gg = (uu*uu-vv*vv)%5
bb = (2*(uu*uu-xx*xx)-gg)%5
assert (gg,bb,(gg*gg+(2*gg+bb)**2)%5) == (3,2,3)
print(labels, coords, 1131, -U)
# [626, 2, 106] [(-8, 21), (-27, 20), (25, 20)] 1131 -696150


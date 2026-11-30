import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
i = S.I
s,g,A = y+5*z, x*x-u*u+24*z*z, z+i*w
P = -10*z*z+i*(u*u-v*v-2*w*w-10*z*w)
F0 = g*A+s*P+2*i*w*s*s
F1 = F0+2*z*s*s
F2 = F1+2*i*z*s*A
F = (F0,F1,F2)
h = (x*x+y*y, u*u+z*z, v*v+w*w)
R = (2*z*s)**2
N = lambda f: S.expand(f*S.conjugate(f))

assert all(S.expand(N(F[j])-N(F0)-R*(h[0]-h[j])) == 0
           for j in (1,2))
a = F0.subs(y,-5*z).expand()
assert S.expand(S.gcd(S.re(a),S.im(a))-g) == 0
assert all(S.Poly(f,y).degree() <= 2 and
           S.Poly(f,y).coeff_monomial(y*y).free_symbols <= {z,w}
           for f in F)
pt = dict(zip((x,u,v,y,z,w),(1,1,1,25,5,1)))
coords = [(f/(2*z*s)).subs(pt).expand().as_real_imag() for f in F]
labels = [f.subs(pt) for f in h]
assert [q+a*a+b*b for q,(a,b) in zip(labels,coords)] == [1023]*3
assert labels[0] < 1023 <= 2*labels[0]

E,U = 20186395111860173428050,696150
K = E-U*(127*103*131*151+1)//2
assert (pow(3,E,3125)-pow(3,K+U,3125))%3125 == 625
assert (pow(3,K+U,5)-pow(3,K,5))%5 == 3
assert K-3*(E+U)//4 > 100000
print(labels, coords, 1023, -U)
# [626, 26, 2] [(-19, 6), (31, 6), (30, 11)] 1023 -696150

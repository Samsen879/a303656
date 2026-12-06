import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
i = S.I
g,T = 2*x-u-v, 2*y-z-w
M,A,P = z+i*w, u-v+i*(z-w), -z-w+i*(u+v)
F = [M*(g*A+T*Q) for Q in (P-T,P+i*A,P-i*A)]
h = [x*x+y*y,u*u+z*z,v*v+w*w]
N = lambda f: S.expand(f*S.conjugate(f))
D = -4*N(M)
err = [S.expand(N(F[j])-N(F[0])-T*T*D*(h[0]-h[j]))
       for j in (1,2)]
assert all(S.expand(e-g*T*T*N(M)*(2*(u-v)+2*x+u+v)) == 0
           for e in err)
f0 = F[0].subs(y,(z+w)/2).expand()
assert S.expand(S.gcd(S.re(f0),S.im(f0))-g) == 0

for X in (3,9):
    p = dict(zip((x,u,v,y,z,w),(X,3,3,125,5,25)))
    print([f.subs(p) for f in h], [e.subs(p) for e in err])
# [15634, 34, 634] [0, 0]
# [15706, 34, 634] [9060480000, 9060480000]


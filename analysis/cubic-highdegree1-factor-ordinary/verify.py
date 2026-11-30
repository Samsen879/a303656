import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
i = S.I
N = lambda f: S.expand(f*S.conjugate(f))
h = [x*x+y*y, u*u+z*z, v*v+z*z]

A,g = z+i*w, -2*w*x-w*w-z*z
F = [A*(g+2*i*y*(x+w)+2*y*y), A*(g+2*i*y*u), A*(g+2*i*y*v)]
assert S.hessian(g,(x,w,z)).rank() == 3
f0 = F[0].subs(y,0).expand()
assert S.expand(S.gcd(S.re(f0),S.im(f0))**2-g**2) == 0
assert all(S.expand(N(F[j])-N(F[0])+4*y*y*N(A)*(h[0]-h[j])) == 0
           for j in (1,2))
assert all(S.cancel((F[j]-F[k])/y).subs(y,0).expand() != 0
           for j,k in ((1,0),(2,0),(2,1)))

G = [z*(u+i*v), z*(y+i*v), z*(y+i*u)]
assert all(S.expand((N(G[j])-N(G[0])-z*z*(h[0]-h[j])).subs(x,z)) == 0
           for j in (1,2))
assert [a+b*b+c*c for a,(b,c) in
        zip((26,2,10),((1,3),(5,3),(5,1)))] == [36]*3
print("PASS")

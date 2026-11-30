import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
i = S.I
h = [x*x+y*y, u*u+z*z, v*v+w*w]
N = lambda f: S.expand(f*S.conjugate(f))

def check(F,R,h):
    assert all(S.expand(N(F[j])-N(F[0])-R*(h[0]-h[j])) == 0
               for j in (1,2))

# 原标签，只有两早行二次对齐，正平方。
g,s,b = u*u-v*v+z*z-w*w, y+z, 2*z+w
A,Q = z+i*b, 2*(u*u-x*x-z*z-b*b)-g
F = [g*A+i*s*Q+4*i*z*s*A+4*i*z*s*s,
     g*A+i*s*Q+(-4+4*i)*z*s*s,
     g*A+i*s*Q+(4+4*i)*z*s*s]
check(F,(4*z*s)**2,h)
assert S.expand(F[2]-F[1]-8*z*s*s) == 0
assert all(S.cancel((F[j]-F[0])/s).subs(y,-z).expand() != 0
           for j in (1,2))
pt = dict(zip((x,u,v,y,z,w),(1,1,9,25,1,5)))
xy = [(f/(4*z*s)).subs(pt).expand().as_real_imag() for f in F]
assert [h0.subs(pt)+a*a+b*b for h0,(a,b) in zip(h,xy)] == [1131]*3
assert xy == [(-8,21),(-27,20),(25,20)]

# 第三标签改用 z²，三对均恰含一次 T=y，D<0。
A,g = z+i*w,x*x-z*z
F = [A*(g+2*y*y), A*(g+2*i*y*u), A*(g+2*i*y*v)]
check(F,-4*y*y*N(A),[h[0],h[1],v*v+z*z])
assert all(S.cancel((F[j]-F[k])/y).subs(y,0).expand() != 0
           for j,k in ((1,0),(2,0),(2,1)))

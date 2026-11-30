import sympy as S

x,u,v,y,z,w = S.symbols("x u v y z w", real=True)
T = 5*y-21*z
h = [x*x+y*y, u*u+z*z, v*v+w*w]
F0 = z*((h[0]-h[1]-T*T)+S.I*(h[0]-h[2]-T*T))
F = [F0, F0+2*z*T*T, F0+2*S.I*z*T*T]
N = lambda a: S.expand(a*S.conjugate(a))
assert all(S.expand(N(F[j])-N(F0)-(2*z*T)**2*(h[0]-h[j])) == 0
           for j in (1,2))
f0 = F0.subs(y,21*z/5).expand()
assert S.gcd(S.re(f0),S.im(f0)) == z

pt = dict(zip((x,u,v,y,z,w),(9,1,1,25,5,25)))
xy = [(a/(2*z*T)).subs(pt).expand().as_real_imag() for a in F]
assert xy == [(7,-8),(27,-8),(7,12)]
assert [a.subs(pt)+b*b+c*c for a,(b,c) in zip(h,xy)] == [819]*3
assert 706 < 819 <= 1412
assert 5**10000 > 2**21130 and 5**20000 > 8*2**(2*18981)
print('exact nonunit control n=819')

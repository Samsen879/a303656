import sympy as s

x,u,v,y,z,w = s.symbols("x u v y z w", real=True)
i, H = s.I, u+s.I*z
N = lambda f: s.expand(f*s.conjugate(f))

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
checks = ((13,8),(7,3),(5,2),(13,11),(7,3),(17,6),(5,2),(11,7))
assert (E-K-U)//2 > 1 and K//2 > U+W

for n,(p,d) in enumerate(checks):
    G = i**(n%4)*(v+i*(1 if n<4 else -1)*w)
    D = 4*x*x-N(G-H)
    F0 = v*(x*(G+H)-i*y*(G-H))
    for h in (u*u+z*z, v*v+w*w):
        F = v*(2*x*y+i*(2*x*x-h+s.conjugate(G)*H))
        assert s.expand(N(F)-N(F0)-v*v*D*(x*x+y*y-h)) == 0

    exponents = (E//2,(K+U)//2,K//2,U//2,(U+W)//2)
    row = [pow(b,e,p) for b,e in zip((3,3,3,5,5),exponents)]
    assert D.subs(dict(zip((x,u,v,z,w),row)))%p == d
    assert row[2]%p and d not in {a*a%p for a in range(p)}
print("PASS")

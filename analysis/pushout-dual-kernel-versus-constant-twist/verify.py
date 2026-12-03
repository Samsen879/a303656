from sympy import symbols, prod, cancel, Poly
x,u=symbols('x u')
R=(0,1,-8)
F=prod(x-r for r in R)
def B(e):return prod(e-r for r in R if r!=e)
def g(e):return e+B(e)/(x-e)
def c(e):return B(e)/(x-e)**2
for e in R:
    gx=g(e)
    assert cancel(F.subs(x,gx)-c(e)**2*F)==0
    assert cancel(c(e)*(x-e)-(gx-e))==0
    for f in R:
        fx=cancel(g(e).subs(x,g(f)))
        scale=cancel(c(e).subs(x,g(f))*c(f))
        if e==f:
            assert cancel(fx-x)==0 and scale==1
        else:
            t=next(k for k in R if k not in (e,f))
            assert cancel(fx-g(t))==0 and cancel(scale+c(t))==0
    rad=prod(u*u+e-r for r in R if r!=e)
    assert cancel(F.subs(x,e+u*u)-u*u*rad)==0
a=Poly(u*u-1,u); b=Poly(u*u+8,u)
assert a.gcd(a.diff()).degree()==b.gcd(b.diff()).degree()==a.gcd(b).degree()==0
assert F.subs(x,4)==12**2
q={v*v%23 for v in range(1,23)}
assert {-11%23,4,3,12}<=q
print("PASS: exact two-torsion involutions, three coverings, both local square reads, geometric nonsquare.")

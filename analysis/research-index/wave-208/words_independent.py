"""Cross-check the literal local word controls using finite-field resultants."""
from math import prod
from pathlib import Path
from sympy import Poly,Symbol
from sympy.utilities.exceptions import SymPyDeprecationWarning
import warnings

warnings.filterwarnings("ignore",category=SymPyDeprecationWarning)
native={}
source=Path("sources/1997/rank7_theta_trace_corestriction.py").read_text()
exec(source.split("assert sha256(','.join")[0],native)
G,J,t=(native[k] for k in ("G","J","t"))
x=Symbol("x")
Gi=Poly.from_list(G[::-1],x)
Ji=Poly.from_list(J[::-1],x).shift(-t)
Hi=Poly(t-x,x)*Gi*Ji
gx,jx,h=(f.set_modulus(7) for f in (Gi,Ji,Hi))
q=Poly(x*x+2*x+2,x,modulus=7)
gf=gx.factor_list()[1]
g2,g20=[next(f for f,e in gf if f.degree()==d and e==1) for d in (2,20)]
assert gx.gcd(jx).monic()==Poly(x-2,x,modulus=7)
assert jx==4*Poly(x-2,x,modulus=7)**4*q

def character(n):
    return {0:0,1:1,6:-1}[pow(int(n)%7,3,7)]

def unit(n):
    n=int(n)
    v=0
    assert n
    while not n%7:
        n//=7
        v+=1
    return v,n%7

def normchar(f,g):
    return character(g.resultant(f.rem(g)))

assert unit(Gi.eval(t))==(2,2) and unit(J[1])==(8,2)
for n in range(1,13):
    for d0 in range(1,7):
        y=d0*7**n
        vh,uh=unit(Hi.eval(t+y))
        if n==1 or 3<=n<=7:
            assert character(uh)==-1
        if n>=9:
            assert vh==n+18

control=(
    ((2,0,0),t+6*7**8,-1,8,None),
    ((3,0,1),t+3*7**2,1,2,None),
    ((2,2,3),t+3*7**2,1,2,(1,1)),
    ((1,3,4),t+3*7**2,1,2,(-1,1)),
    ((6,3,6),t+3*7**2,1,2,(1,-1)),
    ((2,4,5),t+3*7**2,1,2,(-1,-1)))
for (a,b,c),z,sign,depth,want in control:
    cubic=Poly(x**3+c*x*x+b*x+a,x)
    f=cubic.set_modulus(7)
    assert f.is_irreducible and normchar(h,f)==1 and normchar(jx,f)==sign
    roots=(1,10,4,z)
    product=cubic
    jnorm=sign
    for r in roots:
        val,lead=unit(Hi.eval(r))
        jval,jlead=unit(Ji.eval(r))
        assert max(val,jval)<27 and val%2==jval%2==0 and character(lead)==1
        jnorm*=character(jlead)
        product*=Poly(x-r,x)
    assert jnorm==1
    m=7**27
    # Build the Eisenstein lift by direct CRT from ascending coefficients.
    coeff=[int(c) for c in product.all_coeffs()[::-1]]
    cnew=[(m*((2 if i==0 else 0)*pow(m,-1,4))+4*b*pow(4,-1,m))%(4*m)
          for i,b in enumerate(coeff[:7])]+[1]
    S=Poly.from_list(cnew[::-1],x)
    assert cnew[0]%4==2 and all(c%2==0 for c in cnew[1:-1])
    assert all((a-b)%m==0 for a,b in zip(coeff,cnew))
    sp=S.set_modulus(7)
    assert sp.gcd(sp.diff()).degree()==0 and unit(S.eval(t))[0]==depth
    assert normchar(sp,q)==sign
    if want:
        assert (normchar(sp,g2),normchar(sp,g20))==want
    print("mixed signs",(a,b,c),sign,want)

"""Independent valuations and resultant checks for the denominator theorem."""
from math import prod
from pathlib import Path
from sympy import Poly,Symbol,isprime
from sympy.utilities.exceptions import SymPyDeprecationWarning
import warnings
warnings.filterwarnings("ignore",category=SymPyDeprecationWarning)

d={}
exec(Path("sources/2024/rank7_theta_trace_corestriction.py").read_text().split("assert sha256(','.join")[0],d)
G,J,t=(d[k] for k in ("G","J","t"))
x=Symbol("x")
Gi=Poly.from_list(G[::-1],x)
Jd=Poly.from_list(J[::-1],x)
Ji=Jd.shift(-t)
H=Poly(t-x,x)*Gi*Ji
def unit(n,p):
    n=int(n)
    assert n
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e,n%p
def ch(n,p):
    return {0:0,1:1,p-1:-1}[pow(int(n)%p,(p-1)//2,p)]

pr=(673,863,694635737,45456921049)
assert all(isprime(p) for p in pr) and [p for p in pr if p%4==3]==[863]
assert J[6]==(4*prod(pr))**2 and unit(J[6],863)[0]==2
assert int(Ji.nth(5))%863==589
p=863
for a,v in ((1,-33),(2,-66),(3,-100)):
    m=p**a
    val,lead=unit(sum(int(H.nth(i))*m**(34-i) for i in range(35)),p)
    assert val-34*a==v
    if a==2:
        assert lead==693 and ch(lead,p)==1
    if a==3:
        assert ch(lead,p)==-1
M0=int(Gi.eval(t))*J[0]
assert M0>0 and all(v>0 for v in J)
for p,expected in ((3,[16,8,8,6,0,0,0]),(7,[16,8,8,5,0,0,0])):
    assert [unit(z,p)[0] for z in J]==expected
    gt=unit(Gi.eval(t),p)
    assert gt[0]==2 and int(Gi.diff().eval(t))%p
    assert ch(-int(Gi.diff().eval(t))*J[4],p)==-1
    assert ch(-gt[1]*unit(J[1],p)[1],p)==-1
    assert min((unit(int(Ji.nth(i)),p)[0] for i in range(7) if Ji.nth(i)))==0
print("863 thresholds, normalized 3/7 units, and exact positive real branch")

def char(z,f):
    return ch(f.resultant(z.rem(f)),int(f.get_modulus()))
def word(B,p):
    model=H.set_modulus(p)
    T=Poly(x-t,x,modulus=p)
    Gs=[g for g,e in Gi.set_modulus(p).factor_list()[1]]
    Js=[g for g,e in Ji.set_modulus(p).factor_list()[1]]
    B=B.set_modulus(p)
    ans=[]
    for branch in [T]+Gs+Js:
        U=B
        d=0
        while U.rem(branch).is_zero:
            U=U.exquo(branch)
            d+=1
        ans.append(char(U,branch)*char(-model.exquo(branch),branch)**d)
    flags=[v*ans[0]**(g.degree()%2) for v,g in zip(ans[1:],Gs+Js)]
    assert flags==[(-1)**g.degree() for g in Gs]+[1]*len(Js)
    assert all(char(model,g)==1 for g,_ in B.factor_list()[1])

panel=[(23,Poly(x**3+4*x+1,x)),(31,Poly(x**3+6*x*x+13*x+2,x)),
       (47,Poly((x-1)*(x-48)*(x-37),x))]
D0=prod(p**6 for p,B in panel)
for k in (1,3):
    D=k*D0
    eq=[4,3]+[p**32 for p,B in panel]
    big=prod(eq)
    weights=[big//n*pow(big//n,-1,n) for n in eq]
    base={p:B*Poly((1+p**2*x*x)*(1+p**4*x*x),x) for p,B in panel}
    def c(i):
        residues=[2 if i==0 else 0,1 if i==0 else 0]+[
            D//p**6*int(base[p].nth(i)) for p,B in panel]
        return sum(r*w for r,w in zip(residues,weights))%big
    A=Poly.from_list([D]+[c(i) for i in range(6,-1,-1)],x)
    assert all(int(A.nth(i))%2==0 for i in range(7)) and int(A.nth(0))%4==2
    assert int(A.nth(0))%3 and unit(D,3)[0]==(k==3)
    for p,B in panel:
        assert int(A.nth(0))%p and A.set_modulus(p).monic()==B.set_modulus(p).monic()
        word(B,p)
        for depth,first in ((1,3),(2,5)):
            points=[(i,unit(A.nth(i),p)[0]-i*depth) for i in range(8)]
            height=min(v for i,v in points)
            assert [i for i,v in points if v==height]==[first,first+2]
            assert unit(A.nth(first),p)[1]==unit(A.nth(first+2),p)[1]
            assert Poly(x*x+1,x,modulus=p).is_irreducible
    for a in (1,48,37):
        assert int(A.eval(a))%47**32==0
        assert unit(A.diff().eval(a),47)[0]==int(a!=37)
        assert ch(H.eval(a),47)==1
    print("same finite panel",D,"inert exponent at 3",unit(D,3)[0])

"""Independent resultant words and Newton-face checks at 7 and 11."""
from pathlib import Path
from sympy import Poly,Symbol
from sympy.utilities.exceptions import SymPyDeprecationWarning
import warnings

warnings.filterwarnings("ignore",category=SymPyDeprecationWarning)
d={}
exec(Path("sources/2009/rank7_theta_trace_corestriction.py").read_text().split("assert sha256(','.join")[0],d)
x=Symbol("x")
G,J,t=(d[k] for k in ("G","J","t"))
Gi=Poly.from_list(G[::-1],x)
Ji=Poly.from_list(J[::-1],x).shift(-t)
H=Poly(t-x,x)*Gi*Ji
def ch(n,p):
    return {0:0,1:1,p-1:-1}[pow(int(n)%p,(p-1)//2,p)]
def unit(n,p):
    n=int(n)
    assert n
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v,n%p
def char(poly,branch):
    p=int(branch.get_modulus())
    return ch(branch.resultant(poly.rem(branch)),p)

B11t=Poly(x-t,x,modulus=11)
g11,j11,h11=(p.set_modulus(11) for p in (Gi,Ji,H))
gs=sorted([f for f,_ in g11.factor_list()[1]],key=lambda f:(f.degree(),-int(f.nth(2))))
js=sorted([f for f,_ in j11.factor_list()[1]],key=lambda f:f.degree())
assert [f.degree() for f in gs+js]==[1,3,3,7,13,2,4]
assert h11.gcd(h11.diff()).degree()==0

def signword(B):
    B=B.set_modulus(11)
    signs=[]
    for f in [B11t]+gs+js:
        m=0
        rem=B
        while rem.rem(f).is_zero:
            rem=rem.exquo(f)
            m+=1
        signs.append(char(rem,f)*char(-h11.exquo(f),f)**m)
    return tuple(s*signs[0] for s in signs[1:6])+tuple(signs[6:])

linear=[a for a in range(11) if ch(h11.eval(a),11)>=0 and signword(Poly(x-a,x))[-2:]==(1,1)]
assert linear==[3]
assert signword(Poly(x-3,x))==(1,-1,-1,-1,1,1,1)

B7=Poly((x**4+x**3+2*x*x+1)*(x-t-147),x)
f=B7.set_modulus(7).exquo(Poly(x-2,x,modulus=7))
r=t+147
assert f.is_irreducible and char(H.set_modulus(7),f)==1
assert unit(H.eval(r),7)==(12,2) and unit(Ji.eval(r),7)==(8,6)
assert unit(B7.eval(t),7)==(2,6)
assert char(B7.set_modulus(7),Poly(x*x+2*x+2,x,modulus=7))==1
assert unit(Gi.eval(t),7)==(2,2) and int(Gi.diff().eval(t))%7==5
gamma_offset=(-2*pow(5,-1,7))%7
assert gamma_offset==1 and ch((gamma_offset-3)*pow(-3,-1,7),7)==-1
for b,e in Gi.set_modulus(7).factor_list()[1]:
    if b!=Poly(x-2,x,modulus=7):
        assert char(B7.set_modulus(7),b)==1
print("linear 11 screen exact; 7-adic rational G-root ratio negative")

D=49*11**12
for depths,B11 in (((2,4),Poly(x**3+8*x*x+9*x+9,x)),((1,2,3),Poly(x-3,x))):
    f11=B11.set_modulus(11)
    assert f11.is_irreducible and char(h11,f11)==1
    bases={}
    for p,ds,B in ((7,(1,),B7),(11,depths,B11)):
        P=B
        for dep in ds:
            P*=Poly(1+p**(2*dep)*x*x,x)
        bases[p]=P
        assert D%int(P.LC())==0
    mods=[4,7**32,11**32]
    mod=4*7**32*11**32
    weight=[mod//m*pow(mod//m,-1,m) for m in mods]
    def coef(i):
        local=[2 if i==0 else 0]+[int(bases[p].nth(i))*D//int(bases[p].LC()) for p in (7,11)]
        return sum(w*v for w,v in zip(weight,local))%mod
    C=Poly.from_list([D]+[coef(i) for i in range(6,-1,-1)],x)
    assert all(int(C.nth(i))%2==0 for i in range(7)) and int(C.nth(0))%4==2
    assert int(C.nth(0))%7 and int(C.nth(0))%11
    for p,depths_here,B in ((7,(1,),B7),(11,depths,B11)):
        trace=C.set_modulus(p)
        assert trace.monic()==B.set_modulus(p).monic()
        for depth in depths_here:
            points=[(i,unit(C.nth(i),p)[0]-i*depth) for i in range(8)]
            low=min(v for _,v in points)
            k=len(B.all_coeffs())-1+2*sum(s<depth for s in depths_here)
            assert [i for i,v in points if v==low]==[k,k+2]
            front=[unit(C.nth(i),p)[1] for i in (k,k+2)]
            assert front[0]==front[1]
            assert Poly(x*x+1,x,modulus=p).is_irreducible
    w=signword(B11)
    assert w==((-1,-1,-1,-1,-1,1,1) if depths==(2,4) else (1,-1,-1,-1,1,1,1))
    print("literal coefficient denominator",D,"Newton depths",depths,"word",w)

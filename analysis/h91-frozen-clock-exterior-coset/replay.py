from ast import Assign, Name, literal_eval, parse
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
def pinned(name, sha):
    p = root / name
    assert sha256(p.read_bytes()).hexdigest() == sha
    return p

src = run_path(str(pinned("h91_first_joint_odd_veto.py",
    "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c")))
original = pinned("h91_crossphase.py",
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
old = {x.targets[0].id:literal_eval(x.value) for x in parse(original.read_bytes()).body
       if isinstance(x,Assign) and isinstance(x.targets[0],Name)
       and x.targets[0].id in {"E","S","BASE"}}
E,S,pell,W = (src[k] for k in ("E","S","pell","W"))
assert (E,S,src["GAMMA"]) == (old["E"],old["S"],old["BASE"])
src["frozen_controls"]()
t0 = 64631324164245514393583497656027420890866667
T0 = 280022543739129545452861894442299335787885807
Q = 1621*(10079*1439*90227)**2
A,B = E+S*t0,S*T0
g = gcd(A,B)
a,b = A//g,B//g
assert g==600836544 and b%2==1 and gcd(a,b)==1
for p,e,v in ((10079,2,6247),(1439,2,1006),(90227,2,79139),(1621,1,1224)):
    M=p**(e+1)
    assert pell(B,M)==(1,0) and W(pell(A,M)[1])%M==p**e*v
assert pell(B,88)==(1,0) and W(pell(A,88)[1])*pow(Q,-1,88)%88==9

class_step=12899*25799
j0=-a*pow(b,-1,class_step)%class_step
assert (j0,class_step)==(131842838,332781301)
for p,v in ((151,78),(163,53),(751,225),(811,140),(25799,5),(51599,5)):
    assert gcd(p,Q)==1 and pell(B*class_step,p)==(1,0)
    assert W(pell(A+B*j0,p)[1])%p==v

p,m = 66587,13**2*197
assert all(k>1 and all(k%d for d in range(2,isqrt(k)+1)) for k in (p,13,197))
assert p%4==3 and p-1==2*m and gcd(p,Q)==1
assert pell(g*m,p)==(1,0) and all(pell(g*(m//q),p)!=(1,0) for q in (13,197))
e=gcd(b,m)
assert e==2561 and m//e==13
s,r = 27388,22073
assert (s*s+11)%p==0 and (r*r-250)%p==0
def scalar(n):
    X,Z=pell(n,p)
    return (X+r*Z)%p

T,U = (-178+40*s)%p,(-178-40*s)%p
assert (T,U)==(29950,36281)
assert pow(T*T-4,(p-1)//2,p)==p-1
assert (32775**2-U*U+4)%p==0
roots = sorted((U+t)*pow(2,-1,p)%p for t in (32775,-32775))
assert roots==[1753,34528]
assert all(pow(y,m,p)==1 and all(pow(y,m//q,p)!=1 for q in (13,197)) for y in roots)
assert pow(scalar(2*B),13,p)==1
assert pow(scalar(2*A),13,p)==59868
assert {pow(y,13,p) for y in roots}=={7446,21364}
assert W(pell(A+B*j0,p)[1])%p==49311

n=E+S*1725
assert 1725<t0 and scalar(2*n) in roots
assert W(pell(n,p*p)[1])%(p*p)==p*7562
assert pell(A,25799)==(7,7791) and W(7791)%25799==8230
print("Seven rows pass on",j0,class_step,"with exact exterior-coset exclusion")

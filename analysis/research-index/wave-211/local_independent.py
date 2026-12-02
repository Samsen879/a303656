"""Exact fixed-axis controls, independent residual enumeration, and weight checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from sympy import Poly, Symbol
from sympy.utilities.exceptions import SymPyDeprecationWarning
import warnings
warnings.filterwarnings("ignore",category=SymPyDeprecationWarning)

d={}
exec(Path("sources/2012/five.py").read_text().split("for p in (*F,*I):")[0],d)
A,B,C,S,F,I,E,G=(d[k] for k in ("A","B","C","S","F","I","E","G"))
P0,P1=956353,5301533
def decode(menu,i):
    scale=1
    answer=1
    for q,e in menu:
        answer*=q**(i//scale%(e+1))
        scale*=e+1
    assert i<scale
    return answer
menu,fixed=d["right"]
z=fixed*decode(menu,35424943221//22611)
assert 35424943221%22611==18189 and (S//C)%z==0
plus=[0]+[q for q,e in menu]
shelves=[z//plus[j]*plus[i]*3**k for i,j,k in ((13,16,20205),(3,17,20488))]
K0=d["K"]//gcd(d["K"],P0*P1)
for chamber,ci,cj,tag,wanted in (
    (4,8864762,4286858,3856145243,(P0,P1)),
    (1,9240582,9921798,3453682843,(P0,P1)),
    (5,12651520,5927212,2542542235,(29,P0,P1))):
    k=K0*prod(p for i,p in enumerate((P0,P1)) if (chamber%4)>>i&1)
    a=k*decode(d["half"][0],ci)*decode(d["half"][1],cj)
    dd=shelves[chamber//4]
    s,ar=divmod(A,a)
    t,dr=divmod(S,dd)
    assert ar==dr==0 and a%2==s%2==0 and t%2==dd%2==1
    U=(a*a+s*s+dd*dd+t*t)//2
    x,y=(s-a)//2,(t-dd)//2
    assert U==B+2*(x*x+y*y) and B<U<=isqrt(2*B*B+25)
    assert (U%64,U%3,U%2**32)==(27,2,tag)
    assert 4*(x*x+y*y)*((x+a)**2+(y+dd)**2)==U**2-B**2
    assert 4*((x+a)**2+y*y)*(x*x+(y+dd)**2)==U**2-C**2
    actual=[]
    for j,p in enumerate(F,1):
        v=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(v) and {i for i,n in enumerate(v,1) if n%p==0}=={i for i in range(1,8) if (i&j).bit_count()%2}:
            actual.append(p)
    assert tuple(actual)==wanted and all(pow(U,2,p)!=pow(3,e,p) for p,e in product(I,E))
    print("large physical control",chamber,tag,tuple(actual))
for p,wanted in ((5501,(3058,2888,5083,2398)),(5301533,(3404344,4293179,2544938,76778))):
    assert tuple((pow(3,e,p*p)-1)//p for e in E if pow(3,e,p)==1)==wanted

# Generate U by multisets of irreducibles, never factoring the candidate U.
d={}
exec(Path("sources/2015/rank7_theta_trace_corestriction.py").read_text().split("assert sha256(','.join")[0],d)
x=Symbol("x")
t=d["t"]
Gi=Poly.from_list(d["G"][::-1],x)
Ji=Poly.from_list(d["J"][::-1],x).shift(-t)
Hi=Poly(t-x,x)*Gi*Ji
H=Hi.set_modulus(7)
simple=Poly(x-2,x,modulus=7)
q=Poly(x*x+2*x+2,x,modulus=7)
gf=[g for g,_ in Gi.set_modulus(7).factor_list()[1] if g!=simple]
g1,g2,g3,g20=sorted(gf,key=lambda p:p.degree())
br=(q,g2,g20,g1,g3)
def leg(n,p=7):
    return {0:0,1:1,p-1:-1}[pow(int(n)%p,(p-1)//2,p)]
def chi(a,f):
    return leg(f.resultant(a.rem(f)))
def factor_sign(F):
    return tuple(chi(-H.exquo(f),f) if f==F else chi(F,f) for f in br)

one=Poly(1,x,modulus=7)
atoms=[]
for j in range(1,5):
    for co in product(range(7),repeat=j):
        a=Poly.from_list([1,*reversed(co)],x,modulus=7)
        if a!=simple and a.is_irreducible:
            atoms.append((j,a,chi(H,a),factor_sign(a)))

def multiset(n,i=0):
    if n==0:
        yield ()
        return
    for j in range(i,len(atoms)):
        d=atoms[j][0]
        if d>n:
            break
        for tail in multiset(n-d,j):
            yield (j,*tail)

rows,types,signs=[],Counter(),Counter()
for m in range(1,6):
    init=factor_sign(simple)
    counter=[0]*5
    count=0
    for row in multiset(5-m):
        count+=1
        word=Counter(row)
        if any(atoms[i][2]==-1 and e%2 for i,e in word.items()):
            continue
        counter[0]+=1
        values=tuple(init[j]**m*prod(atoms[i][3][j]**e for i,e in word.items()) for j in range(5))
        for i,ok in enumerate((values[0]==1,values[1]==1,values[2]==1,values[3]==values[4]),1):
            if not ok:
                break
            counter[i]+=1
        else:
            assert m==1 and len(word)==len(row)
            types[tuple(atoms[i][0] for i in row)]+=1
            signs[-values[3]]+=1
    assert count==(6*7**(4-m) if m<5 else 1)
    rows.append(counter)
assert rows==[[627,301,156,70,70],[96,41,17,12,0],[17,6,3,0,0],[3,0,0,0,0],[1,0,0,0,0]]
assert types=={(4,):45,(1,3):17,(1,1,2):6,(2,2):2} and signs=={-1:35,1:35}
print("quintic multisets",rows,sorted(types.items()),sorted(signs.items()))

def part(a):
    a=int(a)
    v=0
    while a%7==0:
        a//=7
        v+=1
    return v,a%7
U=Poly(x**4+4*x**3+x*x+2*x+1,x)
for n,u,passes in ((2,4,True),(8,1,True),(2,3,False)):
    a=t+7**n*u
    h,j=part(Hi.eval(a)),part(Ji.eval(a))
    assert h[0]%2==j[0]%2==0 and leg(h[1])==1
    B=U*Poly(x-a,x)
    sign=leg(part(B.eval(t))[1])
    assert (sign==-1)==passes
    gt=(u-1)*pow(u,-1,7) if n==2 else -u
    assert leg(gt)==-1
    print("local depth and word",n,u,passes,h,j)

# Soft weights: exact telescoping and the multiplicity budget.
for p,j,k in product((5,13,17),range(10),range(1,9)):
    y=Q(1,p*p)
    a=1-sum((1-y)*y**(s-1) for s in range(1,min(j,k)+1))
    assert a==y**min(j,k) and 0<=a-y**j<=y**k
    assert sum(y**s for s in range(j+1))<=1/(1-y)
assert 32*Q(5,4)**2==50
for a,b in product(range(4),repeat=2):
    if a+b<=3:
        assert a*b<=2
print("soft telescoping and multiplicity, including oriented packet counts")

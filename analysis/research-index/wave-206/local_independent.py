"""Exact modular controls using resultants rather than quotient powers."""
from fractions import Fraction as Q
from itertools import product
from math import gcd,prod
from pathlib import Path
from runpy import run_path
from sympy import Poly,Symbol
import warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
data=run_path("sources/1979/ordinate_larger_sieve.py")
t,G,J,JX,P=(data[k] for k in ("t","G","J","JX","P"))
x=Symbol("x")

def polynomial(a,p):
    return Poly.from_list(list(reversed(a)),x,modulus=p)

def character(n,p):
    return {0:0,1:1,p-1:-1}[pow(int(n)%p,(p-1)//2,p)]

def normchar(a,f,p):
    # A monic f has resultant equal to the residue-field multiplication norm.
    # Computing it as a polynomial resultant differs from Euler powering in f.
    return character(f.resultant(a.rem(f)),p)

def support(k,p):
    return Poly(x**7-k,x,modulus=p)

def physical(p):
    T=polynomial([-t,1],p)
    H=-T*polynomial(G,p)*polynomial(JX,p)
    return H

for p,expected in ((29,(13,13)),(23,(2,12)),(41,(5,20)),(19,(2,9)),(37,(3,12))):
    H=physical(p)
    pol=polynomial(P,p)
    assert pol.gcd(pol.diff()).degree()==0 and pol.degree()==34
    assert (pol.eval(0)%p==0)==(p==37)
    full,scalar=0,0
    for k in range(1,p):
        if character(pol.eval(k),p)!=1:
            continue
        scalar+=1
        full+=all(normchar(H,q,p)==1 for q,_ in support(k,p).factor_list()[1])
    assert (full,scalar)==expected
densities=[Q(55,128),Q(1,8),Q(1,4),Q(1,8),Q(1,4),Q(1,16)]
harmonic=sum(1/v for v in densities)/6
assert harmonic==Q(388,55) and 2/harmonic==Q(55,194)
print("five literal resultant-based projective controls and larger-sieve exponent",2/harmonic)

def odd_model(p):
    a=-int(polynomial(G,p).eval(t))*J[0]%p
    assert a
    # Obtain the model from H(t+d) = -d F(d) by a reversed Laurent substitution.
    H=physical(p)
    dc=H.shift(t).all_coeffs()[::-1]
    assert len(dc)==35 and dc[0]==0
    h=polynomial([int(dc[34-i])*pow(a,32-i,p) for i in range(34)],p)
    assert h.degree()==33 and int(h.LC())==1 and h.gcd(h.diff()).degree()==0
    return a,h

survivors={29:(14,()),37:(5,()),41:(8,()),53:(7,()),61:(16,()),
           73:(13,(1,)),89:(22,()),97:(13,(48,))}
for p,expected in survivors.items():
    H=physical(p)
    a,h=odd_model(p)
    z=Poly(x,x,modulus=p)
    qs=[q for q,e in h.factor_list()[1] if e==1]
    target=tuple(normchar(z,q,p) for q in qs)
    assert -1 in target and 0 not in target
    assert character(-J[-1],p)==1
    assert p%4==1 and 7*t*J[-1]%p
    count=0
    accepted=[]
    for k in range(p):
        K=support(k,p)
        # The factor X occurs seven times at k=0, hence one test and odd multiplicity.
        if any(normchar(H,q,p)==-1 for q,_ in K.factor_list()[1]):
            continue
        count+=1
        candidate=((t*z+a)**7-k*z**7).monic()
        # Retain the whole repeated support at k=0: its seventh power
        # contributes the same word as the linear reduction.
        words=[]
        for q in qs:
            unit, multiplicity=candidate,0
            while unit.rem(q).is_zero:
                unit=unit.exquo(q)
                multiplicity+=1
            if multiplicity%2:
                unit*=h.exquo(q)
            words.append(normchar(unit,q,p))
        if tuple(words)==target:
            assert K.gcd(H).degree()==0
            accepted.append(k)
    assert (count,tuple(accepted))==expected
a,b=34241009439906,12658413841
assert b==prod((29,37,41,53,61,89)) and gcd(a,b)==1
assert a%4==2 and b%2==1 and (a-b)%73==(a-48*b)%97==0
assert (a-pow(2,7,11)*b)%11==0 and character(physical(11).eval(2),11)==-1
print("eight full Kummer words by resultants; eight square leading units; separation at 11")

# Check the divisibility control and exact residue equalities in the native D=1 exchange.
body=Path("sources/1978/check.py").read_text().split("total = Counter()")[0]
f={}
exec(body,f)
d,S,ell,z0,k0,K,lo,hi=(f[k] for k in ("d","S","ell","z0","k0","K","lo","hi"))
q=6529
assert (q-1)==8*816 and all(pow(3,816//r,q)!=1 for r in (2,3,17)) and pow(3,816,q)==1
assert gcd(310085718907210273,f["other"])==q and f["other"]%q==0 and f["other"]%(q*q)
assert lo<=d<=hi and lo<=S//d<=hi
P1,P2=29**2,956353**2
def branches(m):
    return {d%m,-d%m,(S//d)%m,(-(S//d))%m}
nums={(x*P2*pow(P2,-1,P1)+y*P1*pow(P1,-1,P2))%K for x,y in product(branches(P1),branches(P2))}
assert len(nums)==16 and {x*pow(d,-1,K)%K for x in nums}==set(f["base"])
assert all((x*x+S*S*pow(x,-2,K)-d*d-(S//d)**2)%K==0 for x in nums)
u,k=150441071552754625,4385
z=3**k*z0*u
assert S%z
for p in (29,53,956353):
    m=p*p
    total=(ell+z*z+(S*pow(z,-1,m))**2)%m
    u0=total*pow(2,-1,m)%m
    j=f["F"].index(p)+1
    assert all((u0*u0-pow(3,e,m))%m and
               (u0*u0%p==pow(3,e,p))==(bool((i&j).bit_count()%2))
               for i,e in enumerate(f["E"],1))
print("16 exact reciprocal CRT addresses, 6529 support, formal 53 nondivisor")

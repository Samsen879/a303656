"""Independent exact checks for the Wave 205 proof audit."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

# Obtain the literal orbit, without importing the determinant verifier.
orbit={}
for line in Path("sources/1975/check.py").read_text().splitlines():
    if line.startswith(("E = ","S = ")):
        name,n=line.split(" = ")
        orbit[name]=int(n)
E,S=orbit["E"],orbit["S"]
a,b,H=172,181,24244
A,B,C=17600*b*b+2*a*b,a*(2*b-a),356*a*b
P,J,Q0=A*B,C*(A+B),(A-B)**2+C*C
assert A+B+C==H**2
M=2**35*b**4
raw=[1,Q(J,P),Q(2*P+Q0,P),Q(J,P),1]
c=[Q(1)]
for i in range(1,10):
    c.append(( (raw[i] if i<len(raw) else 0)-sum(c[k]*c[i-k] for k in range(1,i)) )/2)
assert c[3]!=0 and (16*P**3)%c[3].denominator==0
assert c[3]==-Q(J,4*P*P)*(Q0-Q(J*J,4*P))
assert sum(abs(raw[i])/M**i for i in range(1,5))<Q(1,2)
# sum_{j>=4} 2*j*(j-1)*(j-2)/2**(j-4) = 360
assert 2*(6*Q(1,2)**3/(1-Q(1,2))**4-6*Q(1,2)**3)/Q(1,2)**4==360
assert 360<2**12
assert (2**16*P**3*M**4).bit_length()==409
assert (16*M**3)**2*P<2**500
assert E+29*S<=3*(E+10*S)-5 and E+10*S>=9

# Independent modular evaluation in the split field and trace recurrence.
residues=[]
for r in (22,-22):
    u=(19+6*r)%79
    assert r*r%79==10
    w=pow(u,10*E,79)
    assert pow(u,10*S,79)==1
    residues.append((A*w+C+B*pow(w,-1,79))%79)
assert residues==[45,22] and set(residues)<={i*i%79 for i in range(79)}
previous,current=2,38
for _ in range(9):
    previous,current=current,38*current-previous
trace=current
assert trace>2**51
previous,current=2,trace
small={}
for n in range(14):
    T=previous
    N=P*T*T+J*T+Q0
    r=isqrt(N)
    small[n]=(r*r==N,N.bit_length())
    previous,current=current,trace*current-previous
assert small[0][0] and [small[n] for n in range(10,14)]==[(False,v) for v in (1094,1199,1304,1409)]
for u,v in product(range(-35,36),repeat=2):
    if gcd(u,v)!=1:
        continue
    d=u*u+v*v
    x=100*(v*v-u*u)-400*u*v
    y=200*(v*v-u*u)+200*u*v
    assert x*x+y*y==50000*d*d and 100000%gcd(gcd(x,y),d)==0
print("determinant c3, literal bounds, two mod-79 components, trace and rational circle controls")

# The original fixture computes the sextic norm. Here test by the literal
# X-polynomials and independent inversion of the seventh-power map.
p=173
literal=run_path("sources/1974/all_depth_local.py")
G,JX,t=literal["G"],literal["JX"],literal["t"]
def at(coeff,x,m):
    return sum((a%m)*pow(x,i,m) for i,a in enumerate(coeff))%m

def v(n,p):
    j=0
    assert n
    while n%p==0:
        n//=p
        j+=1
    return j

def lift(x,poly,power):
    m=p**power
    hits=[x+i*m for i in range(p) if at(poly,x+i*m,m*p)==0]
    assert len(hits)==1
    return hits[0]
rG,rJ=(lift(136,poly,1) for poly in (G,JX))
assert (rG,rJ)==(12765,29719)
roots=tuple(pow(x,7,p*p) for x in (rG,rJ))
assert len(set(roots))==2
assert v(at(JX,rG,p*p),p)==v(at(G,rJ,p*p),p)==1
# Norm R has valuation 1 at the exact G root; its other six-degree
# component is a unit, as certified by the literal off-axis check.
assert v(at(literal["R"],roots[0],p*p),p)==1
assert at(literal["P"],roots[0],p*p)==0

m=p*p
numbers=[k for k in range(142,m,p) if k not in roots]
squares={j*j%p for j in range(1,p)}
good=[]
for k in numbers:
    x=pow(k,pow(7,-1,p*(p-1)),m)
    assert pow(x,7,m)==k
    h=(t-x)*(at(G,x,m)//p)*(at(JX,x,m)//p)%p
    if h in squares:
        good.append(k)
assert (len(good),len(numbers)-len(good))==(86,85)
assert 20902 in good and 4121 not in good
# Follow each depth-three root and count the first nonzero odd-depth shell.
for root,poly in ((rG,G),(rJ,JX)):
    deeper=lift(lift(root,poly,2),poly,3)
    k0=pow(deeper,7,p**4)
    count=0
    for j in range(1,p):
        k=(k0+j*p**3)%p**4
        x=pow(k,pow(7,-1,p**3*(p-1)),p**4)
        g,h=at(G,x,p**4),at(JX,x,p**4)
        e,f=v(g,p),v(h,p)
        assert sorted((e,f))==[1,3]
        count+=((t-x)*(g//p**e)*(h//p**f))%p in squares
    assert count==86
mass=(Q(86)+Q(1,p+1))/p
assert (mass,mass/p)==(Q(14965,30102),Q(14965,5207646))
print("native k-scan 86/85/2, equal 86-digit deeper shells, exact G root retains odd sextic valuation",mass,mass/p)

# Exhaustively compare the character algorithm with direct residue checks,
# using several overlapping masks and inconsistent rows at distinct primes.
count=run_path("sources/1976/bulk_local.py")["sign_count"]
systems=0
for p in (11,19,43):
    exceptions={0,1,2,3,4}
    factors=[[-x,1] for x in sorted(exceptions)]
    squares={a*a%p for a in range(1,p)}
    for masks in combinations((0,1,3,5,6,7,15,31),3):
        for signs in product((-1,1),repeat=3):
            rows=list(zip(masks,signs))
            direct=sum(
                all((1 if prod(x-i for i in range(5) if mask>>i&1)%p in squares else -1)==sign
                    for mask,sign in rows)
                for x in range(p) if x not in exceptions)
            lo,hi=count(p,exceptions,factors,rows)
            assert lo<=direct<=hi
            systems+=1
    assert count(p,exceptions,factors,[(3,1),(5,1),(6,-1)])==(0,0)
assert systems==1344 and 2052**2==4210704
assert 2052**2-2049*2052-4352==1804
print("direct residue checks",systems,"and threshold margin",1804)

# Shared-gcd eligibility has to be imposed before taking inclusion-exclusion.
ell,u,h=19,19**2,19**2
g=gcd(u,h)
assert (u*5-h)%ell**2==0 and gcd(u,1)!=g
assert sum((-1)**j for j in range(2) if (u*5-h)%ell**j==0)==0
assert gcd(u,ell**2)==g and (u*5-h)%ell**3
# Check the exact harmonic local mean at an inert prime when h is a unit:
# p runs over unit residues, probability v(up-h)=i>=1 is ell**-i.
odd=Q(ell,ell*ell-1)
assert 1-(1-Q(1,ell**2))*odd==Q(ell-1,ell)
assert Q(11,7)*(1-Q(81649,100000))<Q(289,1000)
print("shared-gcd branch countercontrol and generic inert factor")

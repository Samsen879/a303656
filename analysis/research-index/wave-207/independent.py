"""Wave 207 checks with separate divisor decoding, polynomial tests and constants."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path
from sympy import Poly,Symbol

# Reuse stock construction only. Re-decode via place weights and check the
# exact scalar identities separately from the source's Gaussian routines.
context={}
exec(Path("sources/1983/replay.py").read_text().split("for p in (*F,*I):")[0],context)
A,S,B,E,F,I,G=(context[k] for k in ("A","S","B","E","F","I","G"))

def expand(menu,code):
    divisor=1
    place=1
    for q,e in menu:
        divisor*=q**((code//place)%(e+1))
        place*=e+1
    assert 0<=code<place
    return divisor

def seed(stock,address):
    menu,fixed=stock
    return fixed*3**(address%22611)*expand(menu,address//22611)

def fingerprint(z):
    return sha256(z.to_bytes((z.bit_length()+8)//8,"big",signed=True)).hexdigest()

fixtures=(
 (333444417,32770686208,1017058,19349,3882827227,(53,5301533)),
 (326389785,35424943221,1016194,19565,2839633499,(29,956353)),
 (333444417,32770686208,85034,4746065,480404379,(73,53,5301533)),
 (333444417,32770686208,203080,1995748,1038762907,(29,53,5301533)),
 (326389785,35424943221,5815,2181077,4291840475,(29,53,956353)),
 (326389785,35424943221,32279,1072181,4155156891,(29,53,956353)))
targets=set()
for ai,di,i,j,tag,wanted in fixtures:
    a0=seed(context["left"],ai)
    a=a0//gcd(a0,G)*expand(context["half"][0],i)*expand(context["half"][1],j)
    d=seed(context["right"],di)
    s,ra=divmod(A,a)
    t,rd=divmod(S,d)
    assert ra==rd==0 and a%2==s%2==0 and d%2==t%2==1
    x,y=(s-a)//2,(t-d)//2
    U=(a*a+d*d+s*s+t*t)//2
    assert 2*U==a*a+d*d+s*s+t*t and U==B+2*(x*x+y*y)
    assert B*B<U*U<=2*B*B+25 and (U%64,U%3,U%2**32)==(27,2,tag)
    coords=[]
    for (r,s0),(v,w),e in (((x,y),(x+a,y+d),E[3]),((x+a,y),(x,y+d),E[1])):
        # Compute real and imaginary coordinates, with a separate norm-product check.
        c=(2*(r*v-s0*w),2*(r*w+s0*v))
        assert c[0]**2+c[1]**2==4*(r*r+s0*s0)*(v*v+w*w)==U*U-3**e
        coords.extend(c)
    reads={}
    for row,p in enumerate(F,1):
        rr=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        required={i for i in range(1,8) if (i&row).bit_count()%2}
        reads[p]=(all(rr) and {i for i,r in enumerate(rr,1) if not r%p}==required)
    assert tuple(p for p,ok in reads.items() if ok)==wanted
    assert all(pow(U,2,p)!=pow(3,e,p) for p,e in product(I,E))
    assert U not in targets
    targets.add(U)
    if tag==2839633499:
        assert fingerprint(U)=="82ca4d2231cbca9ad93847eb3b3f04708f1560d00ab42010a0997091b995ee7f"
    print("literal",tag,wanted,"U,a,d,x,y,norm SHA256",*(fingerprint(z) for z in (U,a,d,x,y,*coords)))

# Extract the literal constants without importing the original verifier.
native={}
exec(Path("sources/1984/rank7_theta_trace_corestriction.py").read_text().split("assert sha256(','.join")[0],native)
t,G,J=native["t"],native["G"],native["J"]
x=Symbol("x")

def powrem(a,n,f,p):
    acc=Poly(1,x,modulus=p)
    while n:
        if n%2:
            acc=(acc*a).rem(f)
        a=(a*a).rem(f)
        n//=2
    return acc

def degree_count(coeff,p):
    f=Poly.from_list(coeff[::-1],x,modulus=p)
    z=Poly(x,x,modulus=p)
    h=z
    ds={}
    assert f.gcd(f.diff()).degree()==0
    for i in range(1,f.degree()+1):
        h=powrem(h,p,f,p)
        degree=f.gcd(h-z).degree()-sum(j*u for j,u in ds.items() if i%j==0)
        assert degree>=0 and degree%i==0
        if degree:
            ds[i]=degree//i
    assert sum(d*n for d,n in ds.items())==f.degree()
    return ds

assert degree_count(J,73)=={6:1}
assert degree_count(G,2)=={8:1,19:1} and degree_count(G,5)=={10:1,17:1}
assert isqrt(J[6])**2==J[6] and J[6]%7

def ev(c,x):
    return sum(a*x**i for i,a in enumerate(c))

def v7(n):
    if not n:
        return float("inf")
    v=0
    while n%7==0:
        n//=7
        v+=1
    return v

shiftedG=[sum(comb(i,j)*G[i]*t**(i-j) for i in range(j,len(G))) for j in range(len(G))]
assert v7(shiftedG[0])==2 and shiftedG[1]%7==J[4]%7==5
assert tuple(map(v7,J))==(16,8,8,5,0,0,0)
assert [((t-j)*ev(G,j)*ev(J,j-t))%7 for j in range(7)]==[5,4,0,0,1,3,6]
assert [ev(J,j-t)%7 for j in (1,3,4)]==[6,5,5]
assert {-25%7,6,5,3}.isdisjoint({a*a%7 for a in range(7)})

counts={}
base=[comb(7,j)*t**(7-j) for j in range(8)]
for a,b,delta in product(range(7),range(7),(0,7,49)):
    s=base.copy()
    s[0]=delta
    s[1]+=7*a
    s[2]+=7*b
    best,j=min((Fraction(v7(s[i]),7-i),i) for i in range(7) if s[i])
    assert best==Fraction(1,7-j) and j<=3
    assert all(Fraction(v7(c),7-i)>best for i,c in enumerate(s[:7]) if i!=j and c)
    for c in (shiftedG,J):
        degree=1 if c is shiftedG else 4
        assert all(v7(h)+i*best>degree*best for i,h in enumerate(c) if i!=degree)
    counts[7-j]=counts.get(7-j,0)+1
assert counts=={7:49,6:84,5:12,4:2}
print("Frobenius factor degrees; 147 exact ramified local controls",sorted(counts.items()))

# Make the use of logarithmic constants and literal cutoff comparisons exact.
pinned={}
for line in Path("sources/1989/replay.py").read_text().splitlines():
    if line.startswith(("E = ","S = ")):
        key,n=line.split(" = ")
        pinned[key]=int(n)
E,S=pinned["E"],pinned["S"]
assert 10**229<E<10**230 and S>0
assert sum(Fraction(7,3)**j/factorial(j) for j in range(11))>10
assert sum(4**j/Fraction(factorial(j)) for j in range(11))>38
l0,l1=1,0
for _ in range(10):
    l0,l1=19*l0+60*l1,6*l0+19*l1
assert l0>2**50
budget=2*30**6*3**5*4**2*3*100*2**33
assert budget < 2**84 and budget*2 < 9*2**82
assert 6*2**8*19<2**15 and 2**16+2*(52+8)+4*(17+4)<2**17
assert 2**78*690**3*10**196<E and (2**78*690**3)**50<E**7
# Compute both anchored controls as scalar split-field reads.
u,v=61*10**22+79,73*10**22
d=u*u+v*v
a=100*(v*v-u*u)-400*u*v+180*d
H=200*(v*v-u*u+u*v)
assert 10**24<d<10**49 and gcd(a,d)==1
for a,b,H,expected in ((172,181,24244,(45,22)),(a,d,H,(73,55))):
    A,B,C=17600*b*b+2*a*b,a*(2*b-a),356*a*b
    P,J,Q=A*B,C*(A+B),(A-B)**2+C*C
    assert A+B+C==H*H and J*J-4*P*Q==(A-B)**2*(C*C-4*P)
    r=[]
    for z in (22,-22):
        eta=(19+6*z)%79
        w=pow(eta,10*E,79)
        assert pow(eta,10*S,79)==1
        r.append((A*w+C+B*pow(w,-1,79))%79)
    assert tuple(r)==expected and set(r)<={i*i%79 for i in range(79)}
print("Matveev product constant",budget,"both monotone cutoffs and mod-79 controls verified")

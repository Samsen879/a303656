from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,lcm,prod
from pathlib import Path

patch=Path("sources/2122/README.md").read_text()
assert all(s in patch for s in ["A_0}{H}","B\\Theta\\log(2H)","\\Theta H}{A_0}","A_0/\\sqrt{\\Theta}"])
assert F(1,8)+F(3,4)+F(1,16)==F(15,16)
assert F(1,1000)+F(515,1000)*F(31,16)-1==-F(19,16000)
assert F(1,2000)>F(1,3000)
print("patched normalization and balanced prime exponent verified")

W=216*prod((7,19,31,11,71))
a=1339546211%W
X,Y,q,g=10**21,10**10*W,431,43*67
shifts=[3**c+5**d for c,d in ((6,2),(10,8),(10,12))]
def combine(a,m,b,n):
    d=gcd(m,n)
    if (b-a)%d:
        return None
    return a+m*((b-a)//d*pow(m//d,-1,n//d)%(n//d)),lcm(m,n)
for b,expected in ((1,(0,81)),(43,(8,27)),(67,(8,27))):
    dead=total=0
    for s,t in product(shifts,repeat=2):
        if s==t:
            continue
        for r in (47,59):
            u=b*23*r
            got=combine(*combine(s,u,a,W),t,g*q)
            if got is None:
                assert (t-s)%gcd(b,g)
                dead+=1
            else:
                root,mod=got
                assert mod==W*g*u*q//gcd(b,g)
                total+=(X+Y-root)//mod-(X-root)//mod
    assert (dead,total)==expected
    print("semiprime generalized CRT",b,dead,total)

# Recompute collision-energy constants and orbit fibers independently.
def cycle(a,m):
    n=1%m
    tape=[]
    while n not in tape:
        tape.append(n)
        n=n*a%m
    j=tape.index(n)
    return j,tape[j:]
S=B=0
for m2,m3 in product((1,2,4,8),(1,3,9,27)):
    for bits in product((0,1),repeat=5):
        pieces=[m2,m3,*[p**e for p,e in zip((7,11,19,31,71),bits)]]
        e=cycle(3,m3)[0]
        k3,k5=[lcm(*(len(cycle(a,m)[1]) for m in pieces)) for a in (3,5)]
        w=isqrt((k3+4*e+4*e*e)*k5)+1
        S+=(0 if m2==2 else 1 if m2==1 else 2)*w
        B+=(m2==1)*w
assert (S,B)==(67252,13206)
for q,p,want in [(7*13**2,13,(13,13)),(43*7**2,7,(1,1))]:
    fibers=[]
    for a in (3,5):
        k,orbit=cycle(a,q)
        c=set(Counter(x%(q//p) for x in orbit).values())
        n,=c
        fibers.append(n)
        length=12 if a==3 else 8
        r=(length-k)%len(orbit)
        diff=Counter(pow(a,i,q) for i in range(length))
        for x in orbit:
            diff[x]-=F(length,len(orbit))
        assert sum(v*v for v in diff.values())==k+F(k*k,len(orbit))+r*(1-F(r,len(orbit)))
    assert tuple(fibers)==want
    print("orbit fiber widths",q,fibers)
for m in range(1,100):
    # Ordered terms by multiplicity in the standardized sixth-power expansion.
    assert m+15*m*(m-1)+10*m*(m-1)+15*m*(m-1)*(m-2)<=41*m**3

# Original polynomial coefficients and digit lifts, without the SymPy verifier.
p=39929
def ev(coeff,r,m):
    v=0
    for c in reversed(coeff):
        v=(v*r+c)%m
    return v
U=[501228532251972,7584175557,22030,73357241204652567645542560]
V=[1005558538971546,1956284379,2214,-258332181548692548]
W=[6212112102,316809549,79153767]
Z=[6849037377,354927825,161030268]
def j(z,m):
    u,v,w,t=[ev(a,z,m) for a in (U,V,W,Z)]
    return (u*u+v*v+z*(w*w+t*t))%m
def g(z,m):
    x=z+5**10
    return (pow(x,27,m)-pow(x,20,m)+pow(3,540,m)-pow(3,113,m)+7986363)%m
def h(z,m):
    return -z*g(z,m)*j(z,m)%m
def lift(f,r,p,n):
    m=p
    while m<p**n:
        r,=(r+i*m for i in range(p) if f(r+i*m,m*p)==0)
        m*=p
    return r
m=p**8
i=lift(lambda z,m:(z*z+1)%m,(-14772)%p,p,8)
r=lift(j,0,p,8)
rg=lift(g,0,p,2)
assert (r//p%p,rg//p%p)==(4386,889)
def forms(z,m,c,d):
    u,v,w,t=[ev(a,z,m) for a in (U,V,W,Z)]
    return (u+i*v+(c+d*z)*(w+i*t))%m,(z*(w-i*t)-(c+d*z)*(u-i*v))%m
def quotient(z):
    return -(ev(U,z,m)+i*ev(V,z,m))*pow((ev(W,z,m)+i*ev(Z,z,m))%m,-1,m)%m
z1,z2=r+p*p,p*p
a,b=quotient(z1),quotient(z2)
assert (a-b)%p==0
d=(a-b)//p*pow((z1-z2)//p,-1,p**7)%p**7
c=(b-d*z2)%p**7
assert (c%p,d%p)==(29144,38755)
assert forms(z1,p**7,c,d)[0]==forms(z2,p**7,c,d)[0]==0
z3=lift(lambda z,m:forms(z,m,c,d)[1],0,p,7)
for z,e,u in [(z1,4,19246),(z2,4,24429),(z3,6,8095)]:
    assert h(z,p**(e+1))==u*p**e and pow(u,(p-1)//2,p)==1
for z,side in [(-217,0),(-36287,1)]:
    assert forms(z,p,c,d)[side]==0
    assert lift(lambda x,m:forms(x,m,c,d)[side],z%p,p,2)%p==z%p
    assert pow(h(z,p),(p-1)//2,p)==p-1
print("literal collision interpolation and full support veto verified")

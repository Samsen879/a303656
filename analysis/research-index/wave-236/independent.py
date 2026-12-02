"""Independent exact subgroup, packing, gate, and optional controls."""
from ast import Assign, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path


def orbit(b,p):
    return {pow(b,j,p) for j in range(p-1)}


def mult(a,b,p):
    return Counter({r:sum(a[x]*b[(r-x)%p] for x in a) for r in range(p)})


# Work in Z[X]/(X^p-1) so the Fourier coset products compare exactly
# before any evaluation at a root of unity.
for p in (7,11,13,17,19,23,31,37,43,61):
    H,K=orbit(3,p),orbit(5,p)
    J={a*b%p for a in H for b in K}
    assert len(J)==lcm(len(H),len(K))
    dh=Counter((x-y)%p for x in H for y in H)
    dk=Counter((x-y)%p for x in K for y in K)
    unused=set(range(1,p))
    while unused:
        c=min(unused)
        coset={c*x%p for x in J}
        unused-=coset
        left=Counter()
        hsum,ksum=Counter(),Counter()
        for v in coset:
            x=Counter({v*f%p:d for f,d in dh.items()})
            y=Counter({v*f%p:d for f,d in dk.items()})
            left.update(mult(x,y,p))
            hsum.update(x)
            ksum.update(y)
        right=mult(hsum,ksum,p)
        assert all(left[r]*len(J)==right[r] for r in range(p))
    ptime=isqrt(len(J))
    assert len({pow(3,i,p)*pow(5,j,p)%p for i in range(ptime+1)
                for j in range(ptime+1)})<(ptime+1)**2
    nr=sum(dh[i]*dk[i] for i in dh)
    collision=F(nr,len(H)**2*len(K)**2)
    assert collision<=min(F(1,len(H)),F(1,len(K)),
                          F(1,p)+F(p,len(J)*len(H)*len(K)))
print("exact Fourier group-algebra coset checks",10)

# The log bounds use a larger cyclotomic product instead of the LCM.
phi={}
bound=1
for h in range(1,100):
    den=prod(phi[d] for d in range(1,h) if h%d==0)
    phi[h],rem=divmod(3**h-1,den)
    assert rem==0
    bound*=phi[h]
    if h>=71:
        assert 694*bound.bit_length()<350*h*h
exp=lambda x:sum(x**j/factorial(j) for j in range(11))
assert all(exp(x)>y for x,y in ((F(347,500),2),(F(11,10),3),(F(17,10),5),
                                (F(11,4),15),(F(31,10),21),(F(3),16)))
eps=F(1000001,1000000)
# One mark budget and Abel: factor 8/(1-3/5)=20.
assert F(1024,1023)**3<F(101,100)**2
assert F(7,5)*F(9,4)*F(101,100)+F(11)*F(101,100)*F(8,27)<8
assert F(8)/(1-F(3,5))==20
# Integral split t0=16 Z^(3/7), replacing 16^(-2/5) by 1/3.
assert 16**2>3**5
left=F(7,20)*16*(F(6,5)*F(3,7)+F(4,70))
right=20*F(5,2)*F(1,3)*(F(6,5)*F(3,7)+F(7,70))
assert eps*(left+right)<14
assert eps*F(51,50)*F(12,5)<F(5,2)
assert 2560*75<2**30 and F(3,7)>F(1,75)
assert F(33,4)*(F(6,5)*F(31,10)+F(8,5))/21<F(9,4)
assert 22*(F(10,9)+F(5,3))<62
assert F(8,3)*(62*13+26)==F(6656,3)<2300
print("packing lower-split outward coefficient",eps*(left+right))

def root_floor(n,k):
    # Integer Newton iteration, independent of the pinned bisection.
    a=1<<((n.bit_length()+k-1)//k)
    while True:
        b=((k-1)*a+n//a**(k-1))//k
        if b>=a:
            assert a**k<=n<(a+1)**k
            return a
        a=b

joint=-(-155939673538953189365634//695533608)
for s,head,ticks,cap in ((127,joint,849650482,224202342928942),
                        (129,224201827084073,399451544,224202226535619)):
    Z=21*2**(s-6)
    assert Z>3**70
    Lo=F(69*(s-2),100)
    Hi=max(128,F(25*(s-1),36))
    C=F(2**(s+1),3)
    t=F(5,2**20)
    P=F(33,2*root_floor(Z**4,7))+F(9,4*isqrt(Z)*Lo)+F(5*3**20,4*Z)
    R=(24*P+F(3936,25*Z))/F(157,50)**2+(2300*(1+F(25*s,18))+512)/C
    phi=F(135,8)*Hi/C
    eps=F(1,2**220)
    f=1+F(1,10**18)
    lin=f*((R+phi+3*eps)/t**2+6*eps/t)
    sq=F(225,10**6)*phi*(2*f/t)**2
    def gate(k):
        room=F(k,10**18)-lin
        return room>0 and room**2>sq
    assert gate(ticks) and not gate(ticks-1)
    assert cap==head+ticks+2
    assert F(104,69)*Z+230<2**(s-1)
    assert 2**(s-5)>320+10*2**33
    print("onset payment cap margin",s,ticks,cap,224202369437801-cap)

cs,=[literal_eval(n.value) for n in parse(Path("sources/2079/verify.py").read_text()).body
     if isinstance(n,Assign) and getattr(n.targets[0],"id",None)=="cs"]
p=2447
t=5**10
r=1075
def g(z,m):
    return (pow(z+t,27,m)-pow(z+t,20,m)+pow(3,540,m)-pow(3,113,m)+7986363)%m
def j(z,m):
    return sum(a*pow(z,i,m) for i,a in enumerate(cs))%m
assert [x for x in range(p) if g(x,p)==j(x,p)==0]==[r]
a,b=[next(r+p*k for k in range(p) if f(r+p*k,p*p)==0) for f in (g,j)]
ga=(27*pow(r+t,26,p)-20*pow(r+t,19,p))%p
jb=sum(i*v*pow(r,i-1,p) for i,v in enumerate(cs) if i)%p
assert (a,b,(b-a)//p)==(407277,4674845,1744)
assert -r*ga*jb%p==2445 and pow(2445,(p-1)//2,p)==p-1
assert -g(0,p)*j(0,p)*pow(r,-1,p)%p==1862
print("2447 independent full linear residue and both lifts",a,b)

L=2940465204810
p=431
first=[(pow(b,L*43,p*p)-1)%(p*p)//p for b in (3,5)]
assert first==[130,158]
assert all(pow(b,L,p)!=1 and pow(b,L*43,p)==1 for b in (3,5))
for e in (2,3,4):
    for b in (3,5):
        k=43*p**(e-1)
        assert pow(b,L*k,p**e)==1 and pow(b,L*k//p,p**e)!=1
density=F(22,81)*prod(F(q-1,q) for q in (43,59,127))
assert density>F(129,500)
print("431 primitive lifts and visible fiber density",first,density)

"""Alternative finite controls for the three Wave 164 drafts."""
import ast
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent


def read(pr):
    return ROOT/f"sources/{pr}/verify.py"


def literals(pr,names):
    return {x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(read(pr).read_text()).body
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
            and x.targets[0].id in names}


def order(x,m):
    y,k=x%m,1
    while y!=1:
        y,k=y*x%m,k+1
    return k


def energy(r,j,p):
    n=3**j
    h=order(9,p)
    d=lcm(n,order(pow(5,18,p),p))
    H=Counter()
    for v in range(d):
        a=((pow(5,3+18*v,27*n)-r)//27)*pow(8,-1,n)%n
        y=pow(5,3+18*v,p)
        for i in range(h):
            H[a,(pow(9,i,p)+y)%p]+=1
    # Expand the product of the two primitive Ramanujan kernels
    # as four sums of squared histogram counts.
    def sumsq(f):
        tab=Counter()
        for (a,b),v in H.items():
            tab[f(a,b)]+=v
        return sum(v*v for v in tab.values())
    k=n*p*sumsq(lambda a,b:(a,b))-n*sumsq(lambda a,b:a)
    k-=n//3*p*sumsq(lambda a,b:(a%(n//3),b))
    k+=n//3*sumsq(lambda a,b:a%(n//3))
    assert max(H.values())*n*h<=d*h
    return Fraction(9*k,n*n*p*p*(d*h)**2)


for r in (71,179):
    assert [energy(r,j,p) for j,p in ((1,163),(2,163),(2,811))]==[
        Fraction(82,3208329),0,Fraction(406,17958277125)]
    for j in range(1,6):
        n=3**j
        values={((pow(5,3+18*v,27*n)-r)//27)*pow(8,-1,n)%n for v in range(n)}
        assert len(values)==n
print("alternative joint primitive energies; address permutation through depth five")

data=run_path(str(read(1779)))
E,S=data["E"],data["S"]
rows=data["rows"]
off={j for j,_,_ in rows}-{8,38}
assert off=={1,3,4,5,6,7,9,10,13,14,15,16}
assert sum(j not in (8,38) for j,_,_ in rows)==19
M=prod(m for _,m,_ in rows)


def pair_pow(e,q):
    a,b=1,0
    for bit in bin(e)[2:]:
        a,b=(a*a+10*b*b)%q,2*a*b%q
        if bit=="1":
            a,b=(39480499*a+10*12484830*b)%q,(12484830*a+39480499*b)%q
    return a,b


def period_read(m,n):
    k=n//gcd(S,n)
    C=2*pair_pow(2*E*k,m)[0]%m

    def add(u,v):
        return ((u[0]+v[0])%m,(u[1]+v[1])%m)

    def mul(u,v):
        x,y=u
        z,w=v
        return (x*z-49284*y*w)%m,(x*w+y*z-356*y*w)%m

    def matrix(A,B):
        return tuple(add(mul(A[2*i],B[j]),mul(A[2*i+1],B[j+2]))
                     for i in range(2) for j in range(2))

    one,zero=(1,0),(0,0)
    point=(one,zero,zero,one)
    companion=((0,1),(-1,0),one,zero)
    for bit in bin(k)[2:]:
        point=matrix(point,point)
        if bit=="1":
            point=matrix(point,companion)
    a,b=add(add(point[0],point[3]),(-C,0))
    return (a*a-356*a*b+49284*b*b)%m


common=lcm(*(n for _,_,n in rows))
loss=[]
crt=0
for _,m,n in rows:
    assert pair_pow(n,m)==(1,0)
    a=period_read(m,n)
    assert gcd(a,m)==1 and a==data["response"]%m
    Q=M//m
    crt+=a*Q*pow(Q,-1,m)
    if gcd(period_read(m,common),m)>1:
        loss.append(m)
assert loss==[23131,11,23] and M.bit_length()==4990
assert sha256(str(crt%M).encode()).hexdigest()=="6e63e54731ab7f4234b21c15501719040ec37f90646d57ae298ed0471bd77638"
print("22 independently recomputed period residues; CRT match; LCM loses",loss,"other seeds",len(off))


def roots_square(a,p):
    a%=p
    if not a:
        return {0}
    if pow(a,(p-1)//2,p)!=1:
        return set()
    q,s=p-1,0
    while q%2==0:
        q,s=q//2,s+1
    z=next(g for g in range(2,p) if pow(g,(p-1)//2,p)==p-1)
    c,t,x=pow(z,q,p),pow(a,q,p),pow(a,(q+1)//2,p)
    while t!=1:
        i=next(i for i in range(1,s) if pow(t,2**i,p)==1)
        b=pow(c,2**(s-i-1),p)
        x,t,c,s=x*b%p,t*b*b%p,b*b%p,i
    assert x*x%p==a
    return {x,p-x}


src=literals(1780,{"F","I","PS","labels","roots","fac"})
F,I,PS,labels,fac=(src[k] for k in ("F","I","PS","labels","fac"))
b,c,T=3**46189,3**11305,3**34884
h=185**2
R=((b*b+c*c)//306)**2+((b*b-c*c)//208)**2
N1=((13*(T+1))**2+(4*(T-1))**2)//(104**2+26**2)
N2=((13*(T-1))**2+(4*(T+1))**2)//(32**2+8**2)
C1,C2=N1//PS[-1],N2//prod(PS[:-1])
P,C=prod(PS),C1*C2
assert gcd(C1,C2)==1 and C*P==N1*N2
us=[1]
for p in PS:
    us += [v*p for v in us]
factors=[p for p,k in fac]


def order_divisor(a,p):
    t=p-1
    for q in factors:
        while t%q==0 and pow(a,t//q,p)==1:
            t//=q
    return (p-1)//t


def hits(D,p,k):
    U=(h*D+R*pow(D,-1,p**k))*pow(2,-1,p**k)%p**k
    return tuple((U*U-pow(3,e,p**k))%p**k for e in labels)


roots=[]
for j,p in enumerate(F,1):
    e=labels[next(i-1 for i in range(1,8) if (i&j).bit_count()%2)]
    B=(2*h*R-4*pow(3,e,p))%p
    physical=set()
    for v in roots_square(B*B-4*h*h*R*R,p):
        physical |= roots_square((-B+v)*pow(2*h*h,-1,p),p)
    assert tuple(sorted(physical))==src["roots"][j-1]
    for D in physical:
        ys=hits(D,p,1)
        assert [i for i,x in enumerate(ys,1) if not x]==[i for i in range(1,8) if (i&j).bit_count()%2]
        # The required-hit derivatives can each forbid at most one lift digit.
        for i,y in enumerate(ys):
            if not y:
                assert (hits(D+p,p,2)[i]-hits(D,p,2)[i])%p**2!=0
        assert any(all(hits(D+t*p,p,2)) for t in range(5))
    roots.append(physical)

char=lambda x,p: 1 if pow(x,(p-1)//2,p)==1 else -1
assert [(char(v,73),char(v,29)) for v in (C1,C2)]==[(-1,1),(1,-1)]
assert all(char(u,73)*char(u,29)==1 for u in us)
assert {char(d,73) for d in roots[0]}=={1} and {char(d,29) for d in roots[2]}=={-1}

divs=[1]
for p,k in fac:
    divs=[d*p**i for d in divs for i in range(k+1)]
G=lcm(*(p-1 for p in F))
assert max(divs)==G and len(divs)==43008
good=set()
for u in us:
    local=[{order_divisor(u*C*pow(d,-1,p)%p,p) for d in rr} for p,rr in zip(F,roots)]
    good.update(k for k in divs if all(any(t%gcd(k,p-1)==0 for t in v) for p,v in zip(F,local)))
assert sorted(good)==[1,3,7,9,11,13,17,19,57,77,79,119,133,187,209,237,711,1309]
print("quartic roots by reducing to two square roots; order-based power profiles",len(good),len(divs))


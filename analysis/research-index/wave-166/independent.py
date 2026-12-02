"""Independent finite checks for the three priority Wave 166 theorems."""
from fractions import Fraction
from itertools import combinations,product
from math import gcd,isqrt,lcm,prod
from pathlib import Path
from runpy import run_path
ROOT=Path(__file__).resolve().parent
def get(pr):
    return run_path(str(ROOT/f"sources/{pr}/verify.py"))

x=get(1788)
P,C=x["P"],x["C"]
f=x["F"]
groups={p:{a*pow(b,-1,p)%p for a,b in product(rr,repeat=2)}
        for p,rr in zip(f,x["rows"])}
moduli=(96,73,29,956353,5301533)
M=prod(moduli)
components=[(M//p)*pow(M//p,-1,p) for p in moduli]
known=[{1,37*pow(49,-1,96)%96,49*pow(37,-1,96)%96}]+[groups[p] for p in moduli[1:]]
Q={sum(a*b for a,b in zip(r,components))%M for r in product(*known)}
assert len(Q)==3888 and gcd(M,C)==1
alphas={Fraction(prod(p for p,e in zip(x["P0"],z) if e==1),
                prod(p for p,e in zip(x["P0"],z) if e==-1))
        for z in product((-1,0,1),repeat=4)}
counts=[0]*4
big=[0]*4
for a in alphas:
    n,d=a.numerator,a.denominator
    scale=n*pow(d,-1,M)%M
    primes=(1181,5501,53)
    remainders=[(p,d*pow(n,-1,p)%p) for p in primes]
    for r in Q:
        k0=scale*r%M
        if k0>1 and gcd(k0,P)==1:
            counts[0]+=1
            for i,(p,b) in enumerate(remainders,1):
                if k0*b%p not in groups[p]: break
                counts[i]+=1
        cap=x["hi"]*n//(x["lo"]*d)
        if cap>M:
            assert a==P
            for k in range(k0+M,cap+1,M):
                if gcd(k,P)!=1: continue
                big[0]+=1
                for i,(p,b) in enumerate(remainders,1):
                    if k*b%p not in groups[p]: break
                    big[i]+=1
assert counts==[313638,1627,4,0] and big==[67839,321,0,0]
E=x["E"]
assert x["decode"](E)==1 and x["decode"](353*E)==353
assert Fraction(C,E)==Fraction(353*C,353*E)
assert x["certificate"](E)[0]==x["certificate"](353*E)[0]=="not a divisor"
print("idempotent CRT antichain",counts,big)

def divisors(n):
    q=2
    while q*q<=n:
        if n%q==0:
            v=0
            while n%q==0:
                n//=q
                v+=1
            yield q,v
        q+=1
    if n>1:
        yield n,1


for r in (71,179):
    H=9
    j=1 if r==71 else 2
    A,B=(2*H,2*H) if r==71 else (4*H,8*H)
    s=H*H+(5**8 if r==71 else 1)
    t=s+A*A+B*B
    C,D=H-j,H+j
    k=next(k for k in range(27,27*lcm(2,C*D)+1,27)
           if k%2==(r==71) and k%(C*D)==1)
    a=k*k+H*H+j*j
    for M in (216*7,216*11,216*19*23):
        y=a+(-2*a)%M
        pp,nn=s+a*a+B*B,s+y*y+B*B
        assert pp!=nn and pp%M==nn%M and pp%216==r
        assert all(p%4!=3 for v in (pp-s,pp-t,nn-s) for p,_ in divisors(v))
        f,g=y-A,y+A
        assert f*g==nn-t and gcd(f,g)==1
        w=[{p for p,e in divisors(v) if p%4==3 and e%2} for v in (f,g)]
        assert all(w) and not (w[0]&w[1]) and all(M%p for p in w[0]|w[1])
        if M==216*7:
            print("slice",r,"literal hidden primes",list(map(sorted,w)))

def leg(a,p):
    r=pow(a,(p-1)//2,p)
    return -1 if r==p-1 else r
k16={1:1,7:-1,9:-1,15:1}
ncheck=0
for p in range(3,600,2):
    if any(p%d==0 for d in range(2,isqrt(p)+1)) or leg(2,p)!=1:
        continue
    for u in (a for a in range(1,p) if a*a%p==2):
        chi=k16[p%16]
        assert leg(2-u,p)==chi
        t=(1-u)%p
        assert (1-t*t+2*t)%p==0 and (leg(1+t,p),leg(1-t,p))==(chi,chi*leg(-t,p))
        t=(u-1)%p
        assert (1-t*t-2*t)%p==0 and (leg(1+t,p),leg(1-t,p))==(chi*leg(t,p),chi)
        ncheck+=1
assert all((m*m*(n*n)*(m**4-16*n**4))%8==1
           for m in range(1,16,2) for n in range(1,16,2))
print("coupled Frobenius character controls",ncheck)


# python3 -I -B -S code/triple_hits.py
"""Three generators, rank by translations, simultaneous arithmetic rank loss."""
from collections import Counter
from math import prod,gcd,lcm,isqrt
from itertools import product
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from hankel_box import det
rng=Random(739);Q=Counter()
def crt(r):
    m=prod(r)
    return sum(x*(m//p)*pow(m//p,-1,p) for p,x in r.items())%m
def matrix(A,B,C,L,R):
    # Full rank certificate and a choice of unmodified rows.
    p=1000003
    box=list(product(range(2*R),repeat=3));rng.shuffle(box)
    W=[(i,k-i) for k in range(L+1) for i in range(k+1)]
    M={};rows=[]
    for i,j,k in box:
        x,y=[a**i*b**j*c**k for a,b,c in zip(A,B,C)]
        t=[pow(x,r,p)*pow(y,s,p)%p for r,s in W]
        for l,z in M.items():
            if t[l]:
                t=[(a-t[l]*b)%p for a,b in zip(t,z)]
        if any(t):
            l=next(i for i,v in enumerate(t) if v)
            M[l]=[a*pow(t[l],-1,p)%p for a in t]
            rows.append([x**r*y**s for r,s in W])
            if len(rows)==len(W):return rows
    raise ArithmeticError()
def cardinalities(A,B,C,R,L):
    res=set()
    for i,j,k in product(range(R),repeat=3):
        res.add(tuple(a**i*b**j*c**k for a,b,c in zip(A,B,C)))
    if len(res)<=2*L*L:return False
    for i,j in product(range(-L,L+1),repeat=2):
        if gcd(i,j)!=1:continue
        if R*max(abs(i),abs(j))>L:continue # A is non-torsion along every character
        s=set()
        for a,b in res:
            x,y=a**max(i,0)*b**max(j,0),a**max(-i,0)*b**max(-j,0)
            g=gcd(x,y);s.add((x//g,y//g))
            if len(s)*max(abs(i),abs(j))>L:break
        else:return False
    return True
def triple():
    cases=0
    for L,R in [(3,3),(4,4),(5,4),(6,5)]:
        for primes in [(7,11),(11,19),(7,11,19),(7,19,31)]:
            if max(lcm(*fk.periods(p)) for p in primes)>=(L+1)*(L+2)//2:continue
            for z in range(2):
                # z=0 is the true pair; z=1 lifts one generator at each prime to p^2.
                U={p:p**(1+z) for p in primes}
                A=(9,25) if not z else tuple(crt({m:pow(b,p,m) for p,m in U.items()}) for b in (9,25))
                pts=[]
                for _ in range(2):
                    n={p:rng.randrange(lcm(*fk.periods(p))) for p in primes}
                    pt=tuple(crt({m:pow(b,n[p],m) for p,m in U.items()})+rng.randrange(1,4)*prod(U.values()) for b in A)
                    pts.append(pt)
                if not cardinalities(A,*pts,R,L):continue
                H=matrix(A,*pts,L,R);k=len(H)
                d0=prod(m**(k-lcm(*fk.periods(p))) for p,m in U.items())
                # Exact rank and exact congruences on the same square.
                for p,m in U.items():
                    assert len(set(tuple(x%m for x in row) for row in H))<=lcm(*fk.periods(p))
                assert gcd(d0,1000003)==1
                Q['rank']+=1;Q['local']+=len(primes);Q['square']+=z
                if L<=4:
                    e=abs(det(H))
                    assert e>0 and e%d0==0
                    assert e*e<=k**k*(prod(max(B) for B in [A]+pts))**(4*R*L*k)
                    Q['det']+=1
                cases+=1
    assert cases>=12
def deficient(n,m,f,r):
    return len({(i+n*j+m*k)%f for i,j,k in product(range(r),repeat=3)})!=r**3
def counting():
    for d in [9,15,25,27,45,75,81,125,135,225,405,625,729]:
        S=rng.sample(range(d),min(90,d))
        for f in divisors(d):
            if f<=2:continue
            for r in (2,3):
                if r>=f:continue
                num=sum(deficient(n,m,f,r) for n,m in product(S,repeat=2))
                assert num*f<=16*d*len(divisors(f))*r**3*len(S)
                assert sum(gcd(i,f) for i in range(1,r))<=r*len(divisors(f))
                Q['counts']+=1
                Q['proper']+=0<num<len(S)**2
    for f in (3**10,5**7,3**7*5**3):
        # Include nontrivial bounds and a genuine injection with a nonsmooth pair of labels.
        for r in (2,3,4):
            assert r**3<f and not deficient(r,r*r,f,r)
            upper=sum(2*gcd(b,f)*(2*r-1)**2 for b in range(1,r))*2
            assert upper<=16*len(divisors(f))*r**3<f
            Q['large_counts']+=1
    for _ in range(200):
        r=rng.randrange(2,9);R=rng.randrange(4*r,9*r)
        # Free part times a torsion group. Equality with r^3 at low scale.
        n=rng.randrange(2*r,9*r)
        pts=[(1,0),(rng.randrange(-n,n),1),(rng.randrange(-n,n),r)]
        def calc(L):
            return len({(i+j*pts[1][0]+k*pts[2][0],(j+r*k)%n) for i,j,k in product(range(L),repeat=3)})
        if calc(r)!=r**3:continue
        assert calc(R)*8>=R*r*r
        Q['growth']+=1
def orders():
    # Real arithmetic check of the union over low-order characters.
    for D in (25,50,100,250,500,1000,5000):
        pset=[(p,lcm(*fk.periods(p))) for p in fk.inert_primes(5,40000)]
        pset=[(p,d) for p,d in pset if D<2*d<=2*D and set(fk.factorize(d))<={3,5}]
        for v in product(range(-4,5),repeat=2):
            if gcd(*v)!=1:continue
            a,b=[9**max(i,0)*25**max(j,0) for i,j in (v,(-v[0],-v[1]))]
            H=Counter()
            for p,d in pset:
                f=fk.order(a*pow(b,-1,p)%p,p)
                assert d%f==0
                e=gcd(9**d-1,25**d-1);z=1
                while e%p==0:e//=p;z*=p
                H[f]+=0
                H[f]=(H[f] or 1)*z
            for f,y in H.items():
                assert (a**f-b**f)%y==0
                Q['orders']+=1
if __name__=='__main__':
    triple();counting();orders()
    print(dict(Q))

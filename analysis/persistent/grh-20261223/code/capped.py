"""From here: python3 -I -B -S code/capped.py"""
from collections import defaultdict,Counter
from itertools import product,combinations
from functools import lru_cache
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import fk,ds,price,invI
panels={3:[7,19],5:[11,31],7:[43,71,127,211,631,883]}
ct=Counter()

def solve(A,b):
    R=[list(row)+[x] for row,x in zip(A,b)]
    for i in range(len(R)):
        assert R[i][i]>0
        R[i]=[v/R[i][i] for v in R[i]]
        for j in range(len(R)):
            if i!=j:R[j]=[v-R[j][i]*w for v,w in zip(R[j],R[i])]
    return [row[-1] for row in R]

@lru_cache(None)
def kernel(r,s):
    d=gcd(r,s)
    assert sum(price(e) for e in ds(d))==d*invI(d)
    return F(d)*invI(d)

def witness(bounds):
    # Active-set search.  A row is the indicator of e|r in the j(e) metric.
    for i in range(len(bounds)+1):
        for R in combinations(sorted(bounds),i):
            w=solve([[kernel(r,s) for s in R] for r in R],[bounds[r] for r in R])
            ct['faces']+=1
            if any(x<0 for x in w):continue
            z=defaultdict(F)
            for r,t in zip(R,w):
                for e in ds(r):z[e]+=t
            if not all(sum(z[e]*price(e) for e in ds(r))>=x for r,x in bounds.items()):continue
            b=sum(price(e)*v*v for e,v in z.items())
            assert b==sum(x*bounds[r] for r,x in zip(R,w))
            return z,b
    raise AssertionError('no active set')

@lru_cache(None)
def fibre(p,ij,u):
    h,g=fk.periods(p);D=lcm(h,g)
    assert 315%D==0
    q=fk.top_prime(p);r=D
    while r%q==0:r//=q
    assert all(u<q for u in fk.factorize(r))
    assert q in panels and p in panels[q] and D%q==0
    a,b=ij
    z=[0,1,(3**a+5**b)%p,(3**a*9**2+5**b*25)%p][u]
    points=fk.fibre(p,ij,z)
    assert all((3**a*pow(9,x,p)+5**b*pow(25,y,p))%p==z for x,y in points)
    G=set()
    for x,y in points:
        for l in range(x,D,h):
            for t in range(y,D,g):G.add((l,t))
    assert len(G)==len(points)*(D//h)*(D//g)
    return G,D,r,D//max(h,g),F(len(G),D)

def case(ij,kind,cut):
    P={(0,0):F(1)}
    d=1;N=K=total=F()
    for q,ps in panels.items():
        m={3:9,5:5,7:7}[q]
        u={p:fibre(p,ij,(kind+i*(kind//4))%4) for i,p in enumerate(ps)}
        sub=[p for i,p in enumerate(ps) if cut==0 or i%3!=cut-1]
        G=defaultdict(F);pairs=defaultdict(F);means=defaultdict(F);n=F()
        after={}
        for (a,b),prob in P.items():
            allhits=0;new=0;c=Counter()
            for i in range(m):
                for j in range(m):
                    x,y=a+i*d,b+j*d
                    if q==3:assert x<9 and y<9
                    Pset={p for p,(g,D,*_) in u.items() if (x%D,y%D) in g}
                    if Pset:allhits|=1<<(i*m+j)
                    if any(p in Pset for p in sub):new+=1
                    c.update(Pset)
            alpha=F(new,m*m);n+=prob*alpha**2
            for p in sub:
                t=F(c[p],m*m)
                G[p]+=prob*alpha*t
                means[p]+=prob*t
                for w in sub:pairs[p,w]+=prob*t*F(c[w],m*m)
            if q!=7:
                y0=F(allhits.bit_count(),m*m)
                for i,j in product(range(m),repeat=2):
                    bad=allhits>>(i*m+j)&1
                    if y0<=F(1,4):v=0 if bad else 1/(1-y0)
                    else:v=(4*y0-1)/(3*y0) if bad else F(4,3)
                    if v:after[a+i*d,b+j*d]=prob*v/(m*m)
        if q!=7:
            assert sum(after.values())==1
            P=after;d*=m
        ct['rounds']+=1
        k=F(4,3);N+=n*k
        bounds=defaultdict(F);coeff={}
        for p in sub:
            g,D,r,mu,b=u[p]
            a=F(1,D)/invI(r)
            assert G[p]<=means[p]<=a*b<=a*mu,(ij,kind,cut,p,G[p],means[p],a,b,mu)
            coeff[p]=(a,r,mu,b)
            bounds[r]=max(bounds[r],G[p]/(a*mu))
        for p,w in product(sub,repeat=2):
            a,r,mu,_=coeff[p]
            h,s,t,_=coeff[w]
            assert pairs[p,w]<=a*h*mu*t*kernel(r,s),(ij,kind,cut,p,w,pairs[p,w],a,h,mu,t,kernel(r,s),n)
            ct['pairs']+=1
        Z,b=witness(bounds)
        assert b<=n
        K+=k*b
        c=F()
        for p,(a,r,mu,h) in coeff.items():
            t=sum(min(F(1),Z[e]*price(e)) for e in ds(r))
            val=a*min(h,mu*t)
            assert G[p]<=val
            c+=val
            ct['capped']+=int(h<mu*t)
            ct['positive']+=int(G[p]>0)
        assert n<=sum(G.values())<=c
        total+=k*c
    assert K<=N<=total and (K==0)==(N==0)
    if N>=F(1,25):
        # After division by sqrt(N), the cap can be increased from 1/sqrt(N) to 5.
        assert 25*N>=1
        ct['large']+=1
    ct['histories']+=1

if __name__=='__main__':
    for ij,kind,cut in product(fk.CLASSES,range(16),range(4)):
        case(ij,kind,cut)
    assert ct['capped'] and ct['large']
    print(dict(ct))

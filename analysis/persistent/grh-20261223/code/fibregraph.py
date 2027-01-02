"""Here: python3 -I -B -S code/fibregraph.py | cmp - code/receipts/fibregraph.txt
Two input digits at 3, one at 5, with arbitrary cross-block dependence.
"""
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
from math import gcd
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import fk,params
# Integer rewards for x=a/24, w=2, sigma=1/2. Common factor 4*24^2/kappa.
actions=[(1,1,0),(6,5,4),(4,3,6)]
def reward(a,h):
    z=2*a
    return 2*(z*z if z<=24 else 48*z-24**2)-max(0,h-z)**2
def worst(v,n):
    # Arbitrary density <=r on n equiprobable pairs. Denominator 15*n.
    z=sorted(v,reverse=True)
    for r,s,h in actions:
        k,j=divmod(s*n,r)
        yield h,(15//s)*(sum(z[:k])*r+(z[k]*j if j else 0))
def rnd(rng):
    # (last round, depth at 3, depth at 5, local or graph, weight in /24)
    rows=[(3,0,0,0,rng.randrange(6)),(5,1,0,1,rng.randrange(1,8)),
          (5,2,0,0,rng.randrange(1,8)),(7,1,1,1,rng.randrange(1,10)),
          (7,2,1,1,rng.randrange(1,10)),(7,2,1,0,rng.randrange(1,10)),
          (7,0,1,1,rng.randrange(1,10)),(7,1,0,0,rng.randrange(1,10))]
    def sample(q,a,b,g,w):
        m=3**a;n=5**b
        if g:
            f=[(rng.randrange(m),rng.randrange(n)) for _ in range(m*n)]
            return lambda x,u:(f[x%m*n+(u%n)][0],f[x%m*n+(u%n)][1])
        # Either coordinate can be the output of the local rule.
        def rule(k):
            d=rng.randrange(k);t=rng.randrange(k)
            if rng.randrange(2):return lambda x,y:(y-d*x-t)%k==0
            return lambda x,y:(x-d*y-t)%k==0
        return rule(m),rule(n)
    f=[sample(*v) for v in rows]
    sets=range(1<<len(rows))
    scale=15*5**2
    def last(S):
        return max(reward(sum(w for i,(t,a,b,g,w) in enumerate(rows) if t==7 and S>>i&1),h)
                   for r,s,h in actions)
    V={S:last(S) for S in sets}
    def nested(p,V,scale):
        m=9 if p==3 else 5
        masks=[]
        for z in range(m):
            mask=sum(1<<i for i,(q,a,b,g,w) in enumerate(rows) if q>p and z%(3**a if p==3 else 5**b)==0)
            masks.append(mask)
        def one(S):
            x=sum(w for i,(q,*_,w) in enumerate(rows) if q==p and S>>i&1)
            t=[V[S&d] for d in masks]
            low=min(t)
            # One layer of the nested recursion, scale by 15*p^(2a).
            return max(15*m*m*(reward(x,h)*scale+low)+(15//s)*m*r*(sum(t)-m*low) for r,s,h in actions)
        return {S:one(S) for S in sets}
    W=nested(5,V,1)
    bound=nested(3,W,scale)[255]
    real=[];cnt=0
    for x in range(9):
        for y in range(9):
            Z=[];xx=[];why=[]
            for u in range(5):
                graph=[f[i](x,u) if g else None for i,(q,a,b,g,w) in enumerate(rows)]
                S=sum(1<<i for i,(q,a,b,g,w) in enumerate(rows) if q>3 and
                      ((y%(3**a)==graph[i][0]) if g else f[i][0](x,y)))
                xx.append(sum(w for i,(q,a,b,g,w) in enumerate(rows) if q==5 and S>>i&1))
                why.append(W[S])
                for v in range(5):
                    Z.append(V[sum(1<<i for i,(q,a,b,g,w) in enumerate(rows) if q>5 and S>>i&1 and
                             ((v%(5**b)==graph[i][1]) if g else f[i][1](u,v)))])
            assert len(set(xx))==1
            high=max(val+scale*reward(xx[0],h) for h,val in worst(Z,25))
            assert 5*high<=sum(why)
            cnt+=5*high<sum(why)
            real.append(high)
    true=max(v+15*81*scale*reward(rows[0][-1],h) for h,v in worst(real,81))
    assert true<=bound
    return cnt,true<bound
def real():
    # Compare (657) with direct sums of the low-fibre counts, both axes.
    tot=Counter()
    for p in fk.inert_primes(7,1200):
        _,q,h,g,n,D,u,v,r=params(p)
        if r>100:continue
        Q=D//r
        tot['p']+=1
        for c in range(4):
            two=[Counter() for _ in range(2)];whole=Counter()
            A=pow(3,c//2,p);B=pow(5,c%2,p)
            X=[A*pow(9,i,p)%p for i in range(h)]
            Y=[B*pow(25,j,p)%p for j in range(g)]
            for i,a in enumerate(X):
                for j,b in enumerate(Y):
                    z=(a+b)%p
                    two[0][i%u,z]+=1;two[1][j%v,z]+=1
                    whole[i%u,j%v,z]+=1
            for (i,j,z),m in whole.items():
                assert m<=h//u*g//v//Q
            for t,(l,k,H) in enumerate(((u,v,g),(v,u,h))):
                out=Counter()
                for (i,j,z),m in whole.items():
                    out[(i,j)[t],z]+=m*(r//k)
                for (i,z),m in two[t].items():
                    assert out[i,z]*Q*u*v*n==h*g*l*m
                    assert l*m<=n*(D//H)
                    tot['row']+=1;tot['unit']+=l*m<=n
                    if z:tot['strict']+=l*m<n*(D//H)
    print('inert labels, occupied rows, at most 1, strict nonzero',*(tot[i] for i in ['p','row','unit','strict']))
def main():
    rng=Random(251227)
    z=[rnd(rng) for _ in range(96)]
    print('mixed tables, middle states, strict middle and strict root',len(z),81*len(z),sum(x for x,y in z),sum(y for x,y in z))
    real()
if __name__=='__main__':main()

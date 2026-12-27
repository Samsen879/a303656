"""Here: python3 -I -B -S code/rowmix.py | cmp - code/receipts/rowmix.txt
Extra small cuts: python3 -I -B -S code/rowmix.py test
"""
from fractions import Fraction as F
from collections import deque,Counter,defaultdict
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod,ceil
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import params,fk
from moments import divisors
@lru_cache(None)
def proj(r):
    units=[i for i in range(r) if gcd(i,r)==1]
    A=[(x,y) for x in range(r) for y in range(r) if gcd(x,y,r)==1 and
       min((i*x%r,i*y%r) for i in units)==(x,y)]
    assert len(A)*len(units)==sum(gcd(x,y,r)==1 for x in range(r) for y in range(r))
    assert len(A)*prod(fk.factorize(r))==r*prod(p+1 for p in fk.factorize(r))
    return [[(x*u+y*v)%r+i*r for i,(u,v) in enumerate(A)] for x in range(r) for y in range(r)]
def runflow(P,S,a,b):
    # S has positive integer weight at every index, b times the demand,
    # each right node has capacity a. Return a deficient set or None.
    m=len(S);n=1+max(max(P[i]) for i in S)
    adj=[[] for _ in range(m+n+2)];t=m+n+1
    def edge(i,j,c):
        adj[i].append([j,len(adj[j]),c]);adj[j].append([i,len(adj[i])-1,0])
    tot=sum(S.values())*b
    labels=list(S)
    for i,k in enumerate(labels,1):
        edge(0,i,b*S[k])
        for j in P[k]:edge(i,j+m+1,tot+1)
    for j in range(n):edge(m+1+j,t,a)
    def step(i,c):
        if i==t:return c
        while at[i]<len(adj[i]):
            e=adj[i][at[i]];j,k,h=e
            if h and d[j]==d[i]+1:
                w=step(j,min(h,c))
                if w:e[2]-=w;adj[j][k][2]+=w;return w
            at[i]+=1
        return 0
    left=tot
    while left:
        d=[-1]*(t+1);d[0]=0;q=deque([0])
        while q:
            i=q.popleft()
            for j,_,z in adj[i]:
                if z and d[j]<0:d[j]=d[i]+1;q.append(j)
        if d[t]<0:
            A=[x for i,x in enumerate(labels,1) if d[i]>=0]
            assert sum(b*S[x] for x in A)-a*len({i for x in A for i in P[x]})==left
            return A
        at=[0]*(t+1)
        while left:
            v=step(0,left)
            if not v:break
            left-=v
    # Direct independent conservation checks on the flow.
    for i,k in enumerate(labels,1):
        assert sum(adj[j][l][2] for j,l,h in adj[i] if j)>0
        assert sum(adj[j][l][2] for j,l,h in adj[i] if j)==S[k]*b
    for i in range(m+1,t):
        assert sum(h for j,l,h in adj[i] if j<t)<=a
    return None
def exact(r,S):
    P=proj(r);t=len(P[0])
    def charge(h):
        return F(sum(S[i] for i in h),len({j for i in h for j in P[i]}))
    val=max(charge(S),F(max(S.values()),t));n=0
    while True:
        n+=1
        A=runflow(P,S,val.numerator,val.denominator)
        if A is None:return val*t,n
        w=charge(A)
        assert w>val
        val=w
def weights(r):
    def w(e):
        b=F(1,e)
        for p,k in fk.factorize(r).items():
            b*=F(p-int(not e%p and e%(p**k)!=0),p+1)
        return b
    out={d:w(d) for d in divisors(r)}
    assert sum(out.values())==1
    return out
def test():
    from random import Random
    rng=Random(655)
    z=0
    for r in (3,5,7,9,15,21,25,27,35,45,49,63,75):
        P=proj(r);w=weights(r);s=len(P[0])
        for i,row in enumerate(P):
            g=gcd(*divmod(i,r),r)
            t=sum(a*e*e for e,a in w.items() if g%e==0)
            assert t*s==r*sum(x==y for x,y in zip(P[0],row))
            z+=1
    print('collision tests',z)
    cuts=0
    for r in (3,5,9):
        for n in range(1,10):
            for _ in range(12):
                S={i:rng.randint(1,17) for i in rng.sample(range(r*r),n)}
                v,_=exact(r,S);P=proj(r)
                for a in range(1,2**n):
                    h=[x for i,x in enumerate(S) if a>>i&1]
                    g=F(len(P[0])*sum(S[i] for i in h),len({j for i in h for j in P[i]}))
                    assert v>=g
                    if a==1:u=g
                    u=max(g,u)
                    cuts+=1
                assert u==v
    print('direct cuts',cuts)
def inst(p,c):
    _,q,h,g,n,D,u,v,r=params(p)
    L=D//r
    # Each exponent pair counted once in the full D^2, not h*g.
    A=[3**(c//2)*pow(9,x,p)%p for x in range(D)]
    B=[5**(c%2)*pow(25,y,p)%p for y in range(D)]
    jobs=defaultdict(Counter)
    for x,a in enumerate(A):
        for y,b in enumerate(B):
            z=(a+b)%p
            if z:jobs[z][x%r*r+y%r]+=1
    # Test every nonzero target having at least one hit.
    P=proj(r);t=len(P[0]);w=weights(r)
    cnt=steps=0;hp=hm=val=w1=w2=F(0)
    for z,S in jobs.items():
        assert max(S.values())<=L
        loads=Counter();xs=Counter();ys=Counter()
        for i,z0 in S.items():
            x,y=divmod(i,r);xs[x]+=z0;ys[y]+=z0
            for j in P[i]:loads[j]+=z0
        w1=max(w1,F(max(xs.values()),L));w2=max(w2,F(max(ys.values()),L))
        h1=h2=F()
        for i in S:
            h1=max(h1,F(sum(loads[j] for j in P[i]),t*L))
            h2=max(h2,F(t,L)/sum(F(1,loads[j]) for j in P[i]))
        v0,n0=exact(r,S);v0/=L
        assert v0<=h2<=h1
        hp=max(hp,h1);hm=max(hm,h2)
        cnt+=1;steps+=n0;val=max(val,v0)
    assert w1<=F(D,g) and w2<=F(D,h)
    return cnt,steps,w1,w2,hp,hm,val
def main():
    print('p parity targets flows, two fixed, collision, harmonic and exact x1e6 ceil')
    tot=Counter()
    for p in (31,43,71,103,127,151,191,211,307,431,547):
        for c in (range(4) if p<=127 else [2]):
            n,k,*v=inst(p,c)
            print(p,c,n,k,*(ceil(t*10**6) for t in v))
            tot['panels']+=1;tot['targets']+=n;tot['flows']+=k
            tot['unit']+=v[-1]<=1;tot['strict']+=v[-1]<v[-2]
            tot['both']+=v[-1]<min(v[0:2])
    print('totals',*sorted(tot.items()))
if __name__=='__main__':
    if len(sys.argv)>1:test()
    else:main()

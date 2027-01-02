"""Here: python3 -I -B -S code/zeromask.py 5 2"""
from collections import Counter,defaultdict
from bisect import bisect_left
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import selector as sc
import raycap
import toptilt
S=1<<150
def cut_min(distribution,t):
    # Fixed numerator mass, lowest prices first.
    val=0
    for x,n in sorted(distribution.items()):
        m=min(t,n)
        t-=m
        val+=m*x
        if not t:break
    assert t==0
    return val

def corners(D):
    z=J=0
    yield z,J
    for h,n in sorted(D.items()):
        z+=n
        J+=n*h
        yield z,J

def upper(dist,q):
    # Keys are (eligible, future upper endpoint). For both branches the
    # threshold mass is integral after multiplying all counts by m.
    m=4 if q<=31 else 2
    N=sum(dist.values())
    T=m*N
    M=m*sum(h*n for (e,h),n in dist.items())
    G=[Counter(),Counter()]
    for (e,h),n in dist.items():G[e][h]+=m*n
    e=sum(G[1].values())
    def value(z,j,a):
        assert 0<=z<=e and N<=a<=T
        # ((m*m*S*z*z)/(4*(m-1)*T*T)+(m*M*a-T*j)/((m-1)*T*a))
        # in units 1/S.
        den=4*(m-1)*T*T*a
        return (m*m*S*z*z*a+4*T*(m*M*a-T*j)+den-1)//den
    if not e or not M:
        if not e:return value(0,cut_min(G[0],N),N)
        return value(e,0,T)
    L=list(corners(G[0]));R=list(corners(G[1]))
    best=0
    for b,j in L:
        if 0<=N-b<=e:
            best=max(best,value(N-b,j+cut_min(G[1],N-b),N))
        for z,k in R:
            if z+b>=N:best=max(best,value(z,j+k,z+b))
    for z,k in R:
        if 0<=N-z<=T-e:
            best=max(best,value(z,k+cut_min(G[0],N-z),N))
    return best

class Curve:
    def __init__(self,D):
        self.rows=[(0,0)]
        self.price=[]
        a=j=0
        for h,n in sorted(D.items()):
            a+=n
            j+=n*h
            self.rows.append((a,j))
            self.price.append(h)
        self.total=a
    def cost(self,a):
        assert 0<=a<=self.total
        if not a:return 0
        i=bisect_left(self.rows,(a,))-1
        b,j=self.rows[i]
        return j+(a-b)*self.price[i]
    def average(self,z,k,N):
        # At fixed eligible mass z, minimize the combined mean.
        mmin=max(0,N-z)
        assert mmin<=self.total
        lo=0;hi=len(self.price)
        while lo<hi:
            m=(lo+hi)//2
            b,j=self.rows[m]
            if self.price[m]*(z+b)<k+j:lo=m+1
            else:hi=m
        b,j=self.rows[lo]
        if b<mmin:return mmin,self.cost(mmin)
        return b,j

def optimized(dist,q):
    m=4 if q<=31 else 2
    N=sum(dist.values())
    T=m*N
    M=m*sum(h*n for (e,h),n in dist.items())
    G=[Counter(),Counter()]
    for (e,h),n in dist.items():G[e][h]+=m*n
    E=sum(G[1].values())
    def value(z,j,a):
        den=4*(m-1)*T*T*a
        return (m*m*S*z*z*a+4*T*(m*M*a-T*j)+den-1)//den
    if not E:return value(0,cut_min(G[0],N),N)
    if not M:return value(E,0,T)
    L=Curve(G[0]);R=Curve(G[1])
    best=0
    for b,j in L.rows:
        if 0<=N-b<=E:
            best=max(best,value(N-b,j+R.cost(N-b),N))
    for z,k in R.rows:
        if z+L.total>=N:
            b,j=L.average(z,k,N)
            best=max(best,value(z,k+j,z+b))
    return best

def quantile(dist,q):
    # On the weaker Gram model, take one common continuation threshold.
    m=4 if q<=31 else 2
    N=sum(dist.values())
    T=m*N
    M=m*sum(h*n for (e,h),n in dist.items())
    D=Counter()
    A=Counter()
    for (e,h),n in dist.items():
        D[h]+=m*n
        if e:A[h]+=m*n
    n=J=0
    for b,w in sorted(D.items()):
        take=min(w,N-n)
        n+=take;J+=b*take
        if n==N:break
    a=u=z=0
    for h,k in sorted(A.items()):
        a+=k
        u+=max(0,h-b)*k
        z=max(z,m*m*S*a*a-4*T*u)
    den=4*(m-1)*T*T
    return (4*m*T*(M-J)+z+den-1)//den

def free(dist,q):
    # Round down for a rigorous comparison. This relaxed value dominates
    # the coupled optimum before rounding.
    m=4 if q<=31 else 2
    N=sum(dist.values())
    T=m*N
    M=m*sum(h*n for (e,h),n in dist.items())
    D=Counter()
    for (e,h),n in dist.items():D[h]+=m*n
    z=m*sum(n for (e,h),n in dist.items() if e)
    return (m*m*S*z*z+4*m*T*(M-cut_min(D,N)))//(4*(m-1)*T*T)

@lru_cache(None)
def line(p,q,m):
    # Project the actual line onto each power as in RAYCAP (263).
    if m==1:return (0,0)
    if m==q:return raycap.cylinder(p,q,m)
    a,b=line(p,q,m//q)
    assert a==1 or b==1
    D=raycap.D(p)
    lift=((1,b+j*m//q) if a==1 else (a+j*m//q,1) for j in range(q))
    result,=[(x,y) for x,y in lift if pow(9,x*(D//m),p)==pow(25,y*(D//m),p)]
    return result

def signatures(ps,q):
    b=max(raycap.h(p,q) for p in ps)
    def layer(g):
        t=b//g
        counts=defaultdict(int)
        for i,p in enumerate(ps):
            if sc.params(p)[1]<q:continue
            m=raycap.h(p,q)
            k=m//gcd(m,g)
            counts[(k,*line(p,q,k))]|=1<<i
        counts[1,0,0]|=0
        size={v:(t+t//q if v[0]==1 else t//v[0]) for v in counts}
        for h,x,y in sorted(counts):
            if h==1:continue
            k=h//q
            while (k,x%k,y%k) not in counts:k//=q
            parent=(k,x%k,y%k)
            size[parent]-=t//h
            counts[h,x,y]|=counts[parent]
        for a,k in size.items():
            assert k>=0
            if k:yield counts[a],k*(t-t//q)
    out=Counter()
    g=1
    while g<=b:
        for mask,n in layer(g):out[mask]+=n
        g*=q
    assert sum(out.values())==b*b
    for i,p in enumerate(ps):
        if sc.params(p)[1]>=q:
            assert sum(n for mask,n in out.items() if mask>>i&1)==b*b//raycap.h(p,q)
    return out

def compute(ps, *, emit=False,limit=100000):
    primes=sorted(set().union(*(set(sc.fac(raycap.D(p))) for p in ps)))
    m=len(primes)
    dims=[signatures(ps,q) for q in primes]
    finals=[sum(1<<i for i,p in enumerate(ps) if sc.params(p)[1]==q) for q in primes]
    if emit: print('dimensions',list(zip(primes,(len(t) for t in dims))),flush=True)
    zero=(0,0)
    stats=Counter()
    @lru_cache(None)
    def dp(i,mask):
        if not mask:return zero
        assert i<m
        q=primes[i]
        stats[q]+=1
        if stats[q]>limit:raise OverflowError(('states',q,limit))
        j=finals[i]
        T=Counter()
        for tag,n in dims[i].items():
            h=mask&tag
            T[bool(h&j),h&~j]+=n
        A=Counter();B=Counter()
        for (e,sub),n in T.items():
            a,b=dp(i+1,sub)
            A[e,a]+=n
            B[e,b]+=n
        return upper(A,q),free(B,q)
    ans=dp(0,(1<<len(ps))-1)
    if emit: print('states',sorted(stats.items()),flush=True)
    dp.cache_clear()
    return ans

def select(last,c,region):
    groups=toptilt.rows()
    if region=='extra':
        table=Path('code/receipts/mask43.csv')
        assert last<=11 and sha256(table.read_bytes()).hexdigest()=='02e0472a17b961c886d0c7e8fea4e0cf9d3a1d9e8d3291b166cd0e1d53220dd0'
        print('extra SHA256',sha256(table.read_bytes()).hexdigest(),flush=True)
        data=(tuple(map(int,row.split(','))) for row in table.read_text().splitlines())
        take=[(p,q,h,g) for p,q,h,g in data if p>2**41 and q<=last]
    else:
        take=[(p,q,h,g) for q in groups if q<=last for p,h,g in groups[q]]
    assert all(sc.fk.is_inert(p) and sc.fk.is_prime(p) for p,q,h,g in take)
    ps=[p for p,q,h,g in take if sc.active(p,c)]
    assert all(sc.params(p)[1:4]==(q,h,g) for p,q,h,g in take)
    return tuple(ps)
def display(ps):
    a,b=compute(ps,emit=True)
    e=10**30
    print('upper and free lower x1e30', (a*e+S-1)//S,b*e//S,'saved down',(b-a)*e//S,'ratio e-12',(b-a)*10**12//max(b,1))
    print('PASS')

if __name__=='__main__':
    last,c=map(int,sys.argv[1:3])
    region='prefix' if len(sys.argv)==3 else sys.argv[3]
    assert region in ('prefix','extra')
    P=select(last,c,region)
    print(region,last,c,len(P),flush=True)
    display(P)

"""Here: python3 -I -B -S code/maskfast.py 7 2 prefix 1500000"""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import zeromask as z
from zeromask import sc,raycap,optimized,quantile,free,S

def subset(mask):
    while mask:
        v=mask&(-mask)
        yield v
        mask-=v

def index(d):
    weights=defaultdict(int)
    bits=defaultdict(int)
    tags=tuple(d.items())
    allbits=(1<<len(tags))-1
    total=sum(d.values())
    for i,(mask,n) in enumerate(tags):
        weights[n]|=1<<i
        for b in subset(mask):bits[b]|=1<<i
    @lru_cache(maxsize=10000)
    def value(r):
        if r==allbits:return total
        return sum(w*(r&m).bit_count() for w,m in weights.items())
    def segments(j,mask):
        child=mask&~j
        k=child.bit_count()
        if k>16:
            T=Counter()
            for a,n in tags:
                T[bool(a&j&mask),a&child]+=n
            return T
        last=0
        for b in subset(j&mask):last|=bits[b]
        T={}
        stack=[(child,allbits,0)]
        while stack:
            sub,m,h=stack.pop()
            if not sub:
                if m&last:T[True,h]=value(m&last)
                if m&~last:T[False,h]=value(m&~last)
            else:
                b=sub&(-sub)
                hit=bits[b]
                if m&hit:stack.append((sub-b,m&hit,h|b))
                if m&~hit:stack.append((sub-b,m&~hit,h))
        return T
    def terminal(mask):
        last=0
        for b in subset(mask):last|=bits[b]
        return value(last)
    return segments,terminal,total
def compute(ps,*,limit=100000,emit=False):
    primes=sorted(set().union(*(set(sc.fac(raycap.D(p))) for p in ps)))
    m=len(primes)
    dims=[z.signatures(ps,q) for q in primes]
    finals=[sum(1<<i for i,p in enumerate(ps) if sc.params(p)[1]==q) for q in primes]
    if emit:print('dimensions',list(zip(primes,(len(t) for t in dims))),flush=True)
    tables=[index(t) for t in dims]
    zero=(0,0,0)
    stats=Counter()
    @lru_cache(maxsize=55000)
    def dp(i,mask):
        if not mask:return zero
        assert i<m
        q=primes[i]
        stats[q]+=1
        if stats[q]>limit:
            print('states at stop',sorted(stats.items()),flush=True)
            raise OverflowError(('states',q,limit))
        j=finals[i]
        f,tr,n=tables[i]
        if mask&~j==0:
            nn=tr(mask)
            a,b=(4,3) if q<=31 else (1,1)
            U=(S*a*nn**2+b*n**2-1)//(b*n**2)
            return U,U,(S*a*nn**2)//(b*n**2)
        T=f(j,mask)
        if len(T)==1:
            (e,sub),=T
            if not e:return dp(i+1,sub)
        A=Counter();C=Counter();B=Counter()
        for (e,sub),freq in T.items():
            a,c,b=dp(i+1,sub)
            C[e,c]+=freq
            A[e,a]+=freq
            B[e,b]+=freq
        return optimized(A,q),quantile(C,q),free(B,q)
    ans=dp(0,(1<<len(ps))-1)
    if emit:print('states',sorted(stats.items()),flush=True)
    dp.cache_clear()
    return ans
def display(ps,limit):
    a,c,b=compute(ps,emit=True,limit=limit)
    e=10**30
    print('upper and free lower x1e30', (a*e+S-1)//S,b*e//S,'saved down',max(0,(b-a)*e//S),'ratio e-12',max(0,(b-a)*10**12//max(b,1)))
    print('quantile upper x1e30',(c*e+S-1)//S,'saved down',max(0,(b-c)*e//S))
    print('PASS')
if __name__=='__main__':
    q,c=map(int,sys.argv[1:3])
    region='prefix' if len(sys.argv)<4 else sys.argv[3]
    assert region in ('prefix','extra')
    ps=z.select(q,c,region)
    print(region,q,c,len(ps),flush=True)
    display(ps,100000 if len(sys.argv)<5 else int(sys.argv[4]))

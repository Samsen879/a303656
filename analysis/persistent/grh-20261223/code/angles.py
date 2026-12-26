"""Here: python3 -I -B -S code/angles.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors

def phi(d):
    return sum(gcd(x,d)==1 for x in range(d))

def check(limit=600):
    groups=defaultdict(list);stats=Counter(); params={}
    for p in fk.inert_primes(7,limit):
        h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p);r=D
        while r%q==0:r//=q
        params[p]=h,g,D,r
        groups[q].append(p)
    lines={}
    def line(p,d):
        if (p,d) in lines:return lines[p,d]
        D=params[p][2]
        x={ (i,j) for i in range(d) for j in range(d)
                if pow(9,i*(D//d),p)==pow(25,j*(D//d),p)}
        assert len(x)==d
        lines[p,d]=x
        return x
    def active(p,e,f):
        h,g=params[p][:2]
        return (pow(3,h*e,p)*pow(5,g*f,p))%p==p-1
    for q,block in groups.items():
        for p in block:
            for t in block:
                h,g,D,s=params[t];n=gcd(h,g);k=D//n
                d=gcd(params[p][3],s)
                L=line(p,d);L2=line(t,d)
                a,b=next((x,y) for x,y in L if gcd(x,y,d)==1)
                c=len(L&L2)
                assert c==sum(phi(e) for e in divisors(d) if line(p,e)==line(t,e))
                stats['intersection']+=1
                if c>1 and p!=t:stats['extra']+=1
                if p==t or d==1:continue
                w=gcd(d,b*h,a*g);J=k*w//d;N=D*D//(d*J)
                assert J*d==k*w and J<=k
                S=[(x,y) for x in range(D) for y in range(D) if (x%d,y%d) in L]
                assert len(S)*d==D**2
                images=Counter((pow(9,x,t),pow(25,y,t)) for x,y in S)
                assert len(images)==N and min(images.values())==max(images.values())==J
                stats['kernels']+=1
                if J<k:stats['strict']+=1
                if len({x for x,y in images})*len({y for x,y in images})!=N:stats['skew']+=1
                # Two ratios and all squared deviations on every coset.
                pairs={(x,y) for x,y in images if x!=1 and y!=1 and x!=y}
                assert len(pairs)<=N-2*F(N,t-1)+1
                variance=len(pairs)+t-2-F((t-2)**2*N,(t-1)**2)
                assert 0<=variance<=t-1-F(N,(t-1)**2)
                for e,f in fk.CLASSES:
                    if not active(p,e,f):continue
                    vals=Counter()
                    U=[pow(3,2*x+e,t) for x in range(D)]
                    V=[pow(5,2*y+f,t) for y in range(D)]
                    for x in range(D):
                        for y in range(D):
                            if ((2*x+e)%d,(2*y+f)%d) in L:vals[(U[x]+V[y])%t]+=1
                    assert sum(vals.values())==len(S)
                    assert vals[0]*d==D*c*active(t,e,f)
                    for z,num in vals.items():
                        if not z:continue
                        assert num%J==0
                        norm=F(d*num,D)
                        assert (norm-F(D,t))**2<=F(k*k*w*w*t,D*D) or norm<F(D,t)
                        gap=(norm-F(k*w,D))/4
                        assert gap<=F(D,t) or gap**3<=F((k*w)**2,D)
                        stats['mixed']+=1
    print('primes',len(params),'stats',sorted(stats.items()))
if __name__=='__main__':check()

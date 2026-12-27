"""Here: python3 -I -B -S code/divweight.py 8 9 84 8 247 347
Small: python3 -I -B -S code/divweight.py test 9 5
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,gcd
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from risegrid import units,grids,limit,sqdown,bound,gridcost,sq,S,root,rows,setup,out,output
from rising import primes_end

def small(B):
    R,u,N=105,4,4*52
    unit=1<<44
    data=list(rows(Path(f'.work/divweight_{B}_1000.test')))
    assert data[:2]==[['norm',R,251,u,4,S],['cap',B,1000]]
    assert len(data)==(N+1)*R+2
    z=[[0]*R for i in range(1+N)]
    primes=[p for p in range(3,B+1,2) if primes_end(p)]
    n=0
    for l in range(1,1001,2):
        v=l;degree=0
        for p in primes:
            while v%p==0:
                degree+=(p**u).bit_length()
                v//=p
        if v!=1:continue
        g=max(d for d in range(1,B+1) if l%d==0)
        if g==B:continue
        n+=1
        for a in range(R):
            if gcd(2*a*l+1,R)>1:continue
            k=sum(l%p==0 and (a%p!=0 or R%p) != 0 for p in primes)
            x=unit*4**k;y=l*3**k
            w=isqrt((x*x*g)//(y*y*B))
            w+=int(w*w*y*y*B<x*x*g)
            assert (w-1)**2*y*y*B<x*x*g<=w*w*y*y*B
            z[min(N,degree)][a]+=max(0,x//y-w)
    t=[0]*R
    for i in range(N,-1,-1):
        for a in range(R):
            t[a]+=z[i][a]
            assert data[2+(N-i)*R+a]==['less',i,a,t[a]]
    print('divisors, cells',B,n,(N+1)*R,'PASS')
@lru_cache(None)
def weights(B):
    raw=list(rows(root/'splitnorm_15015_251_16.csv'))
    doc=list(rows(root/f'divweight_{B}_1000000.csv'))
    assert doc[0]==raw[0] and doc[1]==['cap',B,10**6]
    answer=[]
    for x,y in zip(raw[1:],doc[2:],strict=True):
        lo=2 if x[0]=='prime' else 3
        assert x[:lo]==y[:lo] and all(0<=b<=a for a,b in zip(x[lo:],y[lo:],strict=True))
        answer.append(F(y[lo],S))
    return answer

def combined(B,r,show=True,mix=False):
    assert 3<=B<=97 and 0<r<=F(84,10**6)
    lo=sqdown(F(1,B));n=[0,0,0];ans=[F(0)]*31
    m=1<<56
    raw=grids(38) if mix else [(s,q,norm,()) for s,q,norm in units()]
    for (s,q,base,w),marked in zip(raw,weights(B),strict=True):
        y=F(B,q)
        y0=bound(r,y)
        cost=base[0]*y0
        end=sq(y0)
        initial=sq(bound(r,F(1,q)))
        slope=min(end,(end-initial)/(1-lo))
        assert 0<=slope<=end
        cost1=((end-slope)*sq(base[0])+slope*sq(marked))**2
        z=0
        for i,a in enumerate(w):
            if not a:continue
            t=limit(r,q,38,i)
            if t is None:v=y0
            else:
                d,y1=t
                v=min(y0,d*r*r,bound(r,min(y1,y)))
            z+=a*((v.numerator*m+v.denominator-1)//v.denominator)
        cost2=F(z,S*m) if mix else cost
        vals=[cost,cost1,cost2];v=min(vals)
        n[vals.index(v)]+=1
        ans[s]+=v
    ans[30]+=F(3610,10**12)
    if show:print('unweighted, marked, direct grid groups',*n)
    return ans
def main(stop,B,e,m,*pairs):
    assert 1<=e<=84
    r=F(e,10**6)
    cost=combined(B,r)
    print('divweight B, tau x1e6, bins, variance x1e18',B,e,m,out(sum(cost)))
    print('bands x1e18',*(out(y) for y in cost[3:]))
    ctx,front,_,high=setup(stop,10**6)
    for k in pairs or (38,138,146,247,347):
        output((ctx,front,cost,high),B,m,*divmod(k,100))
if __name__=='__main__':
    if sys.argv[1]=='test':
        for b in map(int,sys.argv[2:]):small(b)
    else:main(*map(int,sys.argv[1:]))

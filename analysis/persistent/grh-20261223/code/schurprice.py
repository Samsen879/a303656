"""Here: python3 -I -B -S code/schurprice.py 256 768 56 64"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowkernel import tables,harmonic,U,S,N,G,up,top,pw,exp2
def cube(a):return (0,5)[a] if a<2 else 3*(a+1)
# dyadic C intervals [2^a,2^(a+1)), a=0 is the sole integer 1.
@lru_cache(None)
def odd(a):
    if a==0:return U,U
    n=2**a
    if a<=16:
        p=list(range(n*2))
        for r in range(3,n*2,2):
            if p[r]==r:
                for k in range(r,2*n,2*r):p[k]-=p[k]//r
        return (
            sum(top(U,v) for v in range(n+1,2*n,2)),sum(top(U,p[v]) for v in range(n+1,2*n,2)))
    # 1/phi: expand d/phi(d), integrate on (n,2n) over multiples of r.
    # error <= (1/n) sum_{r<=2n, odd} mu^2(r)/phi(r).
    return up(F('.346574')),up(F('1.296')*(F('.346574')+(1+F('.346574')*(a+1))/n))

@lru_cache(None)
def corr(j,a,u):
    # Multiply C^2 phi(C) phi(w) V by the individual harmonic estimate.
    x=cube(a)+u
    z=F(351,1000)+F('2.222')*(F('6.9')+F('.693148')*x)*pw(2*x-j,2)
    if x*G<=exp2(j)-6*G:z=min(z,F('.3691'))
    return up(z)
@lru_cache(180000)
def one(j,a,b,h):
    # Q(q)/(q-1)<=Q(2^b)/2^b. h=0 means no upper cut.
    assert j>=39 and j<=767 and 32<=b<=80 and (h==0 or b<h<=80)
    H=j-a-b
    if H<=0:return 0
    k=exp2(j)//G-cube(a)
    c={max(0,min(N,H,k-i)) for i in (0,1,2,3,4,5,6,8,10)}
    v=min(harmonic(H-u,u,h)*corr(j,a,u) for u in c)
    r=tables()[1][8*b]
    return top(2*v*r*10**6,S*U*693147*j*2**b)
def root(x):return isqrt(x*U)+1 if x else 0
def tube(start,stop,b,y,lo=lambda j:0,exact=False):
    highs=sorted(set(y(j) for j in range(start,stop)))
    price=0;bands=[]
    for a in range(max(highs)):
        rows=[j for j in range(start,stop) if lo(j)<=a<y(j)]
        if not rows:continue
        h,m=odd(a)
        t=sum(one(j,a,b,80) for j in rows) if b<80 else 0
        z=sum(one(j,a,80,0) for j in rows)
        f=top(h*m*(t+z),U*U)
        price+=root(f)
        bands.append(root(f))
        if exact:print('a, j range, norm x1e12',a,min(rows),max(rows),top(root(f)*10**12,U))
    return F(price,U)
if __name__=='__main__':
    st,stop=map(int,sys.argv[1:3])
    for b in map(int,sys.argv[3:]):
        for key,y in [('1',lambda j:1),('4',lambda j:4),('8',lambda j:8),('small',lambda j:14+top(j-st,40)),('wide',lambda j:max(1,j//12))]:
            p=tube(st,stop,b,y)
            print('cut',st,stop,b,key,'norm x1e12',ceil(p*10**12),flush=True)

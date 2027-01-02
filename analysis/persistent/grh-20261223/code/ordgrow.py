"""Here: python3 -I -B -S code/ordgrow.py 8 3"""
from pathlib import Path
import sys
from functools import lru_cache
from bisect import bisect_right
from math import isqrt,ceil
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordpay import sr,grid,large,data,root,levels,ranges,pay,up
right=[5,37,101,251,401,601,1001,2001,5001,9974,30001,100001,
       *(1<<j for j in (18,21,24,28,32,40,48,64,80,120))]
thresholds=[18,54,52,76,84,90,98,106,120,128,140,150,158,172,173,170,164,142,60,0,0,0,0]
def opts(lo,hi):
    i=bisect_right(right,lo);j=bisect_right(right,hi-1)
    assert i>=0 and i<=j and (j<2 or i>=2)
    return min(thresholds[i:j+1]),(64 if i<2 else 1)
@lru_cache(None)
def f(k):
    assert k>=0
    v=(grid**64)<<k
    a=v
    for i in range(6):a=isqrt(a)
    y=a+(a**64<v)
    assert (y-1)**64<v<=y**64
    return F(y,grid)
@lru_cache(None)
def weights(b):
    out=[]
    last=0
    for j,k in zip(levels,levels[1:]):
        if k<=b:continue
        z=f(min(1792,k)-b)*max(1,F(k,1792))**19
        assert z>=last
        out.append((j,z-last))
        last=z
    return out
def tail():
    lines=(root/'caprange.txt').read_text().splitlines()
    arr=[(j,h) for j,h,*_ in (map(int,l.split()) for l in lines[5:]) if j>=2048]
    # uniform multiplier 64 at threshold >=0
    p=64*f(1792)
    total=F(0)
    for (j,h),(k,_) in zip(arr,arr[1:]):
        total+=p*F(k,1792)**19*sr(F(1,1<<h))
    assert arr[-1]==(65536,1184)
    # For l>=65536, 64*2^28*(l/1792)^19 <= H_infty(l).
    return total+F(1,1<<80)
def groups(tab):
    @lru_cache(None)
    def bound(i,b):
        return sum(v*tab[j][i] for j,v in weights(b))
    return bound
def item(J,c,fee,verbose=False):
    v=[]
    for i,(lo,hi) in enumerate(zip(ranges,ranges[1:])):
        b,lam=opts(lo,hi)
        z=lam*c(i,min(b,J))
        v.append(z)
    x=v[:34]+[sr(sum(z*z for z in v[34:]))]
    base=sr(sum(z*z for z in x))
    re,values=pay(x,fee)
    if verbose:print('bands',J,*map(up,x))
    return [J,up(base),up(base+fee),*re,*values]
def main(u,m):
    print('u mode',u,m)
    c=groups(data(u,m,True))
    y=large()
    h=tail()
    print('add x1e18 for polynomial extension and total',up(h),up(h+y))
    print('J norm full x1e18; residual T and (12) x1e8; z mix and new x1e15')
    for J in [*range(84,173,4),173]:
        print(*item(J,c,h+y,J in (96,112,128,144,160,173)))
if __name__=='__main__':main(*map(int,sys.argv[1:]))

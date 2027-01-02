"""Here: bash code/capacity.sh"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dyadic_check import load,S,J,bounds
from complement import loglo
from moments import expbounds
S2=1<<80

def read():
    short=bounds()
    h,rows=load("code/receipts/dyadic_ext.csv")
    h2,r2=load("code/receipts/dyadic.csv")
    Q,u,L,ct,scale,x,K,y,m=h
    assert (Q,u,L,ct,scale,K,m)==(262144,16,2048,22999,S,240,J)
    assert h[:2]+h[3:]==h2[:2]+h2[3:] and rows[:801]==r2
    t=F(4*y,S*K*2**K)
    B=[F(v+w,3*S)+t for v,w in rows]
    assert B[:801]==short and all(x>=y for x,y in zip(B,B[1:]))
    return B

@lru_cache(None)
def pow2_hi(a,b):
    assert a>=0 and b>0
    k,r=divmod(a,b)
    z=S2**b<<r
    l=0;h=2*S2
    while h-l>1:
        v=(l+h)//2
        if v**b>=z:h=v
        else:l=v
    assert (h-1)**b<z<=h**b
    return F(h<<k,S2)

# Square of the increasing weight. The breakpoints are integers.
def curve(l,j):
    if l<j:return F(0)
    if l<=624:return pow2_hi(l-j,16)
    y=pow2_hi((624-j)*5+(min(l,1304)-624)*4,80)
    if l>1304:y*=F(l,1304)**38
    return y

def tail_unit():
    y=1377/loglo(2)
    assert 1304<y<1987 and loglo(2)*1304>40*19
    return (y/1304)**38*expbounds(F(-149,2),220)[1]

def cost(B,j):
    prev=F(0);fee=F(0)
    for l in range(j,1987):
        f=curve(l+1,j)
        assert f>=prev
        fee+=(f-prev)*B[l]
        prev=f
    return fee,curve(1304,j)*tail_unit()

if __name__=='__main__':
    B=read()
    print("verified dyadic prefix 801 rows")
    for j in (840,960,1100,1304,1500,1700,1987,2048):print(j,float(B[j]))
    caps=(12270,7007,4475,3579,2863,2292,1473,1182,764,495,261,153)
    for j,m in zip((140,160,176,184,192,200,216,224,240,256,280,300),caps):
        a,b=cost(B,j)
        assert a+b<F(m,10**5)**2
        if j==240:assert a<F('5.826e-5') and b<F('1.129e-8')
        print(j,*map(float,(a,b,a+b)),float(a+b)**.5)

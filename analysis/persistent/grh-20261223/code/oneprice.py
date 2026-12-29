"""Here: python3 -I -B -S code/oneprice.py | cmp - code/receipts/oneprice.txt"""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from io import StringIO
from math import isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rarejoins import read,extend,ds,fk,fac,invI
root=Path(__file__).resolve().parent/'receipts'
L=1<<80
U=1<<24
show=10**15
def up(x,y):return (x+y-1)//y
def rootup(n,d):
    return 1+isqrt((n-1)//d) if n else 0

@cache
def price(d):
    # 2^24 j(d). Check the divisibility of all intermediate denominators.
    a=U
    for p,k in fac(d).items():
        t,u=(3,4) if p<=31 else (1,2)
        a*=p*t-u if k==1 else (p**k-p**(k-1))*t
        assert a%u==0
        a//=u
    assert a>0
    return a

def table(tags):
    items=Counter((r.q,r.d,r.r)for r in tags)
    assert len({z[1] for z in items})==len(items)
    loc={}
    coef=[];weights=[];cells=[]
    solo=0
    for (q,d,r),n in sorted(items.items()):
        k=4 if q<=31 else 3
        a=F(L*n,d*invI(r))
        lo=a.numerator//a.denominator
        hi=up(a.numerator,a.denominator)
        assert 0<lo<=hi<=lo+1
        line=[]
        for e in ds(r):
            i=loc.get((q,e))
            if i is None:
                i=loc[q,e]=len(coef)
                coef.append(price(e))
                weights.append(k)
            line.append(i)
        z=sum(coef[i] for i in line)
        assert z==U*r*invI(r)
        cells.append((lo,hi,k,z,line))
        # Exact lower bound for the sum of separate maxima, scaled by 3*L.
        solo+=min(5*k*lo,isqrt(3*k*z*lo*lo//U))
    return coef,weights,cells,solo

def check(name,rows):
    v,k,data,solo=table(rows)
    y=[a for a,*_ in data]
    x=[0]*len(v)
    for i,(_,_,_,_,line) in enumerate(data):
        for z in line:x[z]+=y[i]
    def bound():return rootup(sum(a*b*t*t for a,b,t in zip(v,k,x,strict=True)),3*U)
    first=bound()
    # Coordinate choice only. Rebuild and certify both bounds from integers below.
    for j in range(80):
        target=5*U*bound()
        if not target:break
        change=0
        for i,(a,_,_,mass,line) in enumerate(data):
            diff=target-sum(v[z]*x[z]for z in line)
            d=max(-y[i],min(a-y[i],(diff+mass//2)//mass))
            if d:
                y[i]+=d
                for z in line:x[z]+=d
                change+=abs(d)
        if change<5:break
    w=[0]*len(v)
    fee=0
    for i,(a,b,m,_,line) in enumerate(data):
        assert 0<=y[i]<=a
        fee+=5*m*(b-y[i])
        for z in line:w[z]+=y[i]
    assert w==x
    B=bound()
    assert B>0
    T=[min(t*u,5*U*B)for t,u in zip(w,v,strict=True)]
    assert sum(F(m*z*z,u) for m,z,u in zip(k,T,v,strict=True))<=3*U*B*B
    low=sum(m*a*min(5*U*B,sum(T[j]for j in line)) for a,b,m,_,line in data)
    high=3*B+fee
    assert low<=high*U*B
    sl=solo*show//(3*L)
    l=low*show//(3*L*U*B)
    h=up(high*show,3*L)
    assert 0<l<=h<sl
    print(name,len(rows),len(data),len(T),sl,l,h,h-l,j+1)

def main():
    one=read(root/'rareclusters0_256.csv')
    with redirect_stdout(StringIO()):other=extend(one)
    tags=one+other
    assert len(one)==12383 and len(tags)==14000 and len({x.p for x in tags})==len(tags)
    print('column primes orders coordinates solo_lower common_lower common_upper gap sweeps x1e15')
    check('all',tags)
    for i,(a,b) in enumerate(fk.CLASSES):
        active=[r for r in tags if r.mask>>i&1]
        if i:check(str(a)+str(b),active)
        else:assert not active
    print('PASS')
if __name__=='__main__':main()

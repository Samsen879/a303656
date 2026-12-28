"""Here: python3 -I -B -S code/fivecheck.py
Exact tiny two-stage tests. Linear plus quadratic future, artificial line labels.
"""
from pathlib import Path
from random import Random
from itertools import product
from fractions import Fraction as F
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gateprice import local,ratios
from linefive import fk
rng=Random(20261228)
I=F(4,3)
def row(n,s):
    if 4*s<=n:return 1,0,n-s
    return 4*s,4*s-n,3*n*s
def cond(m,d):
    return d[0]*m[0]+d[1]*m[1]
def labels():
    out=[]
    for j in (1,2):
        m=3**j
        for t in range(m+m//3):
            L=(-t,1) if t<m else (1,-3*(t-m))
            for i in (0,1,2):
                d=5**i
                z=rng.randrange(d)
                K=(1,-z) if rng.randrange(2) else (-z,1)
                out.append((j,L,i,K,rng.randrange(1,18)))
    return out
def layers(n,z):
    v=[F(1)]+[I/n**i for i in range(1,z+1)]+[F(0)]
    return [v[i]-v[i+1] for i in range(z+1)]
def shift(v):return v+v*v
def future(L,j,i):return shift(sum(w for a,u,b,v,w in L if a<=j and b<=i))
def direct_sum(L,a,b):
    P=layers(3,3)
    a=a+a[-1:];b=b+b[-1:]
    Q=layers(5,2)
    total=F(0)
    new=F(0)
    old=F(0)
    for j in (1,2,3):
        e=(3*a[j-1]-a[j])/2
        g=(3*b[j-1]-b[j])/2
        for i,q in enumerate(Q):
            total+=P[j]*q*future(L,j,i)*(g if i else (15*e-4*g)/11)
            new+=P[j]*q*future(L,j,i)
            z=future(L,j,i)-future(L,j-1,i)
            z0=future(L,j,0)-future(L,j-1,0)
            old+=I/3**j*q*(a[j-1]*z0+b[j-1]*(z-z0))
    assert total==old
    return total,new
def test():
    # 243 first states and 625 second states. Work with common periods
    # 9 by 27 and 25 by 25.  CRT lift to 225 by 675.
    p3=(7,19);p5=(11,31,151,271)
    for p in p3+p5:
        h,g=fk.periods(p)
        assert 225%h==675%g==0
    X=list(product(range(9),range(27)))
    Y=list(product(range(25),repeat=2))
    U=[(2*x+1,2*y) for x,y in X];V=[(2*x+1,2*y) for x,y in Y]
    def lift(r,s,m):return r+m*((s-r)*pow(m,-1,25)%25)
    def value(p,r,s):return (3*pow(9,r,p)+pow(25,s,p))%p
    z3=[tuple(value(p,x,y) for p in p3) for x,y in X]
    z5=[[tuple(value(p,lift(x,r,9),lift(y,s,27)) for p in p5) for r,s in Y] for x,y in X]
    ctx=local()
    h=F(3,4)/(1-F(819712,4782969))
    a,b=ratios(6,h,F(0),F(0),ctx)
    yes=no=0
    largest=F(0)
    for t in range(20):
        L=labels()
        est,nested=direct_sum(L,a,b)
        assert est<h*nested
        target=[rng.randrange(1,p+1) for p in p3]+[rng.randrange(p+1) for p in p5]
        target[3]=[18,0,16,28,31][t%5]
        if t%5==0:target[5]=55
        if t%3==0:target[4]=0
        T=[u==target[0] or v==target[1] for u,v in z3]
        g,r,n=row(len(X),sum(T))
        assert 4*sum(T)<=len(X)
        actual=F(0)
        for k,x in enumerate(U):
            if T[k] and not r:continue
            B=[q==target[2] or w==target[3] or z==target[4] or f==target[5] for q,w,z,f in z5[k]]
            s=sum(B);g5,r5,n5=row(len(B),s)
            assert g5*(len(B)-s)+r5*s==n5
            yes+=4*s<=len(B);no+=4*s>len(B)
            survivors=[(5**i,K,w) for j,H,i,K,w in L if cond(x,H)%3**j==0]
            actual+=F(g if not T[k] else r,n*n5)*sum((r5 if bad else g5)*
                    shift(sum(w for m,d,w in survivors if cond(y,d)%m==0)) for bad,y in zip(B,V))
        assert 0<actual<=est
        largest=max(largest,actual/est)
    assert yes and no
    print('panels 20 size',len(L),'grids',len(X),len(Y),'less_equal,greater',yes,no,
          'largest ratio up x1e12',ceil(10**12*largest))
if __name__=='__main__':test()

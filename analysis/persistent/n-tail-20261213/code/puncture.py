# python3 -I -B -S code/puncture.py
"""Local indices from exact elimination. Includes losses away from all actual points."""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd, isqrt, log
from random import Random
from collections import Counter

cnt=Counter()
def vp(x,p):
    if not x:return 10**9
    t=0
    a=abs(x.numerator)
    b=x.denominator
    while a%p==0:a//=p;t+=1
    while b%p==0:b//=p;t-=1
    return t

def pivot(A,i,j):
    row=A.pop(i)
    m=row.pop(j)
    return [Q(x,m) for x in row]

def clear(A,r,j):
    for i,a in enumerate(A):
        x=a.pop(j)
        if x:A[i]=[u-x*v for u,v in zip(a,r)]

def elim(A,p,B=None,cap=None):
    h=0
    while A:
        v,i,j=min(((vp(x,p),i,j) for i,row in enumerate(A) for j,x in enumerate(row)),
                  default=(10**9,0,0))
        assert v>=0
        if cap is not None and v>=cap:return h+len(A)*cap
        if v>=10**9:return None
        h+=v
        r=pivot(A,i,j)
        clear(A,r,j)
        if B is not None:clear(B,r,j)
    return h

def jet(z,n,a,b):
    x,y,t=z
    if t: x,y=Q(x,t),Q(y,t)
    def mon(i,j,x=x,y=y):
        if i<a or j<b:return 0
        return comb(i,a)*comb(j,b)*x**(i-a)*y**(j-b)
    return [mon(i,j) if t else (x**i*y**j if i+j==n else 0)
            for i in range(n+1) for j in range(n+1-i)]

def test(p,e,j,b,T,G):
    def rows(n):
        return [jet(z,n,*a) for z,der in T for a in der]
    U=[jet(z,j,0,0) for z in G]
    assert elim([s[:] for s in U],p)==0
    assert elim([jet(z,b,0,0) for z in G],p)==0
    h=elim(rows(j),p,U)
    if h is None:return
    loss=elim(U,p,cap=e)
    direct=e*sum(any(z==w for z,_ in T) for w in G)
    assert direct<=loss
    cnt["loss"]+=loss
    cnt["direct"]+=direct
    cnt["ghost"]+=loss-direct
    for i in range(j-b,0,-b):
        k=elim(rows(i),p)
        if k is None:break
        assert k>=h+loss-direct,(p,e,j,b,k,h,loss,direct)
        cnt["index increments"]+=1
        if loss>direct:cnt["strict ghost tests"]+=1
        h=k
    cnt["tables"]+=1

def torsion():
    R=Random(770)
    for p in [2,3,5,7,11]:
        for e in [1,2]:
            for j in [3,4,5,6]:
                J=[(0,0),(1,0),(0,1)]
                for _ in range(3):
                    T=[((x,y,1),J[:R.randint(1,3)]) for x,y in product((-1,1),repeat=2)]
                    if R.randrange(2):T.append(((1,0,0),J[:1]))
                    G=[(1,1,1),(2,3,1)]
                    if p==2:G=[(1,1,1),(0,1,1)]
                    if p==3:G=[(1,1,1),(1,0,1)]
                    test(p,e,j,1,T,G)
    # Horizontal special fibres give integer relations among extra rows only after reduction.
    for j in range(3,7):
        for p in (13,17):
            for e in (1,2,3):
                for y in (p,p*p):
                    T=[((i,1+y*R.randrange(1,1000),1),[(0,0)]) for i in range(1,j+2)]
                    test(p,e,j,1,T,[(j+2,1,1)])
                    T[0][1].append((1,0))
                    test(p,e,j,1,T,[(j+2,1,1)])
    assert cnt["strict ghost tests"] and cnt["direct"]

def arithmetic():
    def prime(p):return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
    for p in range(7,450,4):
        if not prime(p):continue
        d=1
        while pow(9,d,p)!=1 or pow(25,d,p)!=1:d+=1
        e=1
        while pow(9,d,p**(e+1))==pow(25,d,p**(e+1))==1:e+=1
        N=p**e
        # D may be small.  The universal bound for the direct discount uses m|d only.
        for i in range(1,d):
            m=d//gcd(i,d)
            u=isqrt(m)
            x,y=pow(9,i,N),pow(25,i,N)
            a,b=next((a,b) for a in range(-u,u+1) for b in range(-u,u+1)
                     if (a or b) and pow(x,a,p)*pow(y,b,p)%p==1)
            assert pow(9,a*(d//m),N)*pow(25,b*(d//m),N)%N==1
            assert (sum(pow(x,i,N) for i in range(m))*sum(pow(y,i,N) for i in range(m)))%N==0
            cnt["contacts"]+=1
        # Nonnegative representatives by reduction in the character group.
        z=1
        while pow(z,d,p)!=1 or len({pow(z,i,p) for i in range(d)})<d:z+=1
        g={pow(z,i,p):i for i in range(d)}
        a,b=g[9%p],g[25%p]
        u=next(i for i in range(d+1) if len({(a*j+b*k)%d for j in range(i+1)
                                               for k in range(i-j+1)})==d)
        for l in range(1,min(6,u+1)):
            for f in [lambda x,y:x+y-1,lambda x,y:x**l-y**l,lambda x,y:x**l-1]:
                count=sum(f(pow(9,j,p),pow(25,j,p))%p==0 for j in range(d))
                assert count<=l*(u+1)
                cnt["curve counts"]+=1
    # A direct two-prime example.  Use a product of geometric series at the small scale.
    P=(7,11,19,31,43,71,79)
    ds=[]
    for p in P:
        d=next(d for d in range(1,p) if pow(9,d,p)==pow(25,d,p)==1)
        ds.append(d)
    poly={(0,0):1}
    for d in set(ds):
        for dx,dy in [(1,0),(0,1)]:
            out=Counter()
            for v,c in poly.items():
                for i in range(d):out[(v[0]+i*dx,v[1]+i*dy)]+=c
            poly=out
    assert sum(poly.values())>0
    for p,d in zip(P,ds):
        vals=Counter()
        for (i,j),c in poly.items():vals[pow(9,i,p)*pow(25,j,p)%p]+=c
        assert all((c*d-sum(poly.values()))%p==0 for c in vals.values())
        cnt["projectors"]+=1

def exponents():
    for K in [10**8,10**9,10**10]:
        for a,b in [(960,990),(680+1000,710+990),(1010,1420),(300,710),
                    (710,720),(720+150,880),(1010-150,870),(2000-720-300,985),
                    (1000-25,990),(1010,1050),(680,880),(880,990)]:
            assert (b-a)*K/1000>log(10**12)+8*log(K)
            cnt["margins"]+=1

if __name__=='__main__':
    torsion()
    arithmetic()
    exponents()
    print(dict(cnt))

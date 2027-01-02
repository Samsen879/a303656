"""Here: python3 -I -B -S code/axiscut.py"""
import sys
from pathlib import Path
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import inflate,cap,fk
from rays import ds,price
from windows import exact
@lru_cache(None)
def record(p):
    h,g=fk.periods(p)
    q=fk.top_prime(p)
    D=lcm(h,g);r=D
    while r%q==0:r//=q
    assert p%4==3 and (p-1)%(2*D)==0
    return p,q,h,g,D,r
def sigma(row,e):
    p,q,h,g,D,r=row
    assert r%e==0
    a=min(gcd(D//e,D//h),gcd(D//e,D//g))
    assert a==D//max(lcm(h,e),lcm(g,e))
    return a
@lru_cache(None)
def data(p,style):
    x=record(p)
    p,q,h,g,D,r=x
    z=F(D,max(h,g)) if style==0 else F(cap(D,h,g))
    a={e:min(z,sigma(x,e))/z for e in ds(r)}
    assert a[1]==1 and a[r]==1/z
    for e,t in a.items():
        for l in fk.factorize(e):
            assert t<=a[e//l]
    w=z*inflate(r)/D
    k=F(4,3) if q<=31 else F(1)
    T=F(0)
    E=F(0)
    for e in ds(r):
        u=price(e);assert u>0
        T+=u*a[e];E+=u
    assert E==r/inflate(r)
    assert T<=E
    if style==0:
        Q=D//r; B=D//(h if h%Q==0 else g)
        assert r%B==0
        rhs=sum(price(e)*gcd(r//e,B) for e in ds(r))
        assert T*z<=rhs
        def phi(d):return prod((l-1)*l**(v-1) for l,v in fk.factorize(d).items())
        assert rhs==sum(phi(d)*(r//d)/inflate(r//d) for d in ds(B))
    return a,w,k
def values(x,y,style):
    p,q,h,g,D,r=x
    t,u,h1,g1,N,s=y
    assert u==q
    a,w,k=data(p,style);b,v,l=data(t,style)
    d=gcd(r,s)
    low=k*w*v*d/inflate(d)*min(a[d],b[d])
    new=k*w*v*sum(price(e)*min(a[e],b[e]) for e in ds(d))
    old=k*w*v*d/inflate(d)
    assert low<=new<=old
    return low,new,old
def test(xs,style):
    seen=defaultdict(list)
    counts=0
    total=[F(0)]*4
    for p in xs:
        x=record(p)
        seen[x[1]].append(x)
        for y in seen[x[1]]:
            m=1 if x==y else 2
            l,n,u=values(x,y,style)
            k=l
            if style==0:
                k=exact(x[:4],y[:4])
                assert k<=l
            counts+=m
            for j,t in enumerate([k,l,n,u]):total[j]+=t*m
    assert counts==sum(len(g)**2 for g in seen.values())
    print('panel',style,len(xs),counts,'floors x1e15',*(int(v*10**15) for v in total))
    return total

def special():
    for P in [[16791083,22896931],[11835847,130194307,35507539]]:
        a=test(P,0)
        assert a[2]<=a[3]
    pair=record(16791083),record(22896931)
    assert exact(pair[0][:4],pair[1][:4])**2>prod(exact(x[:4],x[:4]) for x in pair)
    print('P51 pairs PASS')
def lifts():
    count=0
    for p in [*fk.inert_primes(6,256),606131,608659,615343,1084103,1164811,2161279,2161927]:
        x=record(p)
        _,q,h,g,D,r=x
        n=gcd(h,g)
        for c in [(1,0)] if p>1000 else [(0,0),(0,1),(1,0),(1,1)]:
            for z in [4] if p>1000 else [0,1,2,4,p-1]:
                hits=fk.fibre(p,c,z)
                gamma=1 if z==0 else cap(D,h,g)
                b=F(len(hits),n)
                assert b<=gamma
                for d in ds(r):
                    a=gcd(h,d);e=gcd(g,d)
                    table=Counter((i%a,j%e) for i,j in hits)
                    assert a*e==d*gcd(n,d)
                    v=F(a*e*max(table.values(),default=0),n*d)
                    w=F(gcd(d,n)*sum(y**2 for y in table.values()),n*n)
                    assert v<=sigma(x,d) and w<=min(gamma**2,b*sigma(x,d))
                    count+=1
    print('projected mass and second moment',count,'PASS')
def rectangles():
    def step(v,fresh,c):
        S,B,t,g,a,b=v
        w=max(t,B/c) if fresh else g
        h=min(1,c*S/w) if w else 0
        return [(F(0),F(a)*max(1,1/c),min(1,c/max(1,1/c)*S)),(F(0),b*w,h)]
    def integral(x,y):
        z=sorted({F(0),F(1)}|{v for t,u,v in x+y})
        return sum((h-l)*prod(max([0]+[u for t,u,v in s if h<=v]) for s in (x,y)) for l,h in zip(z,z[1:]))
    rows=[(F(S),F(B,4),F(t,4),F(g,4),F(a,3),F(b,3))
          for S,B,t,g in [(1,0,0,4),(1,1,2,4),(1,3,5,8),(2,1,3,6),
                           (1,5,4,8),(3,8,10,14),(5,8,6,16),(6,7,11,16)]
          for a,b in [(0,1),(1,2),(3,3),(2,0)]]
    checks=0
    for x in rows:
        for y in rows:
            for c in [F(1,4),F(2,3),F(1),F(3,2),F(4)]:
                X=step(x,True,c);Y=step(y,True,c)
                h=integral(X,Y)
                if c==1:assert h<=integral(step(x,False,c),step(y,False,c))
                for i in (0,1):
                    for j in (0,1):
                        b=x[1] if i else 1
                        d=y[1] if j else 1
                        t=x[2] if i else 1
                        r=y[2] if j else 1
                        assert min(t*r,b*y[0],d*x[0])*x[4+i]*y[4+j]<=h
                        checks+=1
    print('common scale, pair and max',checks,'PASS')
if __name__=='__main__':
    special();lifts();rectangles()
    P=fk.inert_primes(10**7,10**7+65536)
    assert all(10**7<p<=10**7+65536 for p in P)
    for mode in (0,1):
        T=test(P,mode)
        assert T[2]<T[3]

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/flat_grid.py"""
import sys
from pathlib import Path
from math import gcd,prod,lcm
from itertools import product
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flat import bz,expand,fold,phipair,evaluate
from value import sat,fac,divisors,section,directions

def phi(n):
    return prod((q-1)*q**(a-1) for q,a in fac(n).items())

def geom(n,x):
    return [(q,(x**n-1)//(x**(n//q)-1)) for q in fac(n)]

def centred(N,m):
    return (N+m//2)%m-m//2

def digits(n,x,z):
    b=abs(x)
    if z==-(b**n+1)//2:
        return [-1-((b-1)//2)]+[-(b//2)*(-1)**j for j in range(1,n)]
    v=[]
    while z:
        t=centred(z,b)
        v.append(t)
        z=(z-t)//x
    return v

def make(h,g,x,y,stat):
    H=max(h,g)
    assert H>1 and h*g%2
    G=gcd(x**h-1,y**g-1)
    mx,my=geom(h,x),geom(g,y)
    groups=mx+my
    c=G;beta=[]
    for _,U in groups:
        r=U%G
        if r:
            c,z,t=bz(c,r)
            beta=[b*z for b in beta]+[t]
        else:beta.append(0)
    A=abs(phipair(x,1,h));B=abs(phipair(y,1,g))
    assert c==gcd(A,B)==gcd(G,*(R for q,R in groups))
    assert c%2 and gcd(G,15)==1
    assert (sum(v*U for v,(q,U) in zip(beta,groups))-c)%G==0
    K=2*g+2
    P={}
    def add(i,j,val):
        assert val in (-1,1) and (i,j) not in P
        P[i,j]=val
    for k,((q,U),v) in enumerate(zip(groups,beta)):
        if k<len(mx):
            n=h;t=x;a,b=0,K+k
        else:
            n=g;t=y;a,b=2*h+(k-len(mx)),K
        m=G//gcd(G,U)
        assert (t**(n//q)-1)%m==0
        shift=pow(x,a,m)*pow(y,b,m)%m
        z=centred(v*pow(shift,-1,m),m)
        ds=digits(n//q,t,z)
        assert len(ds)<=n//q and max(map(abs,ds),default=0)<=(abs(t)+1)//2
        assert fold(ds[:],t)==z
        for j,d in enumerate(ds):
            for l in range(abs(d)):
                for r in range(q):
                    e=j+l*n+r*(n//q)
                    if t==x:add(a+e,b,1 if d>0 else -1)
                    else:add(a,b+e,1 if d>0 else -1)
    P0=evaluate(P,x,y)
    assert abs(P0)<=3**(16*H) and (c-P0)%G==0
    A0=x**h*y**g-1;B0=y**(g+1)*(y**g-1)
    assert gcd(A0,B0)==G
    assert abs(A0)<=3**(3*H) and abs(B0)<=3**(4*H)
    n=abs(B0//G)
    s=((c-P0)//G)*pow(A0//G,-1,n)%n
    v=(c-P0-s*A0)//B0
    assert c==P0+s*A0+v*B0
    for k,z in enumerate((s,v)):
        ds=expand(x,z)
        assert len(ds)<=18*H
        for j,d in enumerate(ds):
            if d:
                if k:add(j,2*g+1,d);add(j,g+1,-d)
                else:add(j+h,g,d);add(j,0,-d)
    assert evaluate(P,x,y)==c
    deg=max(a+b for a,b in P)
    assert max(map(lambda z:z[0]+z[1],P))<=20*H
    assert min(fac(h*g))<=len(P)<=2*h*len(mx)+3*g*len(my)+72*H
    assert deg>=min(phi(h),phi(g))
    if c<A:assert deg>=phi(g)
    if c<B:assert deg>=phi(h)
    if H<=53:
        # Direct two-variable division by the two cyclotomic polynomials.
        def reducer(n):
            f={}
            for d in divisors(n):
                z=[-1]+[0]*(d-1)+[1]
                for v in divisors(d)[:-1]:
                    dv=f[v];out=[0]*(len(z)+1-len(dv))
                    for j in range(len(out)-1,-1,-1):
                        out[j]=z[j+len(dv)-1]
                        for i,a in enumerate(dv):z[i+j]-=a*out[j]
                    assert not any(z)
                    z=out
                f[d]=z
            z=f[n]
            assert len(z)==phi(n)+1
            return z
        R=Counter()
        for (i,j),v in P.items():R[i%h,j%g]+=v
        for d,r in enumerate((h,g)):
            F=reducer(r)
            for i,j in sorted(list(product(range(h),range(g))),key=lambda x:-x[d]):
                if not R[i,j] or (i,j)[d]<len(F)-1:continue
                for m,z in list(enumerate(F[:-1])):
                    a,b=i,j
                    if d==0:a=i+1-len(F)+m
                    else:b=j+1-len(F)+m
                    R[a,b]-=R[i,j]*z
                R[i,j]=0
        assert not any(R.values())
        stat['direct']+=1
    if H<=15:
        D=lcm(h,g)
        assert sat(c,120*D)==prod(section(x,y,D,D,u,v) for u,v in directions(D)
                                     if D//gcd(u,D)==h and D//gcd(v,D)==g)
        stat['orbits']+=1
    stat['count']+=1;stat['nontrivial']+=c>1;stat['extraneous']+=gcd(c,h*g)>1
    stat['largest degree']=max(stat['largest degree'],deg)
    stat['max terms']=max(stat['max terms'],len(P))
    return c,G,deg,len(P)

def main():
    stat=Counter()
    for h,g,x,y in product(range(1,54,2),range(1,54,2),(-3,3),(-5,5)):
        if h*g!=1:make(h,g,x,y,stat)
    print('small',dict(stat),flush=True)
    for h,g in ((105,105),(1155,945),(15015,45),(105,15015),(2187,1875),(1,19683),(127,91)):
        for x,y in product((-3,3),(-5,5)):
            make(h,g,x,y,stat)
    for k in range(1,10):
        D=3**k
        print('tower',k,make(D,D,-3,5,stat))
    for b in (-5,-3):
        for k in range(1,80,2):
            for z in (-(abs(b)**k+1)//2,(abs(b)**k-1)//2):
                dd=digits(k,b,z)
                assert len(dd)==k and fold(dd,b)==z
    print('total',dict(stat))

if __name__=='__main__':
    assert __debug__
    main()

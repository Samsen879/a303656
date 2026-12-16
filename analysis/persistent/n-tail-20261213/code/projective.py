#!/usr/bin/env python3
"""Replay: python3 -I -B code/projective.py .work/proj .work/proj20.txt [.work/proj400.txt]"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from math import ceil, gcd, isqrt, lcm, prod
from pathlib import Path
from subprocess import check_output
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,ceilroot,fac,band,divisors,inflation,multiplier,subset_products
from pin_panel import panel

GRID=10**19
ROOT=1<<64


def cube(n):
    a,b=1,n+1
    while a+1<b:
        c=(a+b)//2
        if c**3<=n:a=c
        else:b=c
    return a


def weight(p,x):
    h,g=x.h,x.g
    r=h*g
    u=2**52
    a=min(ceil(F(u,x.H)),ceil(F(u,p))+ceil(F(u*ceilroot(p),r)))
    if r>=300**3:
        a=min(a,ceil(F(u*41,20*cube(r)**2))+ceil(F(4*u,p)))
    s=isqrt(r<<32)
    return ceilroot(ceil(F(a<<60,s)))


def read(src,verbose=False):
    rows={}
    bins={}
    total=Counter()
    mat=[F(0)]*4
    seen=False
    for row in src.splitlines():
        name,*f=row.split()
        v=tuple(map(int,f))
        if name=='row':
            rows[v[0]]=v[1:]
        elif name=='input':
            lo,hi,n,b,g=v
            assert g==GRID
            seen=True
        elif name=='bucket':
            k,z,w,e,y=v
            total.update(rows=z,pairs=w+e+y,one=e,proper=y)
        else:
            assert name=='cell'
            k,mode,i,j,*c=v
            assert v[:4] not in bins and len(c)==4
            bins[v[:4]]=tuple(c)
            I=F(4,3)**(i+(k<=1))*2**j*(mode+1)
            for t,r in enumerate(c):
                mat[t]+=I*F(r,GRID if t<3 else ROOT)
    assert seen and total['rows']==n and total['pairs']==b
    if verbose:
        print(lo,hi,'row,pair,all gcd removed,some removed',n,b,total['one'],total['proper'])
        print('flat,raw,pos,non up x1e15',*[ceil(v*10**15) for v in mat])
    return rows,bins


def grid(exe,limit):
    s=check_output([exe,'3',str(limit),'dump'],text=True)
    rows,obs=read(s)
    wanted=defaultdict(lambda:[0]*4)
    groups=defaultdict(list)
    z=lines=0
    def key(k,mode,m):
        return (band(k),mode,sum(v<=31 for v in fac(m)),sum(v>31 for v in fac(m)))
    # For these tiny primes obtain angular data by reading *all* roots.
    for p,h,g,q in panel(limit):
        x=Cell(h,g)
        H,G,T,A,B,w=rows[p]
        assert (H,G,T)==(h,g,q) and (h,g)==fk.periods(p)
        assert w==weight(p,x)
        assert gcd(A,B,x.r)==1 and 0<=A<x.r and 0<=B<x.r
        assert pow(9,x.L*A,p)==pow(25,x.L*B,p)
        if x.r<=500:
            low={(a,b) for a in range(x.r) for b in range(x.r)
                 if pow(9,x.L*a,p)==pow(25,x.L*b,p)}
            assert low=={(a*A%x.r,a*B%x.r) for a in range(x.r)}
            lines+=1
        z+=1
        v=groups[q]
        for t in range(len(v)+1):
            if t==len(v):
                y,C,D,s=(x,A,B,w)
                mode=0
            else:
                y,C,D,s=v[t]
                mode=1
            u,vv=gcd(x.m,y.m),gcd(x.n,y.n)
            d=gcd(x.r,y.r)
            a=gcd(abs(A*D-B*C),d)
            ij=key(q,mode,lcm(x.r,y.r))
            # The positive upper uses I(r_p)*I(r_q)/I(a), with multiplicity of primes.
            def index(m):
                n=Counter(fac(x.r).keys())+Counter(fac(y.r).keys())-Counter(fac(m).keys())
                return (band(q),mode,sum(z for l,z in n.items() if l<=31),sum(z for l,z in n.items() if l>31))
            assert index(d)==ij
            wanted[ij][0]+=ceil(F(GRID*d,x.D*y.D))
            raw=ceil(F(GRID*a,x.D*y.D))
            wanted[ij][1]+=raw
            wanted[index(a)][2]+=raw
            wanted[index(lcm(u,vv))][3]+=ceil(F(w*s*ceilroot((u*vv)<<48),1<<56))
        v.append((x,A,B,w))
    assert z==len(rows) and {k:tuple(t) for k,t in wanted.items()}==obs
    print("grid",z,lines,len(obs),'PASS')


@cache
def coeff(d):
    return sum(F(t*(d//k),inflation(d//k)) for k,t in subset_products(d))


def complete(exe,limit):
    rows,_=read(check_output([exe,'3',str(limit),'dump'],text=True))
    sums=defaultdict(F)
    energy=F(0)
    slots=defaultdict(list)
    tested=0
    for p,(h,g,q,A,B,w) in rows.items():
        x=Cell(h,g)
        for d in divisors(x.r):
            # Directly choose lexicographically first primitive representative of angle.
            theta=min((A*j%d,B*j%d) for j in range(1,d+1) if gcd(d,j)==1)
            sums[q,d,theta]+=F(inflation(x.r),x.D)
        # Literal low trace, requiring the squared equation (includes any signed zero).
        trace=Counter()
        for a in range(x.h):
            for b in range(x.g):
                if pow(9,a,p)==pow(25,b,p):
                    trace[a%x.m,b%x.n]+=1
        assert sum(trace.values())*x.D==h*g
        for c in fk.CLASSES:
            hits=fk.fibre(p,c,0)
            assert not hits or len(hits)==sum(trace.values())
            for a,b in hits:
                assert pow(9,2*a+c[0],p)==pow(25,2*b+c[1],p)
        slots[q].append((x,A,B,trace))
        for y,C,D,t in slots[q]:
            shared=gcd(x.r,y.r)
            u,v=gcd(x.m,y.m),gcd(x.n,y.n)
            a=gcd(A*D-B*C,shared)
            hits=sum(n*t0 for (i,j),n in trace.items() for (k,l),t0 in t.items()
                     if (i-k)%u==0 and (j-l)%v==0)
            haar=F(u*v*hits,x.h*x.g*y.h*y.g)
            assert haar==F(a,x.D*y.D)
            assert coeff(a)>0
            assert F(a,inflation(a))==sum(coeff(d) for d in divisors(a))
            energy+=(1+(trace is not t))*multiplier(q)*F(a*inflation(x.r)*inflation(y.r),x.D*y.D*inflation(a))
            tested+=1
    assert sum(multiplier(q)*coeff(d)*v*v for (q,d,_),v in sums.items())==energy
    print('literal all signed zero classes, trace pairs, positive norm PASS',len(rows),tested,len(sums))


if __name__=='__main__':
    assert __debug__
    exe,*paths=sys.argv[1:]
    cap=F(52828429886,10**12)
    assert cap**2>F(2790843004144,10**15)
    assert (cap+F(1569,10000))**2<F(43987,10**6)
    grid(exe,4000)
    complete(exe,500)
    for path in paths:read(Path(path).read_text(),True)

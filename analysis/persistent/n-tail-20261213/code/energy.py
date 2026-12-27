#!/usr/bin/env python3
"""From here: python3 -I -B code/energy.py test .work/exterior ; python3 -I -B code/energy.py bounds .work/ex20.txt"""
from collections import Counter,defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import ceil,gcd,isqrt,lcm,prod
from pathlib import Path
from subprocess import check_output
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"wave4"/"tools"))
import fibrekit as fk


@cache
def fac(n):
    return fk.factorize(n)


@cache
def divisors(n):
    v=[1]
    for q,a in fac(n).items():
        v=[x*q**j for x in v for j in range(a+1)]
    return tuple(sorted(v))


@cache
def subset_products(n):
    v=[(1,1)]
    for q in fac(n):
        v.extend([(t*q,-b) for t,b in v])
    return tuple(v)


def delta(q):
    return F(1,4) if q<=31 else F(1,2)


@cache
def inflation(r):
    return prod((1-delta(q))**(-1) for q in fac(r))


@cache
def multiplier(ell):
    return 1/(4*delta(ell)*(1-delta(ell)))


def strip(h,q):
    while h%q==0: h//=q
    return h


def band(q):
    return sum(q>v for v in [3,31,97,997,9973])


@dataclass(frozen=True)
class Cell:
    h:int
    g:int
    def __post_init__(self):
        D=lcm(self.h,self.g)
        ell=max(fac(D))
        r=strip(D,ell)
        obj=dict(ell=ell,D=D,H=max(self.h,self.g),m=strip(self.h,ell),
                 n=strip(self.g,ell),r=r,L=D//r)
        for k,v in obj.items(): object.__setattr__(self,k,v)


def fee(x,y):
    if x.ell!=y.ell: return 0
    i=inflation(lcm(x.r,y.r))*multiplier(x.ell)
    u,v=gcd(x.m,y.m),gcd(x.n,y.n)
    A,B=max(x.h//u,x.g//v),max(y.h//u,y.g//v)
    c=min(F(u*v,x.H*y.H),F(1,x.H*B),F(1,y.H*A))
    assert c==F(1,max(x.H*B,y.H*A))
    if x==y: assert c==F(1,x.H*x.L)
    return i*c


def direct(cells):
    return sum(a*b*fee(x,y) for x,a in cells.items() for y,b in cells.items())


def steps(cells):
    # Signed expression, always on a *finite* collection of native cells.
    accum=defaultdict(Counter)
    for x,num in cells.items():
        wt=F(num,x.H)*inflation(x.r)
        for d in divisors(x.m):
            for e in divisors(x.n):
                cap=min(F(x.H*d,x.h),F(x.H*e,x.g))
                for (a,_),(b,_),(f,_) in product(subset_products(x.m//d),subset_products(x.n//e),subset_products(x.r)):
                    if gcd(f,d*e)>1: continue
                    accum[x.ell,d,e,a,b,f][cap]+=wt
    val=0
    for (ell,d,e,a,b,f),counts in accum.items():
        coef=multiplier(ell)/inflation(d*e)*(-1)**(len(fac(a))+len(fac(b))+len(fac(f)))
        coef*=prod(delta(q) for q in fac(f))
        levels=sorted(counts)
        s=sum(counts.values())
        prev=0
        for t in levels:
            val+=coef*(t-prev)*s*s
            prev=t
            s-=counts[t]
        assert s==0
    return val


def ceilroot(n):
    return isqrt(n-1)+1


@cache
def root_weight(x):
    return ceilroot(((1<<96)-1)//isqrt(x.H*x.H*x.h*x.g)+1)


def root_term(x,y,u,v):
    # Finite dyadic charge before inflation, rounded up.
    return ((root_weight(x)*root_weight(y)*ceilroot((u*v)<<48)-1)>>56)+1


def bounds(path=None,src=None,show=False):
    lines=Path(path).read_text().splitlines() if src is None else src.splitlines()
    total=defaultdict(lambda:[F(0)]*7)
    nb=nc=0
    big=[]
    schur=schur_lower=0
    tab={}
    for row in lines:
        parts=row.split()
        if parts[0]=="input":
            lo,hi,np,nc2,unit,eg=map(int,parts[1:7])
            assert parts[-1] in ("direct","dump") and unit==10**19 and eg==10**15
        if parts[0]=="band":
            k,n,rounds,mx,z=map(int,parts[1:])
            big.append((n,rounds,mx))
            schur+=F(z,eg)*(F(4,3) if k<=1 else 1)
        if parts[0]=="schur_floor":
            k,z=map(int,parts[1:])
            schur_lower+=F(z,eg)*(F(4,3) if k<=1 else 1)
        if parts[0]!="bin": continue
        k,a,b,t,s,v,w,r=map(int,parts[1:])
        assert (k,a,b,t) not in tab and s>=0 and r>=0 and w>=v>=0
        tab[k,a,b,t]=(s,v,w,r)
        mult=F(4,3)**(a+(k<=1))*2**(b+t)
        fees=(F(v,unit),F(v+s,unit),F(w,unit),F(w+s,unit),F(r,2**64),F((v+s)*(t==0),unit),F((v+s)*t,unit))
        for i,value in enumerate(fees): total[k][i]+=mult*value
        if t: nc+=s
        else: nb+=s
    assert len(big)==6 and nb==np==sum(x for x,y,z in big) and nc==nc2
    cost=[sum(v[i] for v in total.values()) for i in range(7)]
    assert cost[0]<=cost[1] and cost[0]<=min(cost[4],cost[2]) and cost[2]<=cost[3] and cost[2]<=schur and schur_lower<=schur
    if show:
        print("exclusive lo, inclusive hi, count, rounds, ordered distinct",lo,hi,nb,sum(y for x,y,z in big),2*nc)
        print("floors and ceilings in 10^-15: B lo,hi; lcm lo,hi; tensor hi; diag hi; pair hi")
        def asints(row):
            return [v*eg//1 if i in (0,2) else ceil(v*eg) for i,v in enumerate(row)]
        for k in range(6): print(k,*big[k],*asints(total[k]))
        print("all",*asints(cost),"Schur bounds",eg*schur_lower//1,ceil(eg*schur))
    return cost,tab,schur


def window(exe,lo,hi):
    raw=check_output([str(exe),str(lo),str(hi),"dump"],text=True)
    cost,tab,schur=bounds(src=raw)
    data=[list(map(int,s.split()[1:])) for s in raw.splitlines() if s.startswith("prime ")]
    ps=[p for p in fk.inert_primes(7,hi) if p>lo]
    assert ps==[row[0] for row in data]
    cells=Counter()
    groups=defaultdict(list)
    partial=defaultdict(lambda:[0]*4)
    mass=Counter()
    for p,h,g,ell,m,n,r in data:
        assert (h,g)==fk.periods(p) and ell==fk.top_prime(p)
        x=Cell(h,g)
        assert (x.ell,x.m,x.n,x.r)==(ell,m,n,r)
        mass[ell,r]+=F(r,x.H)
        cells[x]+=1
        row=groups[ell]
        for t,y in [(0,x)]+[(1,y) for y in row]:
            joint=fac(lcm(r,y.r))
            nh=sum(q<=31 for q in joint)
            b=band(ell)
            c=fee(x,y)/inflation(lcm(r,y.r))/multiplier(ell)
            vals=partial[b,nh,len(joint)-nh,t]
            vals[0]+=1
            vals[1]+=10**19*c//1
            vals[2]+=10**19*gcd(r,y.r)//(x.H*y.H)
            u,v=gcd(x.m,y.m),gcd(x.n,y.n)
            jr=fac(lcm(u,v))
            hd=nh+sum(q<=31 for q in fac(gcd(r,y.r)) if q not in jr)
            td=len(joint)-nh+sum(q>31 for q in fac(gcd(r,y.r)) if q not in jr)
            rt=root_term(x,y,u,v)
            partial[b,hd,td,t][3]+=rt
            fourth=F(u*u*v*v,x.H**2*x.h*x.g*y.H**2*y.h*y.g)
            assert c**4<=fourth<=F(rt,2**64)**4
        row.append(x)
    assert {k:tuple(v) for k,v in partial.items()}==tab
    sch=0
    for (ell,r),A in mass.items():
        # Independent exact row sum using geometric series over every lower prime.
        if ell>400: continue
        z=1
        for q in fk.primes_upto(ell-1):
            if q==2: continue
            d=fac(r).get(q,0)
            z*=sum(F(inflation(q**max(i,d)),q**max(i,d)) for i in range(d+1))+F(inflation(q),q**d*(q-1))
        sch+=multiplier(ell)*A*A*z
    assert sch<=schur
    if hi<=2000:
        exact=direct(cells)
        assert exact==steps(cells) and cost[0]<=exact<=cost[1]
    print("periods, signed sums where hi<=2000, integer grids PASS",lo,hi,len(ps),len(groups))


if __name__=="__main__":
    assert __debug__
    if sys.argv[1]=="bounds":
        for name in sys.argv[2:]: bounds(path=name,show=True)
    elif sys.argv[1]=="test":
        for lo,hi in [(3,7),(3,500),(3,2000),(500,8000),(10000,30000)]:
            window(Path(sys.argv[2]),lo,hi)
    else: raise ValueError("bounds files... | test executable")

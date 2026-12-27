#!/usr/bin/env python3
"""Here: python3 -I -B code/anchor_dual.py .work/anchor code/receipts/dual2b.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import ceil,gcd,isqrt,lcm
from pathlib import Path
import subprocess,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from anchor import I,base,kappa,band,sq,show,rnd,row,parse,weights,limit,safety
from energy import Cell,fk,strip


def count(x,p):
    return max(gcd(x.h,x.g),min(x.h,x.g,x.h*x.g//p+isqrt(p-1)+1))


def entries(cells):
    for p,x in cells:
        q=x.ell
        n=[a for a in (x.h,x.g) if a%q==0]
        assert len(n)>0
        K=count(x,p)
        for i,v in enumerate([x.h,x.g]):
            if v%q:continue
            m=strip(v,q)
            yield p,x,i,v,m,K,len(n)


def weight(x,i,m,k,z,upper):
    j=(x.g,x.h)[i]
    t=k<<88
    v=isqrt(t//j)
    assert v*v*j<=t<(v+1)**2*j
    return rnd(F(v+(upper and v*v*j<t),z<<44)*I(x.r)/I(m),44,upper)


def grid(cells,upper):
    c=Counter()
    stats=Counter()
    d=Counter()
    for p,x,i,v,m,k,z in entries(cells):
        c[v,i]+=weight(x,i,m,k,z,upper)
        if i==0 or x.h!=x.g:stats[v]+=1
    for v in stats:
        q=max(fk.factorize(v))
        m=strip(v,q)
        r=rnd(c[v,0]**2+c[v,1]**2,54,upper)
        d[band(q)]+=rnd(2*kappa(q)*row(q,m,upper)*r/((q-1)*(v//m)),62,upper)
    return d,stats


def window(program,lo,hi):
    head,data=subprocess.check_output([program,str(lo),str(hi),'dual'],text=True).split('\n',1)
    cells=[(p,Cell(*fk.periods(p))) for p in fk.inert_primes(7,hi) if p>lo]
    a,b,n,bands=parse(data)
    two=sum(x.h!=x.g and x.h%x.ell==x.g%x.ell==0 for p,x in cells)
    assert (lo,hi,n)==(a,b,len(cells)+two) and head==f'dual {len(cells)} {two}'
    lower,stats=grid(cells,False);upper,_=grid(cells,True)
    for k,p,q,g,d,m,s,a,b in bands:
        xs=[x for _,x in cells if band(x.ell)==k]
        t={u:z for u,z in stats.items() if band(max(fk.factorize(u)))==k}
        assert (p,q,g,d,m,s)==(sum(t.values()),len({x.ell for x in xs}),len(t),sum(v>1 for v in t.values()),max(t.values(),default=0),sum(x.h==x.g for x in xs))
        assert (lower[k]*2**62,upper[k]*2**62)==(a,b)
    print("dual brackets PASS",lo,hi,n,two)


def compare(cells):
    totals=Counter()
    rates=Counter()
    entries0=list(entries(cells))
    for p,x,i,v,m,k,z in entries0:
        q=x.ell
        W=F(k,x.h*x.g)
        assert F(1,x.D)<=W<=F(1,x.H)
        h=weight(x,i,m,k,z,True)
        assert h**2>=v*W*(I(x.r)/I(m)/z)**2
        totals[q,i,m]+=h*m/v
        for t,y,j,w,u,a,b in entries0:
            if i!=j or q!=y.ell:continue
            V=F(a,y.h*y.g)
            s=weight(y,j,u,a,b,True)
            d=gcd(m,u)
            first=kappa(q)*I(lcm(x.r,y.r))*min(W*d/w,V*d/v)/(z*b)
            last=kappa(q)*I(lcm(m,u))*h*s/(lcm(m,u)*(v//m)*(w//u))
            assert first<=last
            rates[q,i]+=last
    tab=Counter()
    schur=Counter()
    for (q,i,m),v in totals.items():
        schur[q,i]+=kappa(q)*row(q,m,True)*v*v
        for (r,j,u),w in totals.items():
            if (q,i)==(r,j):tab[q,i]+=kappa(q)*I(lcm(m,u))*v*w/lcm(m,u)
    assert rates==tab and all(rates[key]<=schur[key] for key in rates)
    print("dual same-axis estimate PASS",len(cells))


def fibre_test():
    # For the standard reference h,g check each c and all possible targets, including 0.
    n=0
    for p in fk.inert_primes(7,500):
        x=Cell(*fk.periods(p))
        for c,d in fk.CLASSES:
            totals=Counter((a+b)%p for a in [pow(3,c+2*j,p) for j in range(x.h)]
                           for b in [pow(5,d+2*j,p) for j in range(x.g)])
            assert totals[0] in (0,gcd(x.h,x.g))
            assert max(totals.values())<=count(x,p)
            n+=len(totals)
    print("all nonempty fibres PASS",n)


def read(file):
    head,data=Path(file).read_text().split('\n',1)
    lo,hi,n,bands=parse(data)
    assert head.startswith('dual ') and sum(map(int,head.split()[1:]))==n
    print(head,lo,hi,n)
    lower=upper=actual=F(0)
    for k,p,q,g,d,m,s,a,b in bands:
        U=F(b,2**62)
        lower+=weights[k]*F(a,2**62)
        upper+=weights[k]*U
        actual+=(base[k]+sq(U))**2
        print(k,p,q,g,d,m,s,show(U,15),show(weights[k]*U,15))
    print("weighted",int(lower*10**15),ceil(upper*10**15),"direct",show(actual),"linear",show(safety+upper))
    return upper


if __name__=="__main__":
    assert __debug__
    for lo,hi in [(3,7),(3,500),(3,5000),(100,3700),(50000,55000)]:
        window(sys.argv[1],lo,hi)
    for hi in (500,2000):
        compare([(p,Cell(*fk.periods(p))) for p in fk.inert_primes(7,hi)])
    fibre_test()
    for path in sys.argv[2:]:read(path)

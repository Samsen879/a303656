#!/usr/bin/env python3
"""After PREFIX.md expansion: python3 -I -B code/native_height.py .work/native200.csv 200001"""
from collections import Counter,defaultdict
from csv import reader
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,divisors,fac,fk
from native_check import charge,read


def cap(W,D,Y):
    # Lower bounds on the distinct eligible inert prime factors, then one extra factor if parity forces it.
    assert W>=1 and W%2
    m=(Y-1)//(2*D)+1
    if m%2==0: m+=1
    u=1+2*D*m
    r,n,ans=1,0,0
    while r<=W:
        if (1 if n%2==0 else 3)==W%4 or r*u<=W: ans=n
        r*=u+4*D*n
        n+=1
    return ans


def project(J,D,a):
    # Divisors increasing on a single signed axis, so already removed = proper order.
    m=J
    for d in divisors(D):
        for sign in (-1,1):
            if m==1:return
            w=gcd(m,pow(sign*a,d,m)-1)
            if w==1:continue
            assert m%w==0 and gcd(w,m//w)==1
            yield d,sign,w
            m//=w
    assert m==1


def heights(J,D,Y):
    table={}
    for h,s,u in project(J,D,3):
        for g,t,w in project(u,D,5):
            assert lcm(h,g)==D
            assert not (h,g,s,t) in table
            b=cap(w,D,Y)
            if D%3==0 and s==1: b=0
            if D%5==0 and t==-1:b=0
            table[h,g,s,t]=w,b
    assert prod(w for w,b in table.values())==J
    return table


def cyclo(n,x):
    v={}
    for d in divisors(n):
        a=x**d-1
        for e in divisors(d):
            if e<d:
                assert a%v[e]==0
                a//=v[e]
        v[d]=a
    return v[n]


def toy():
    # All p>=7 (inert and split); first form primitive products without using p orders.
    for D in range(1,382,2):
        J=gcd(9**D-1,25**D-1)
        for q in fac(D):
            old=gcd(9**(D//q)-1,25**(D//q)-1)
            while (w:=gcd(old,J))>1:J//=w
        while gcd(J,120)>1:J//=gcd(J,120)
        tab=heights(J,D,5)
        for h in divisors(D):
            for g in divisors(D):
                if lcm(h,g)!=D:continue
                for s in (-1,1):
                    for t in (-1,1):
                        W=gcd(J,cyclo(h,3*s),cyclo(g,5*t))
                        assert tab.get((h,g,s,t),(1,0))[0]==W
        for (h,g,s,t),(w,b) in tab.items():
            true=sum(fk.is_inert(p) for p in fac(w))
            assert true<=b
    # Repeated factors, including parity mismatch and mixed split/inert products.
    for D in (1,3,5,7,11,15,21):
        for Y in (5,500,1000):
            p=[x for x in range(1+2*D,3000,2*D) if x>Y and fac(x)=={x:1}]
            for j in range(1,min(11,len(p))):
                for a in (1,2,3):
                    W=prod(p[:j])**a
                    assert sum(x%4==3 for x in p[:j])<=cap(W,D,Y)
    print("toy signed values, primitive projection and parity PASS")


def main(path,limit):
    raw=read(path,limit)
    with open(path) as f:
        rows=reader(f)
        next(rows)
        data={int(D):int(n) for D,n in rows}
    for Y in [10**7,160000000,400000000]:
        upper,exact=Counter(),Counter()
        vals={}
        stop=limit
        for D,J in data.items():
            if D>stop:continue
            # Use the independent trial factor table only to increase the threshold.
            if Y>10**7:
                for p,(x,e) in raw.items():
                    if x.D==D and p<=Y:
                        assert J%p**e==0
                        J//=p**e
            for (h,g,s,t),(w,b) in heights(J,D,Y).items():
                x=Cell(h,g)
                assert x.D==D
                upper[x]+=b
                vals[x,s,t]=w,b
        bysign=defaultdict(list)
        for p,(x,e) in raw.items():
            if p<=Y or x.D>stop:continue
            s=1 if pow(3,x.h,p)==1 else -1
            t=1 if pow(5,x.g,p)==1 else -1
            bysign[x,s,t].append((p,e))
            if p%4==3:
                exact[x]+=1
                assert (x.D%3 or s==-1) and (x.D%5 or t==1)
        assert vals.keys()==bysign.keys()
        for key,v in bysign.items():
            w,b=vals[key]
            assert prod(p**e for p,e in v)==w
            assert b>=sum(p%4==3 for p,e in v)
        surplus=upper-exact
        assert not (exact-upper)
        print("Y,D,products,cells | exact vs height | surplus",Y,stop,len(vals),len(+upper),
              sum(exact.values()),sum(upper.values()),surplus)
        print("height fees x10^18 up",*[ceil(z*10**18) for z in charge(+upper)])
        if limit==200001: assert not surplus


if __name__=="__main__":
    assert __debug__
    toy()
    main(sys.argv[1],int(sys.argv[2]))

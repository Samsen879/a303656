#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/square_cover.py"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk, root, points

X=10**11
used=set()
stats=Counter()
digest=sha256()


def pool(d,sign):
    p=X+1+(-X)%d
    while p%60!=(47 if sign<0 else 59):
        p+=d
    for p in range(p,2*X+1,60*d):
        if p in used or not fk.is_inert(p):
            continue
        if any((l**a)**1000>X**453 for l,a in fk.factorize(p-1).items()):
            continue
        if min(fk.periods(p))**100 <= p**49:
            continue
        assert pow(3,(p-1)//2,p)==1 and pow(5,(p-1)//2,p)==sign%p
        used.add(p)
        yield p,root(p,d)


def brief(p,x,y,z):
    digest.update(f"{p},{x},{y},{z}\n".encode())
    stats["rows"]+=1


def first(q,m):
    hits=set()
    seeds=pool(q,-1)
    for t in range(1,m+1):
        p,w=next(seeds)
        x,y=pow(w,t,p),p-w
        h,g,cells=points(p,(0,1),0,(x,y))
        assert h==g==q
        actual={(2*a%q,(2*b+1)%q) for a,b in cells}
        assert actual=={(a,a*t%q) for a in range(q)}
        hits.update(actual)
        brief(p,x,y,0)
    seeds=pool(q,1)
    for t in range(1,q):
        p,w=next(seeds)
        z=(1+pow(w,t,p))%p
        assert z
        h,g,cells=points(p,(0,1),z,(w,w))
        actual={(2*a%q,(2*b+1)%q) for a,b in cells}
        assert h==g==q and actual=={(0,t),(t,0)}
        vals=Counter((pow(w,i,p)+pow(w,j,p))%p for i,j in product(range(q),repeat=2))
        assert max(vals.values())==2 and 0 not in vals
        hits.update(actual)
        brief(p,w,w,z)
    slopes=tuple(range(m+1,q))
    remain=set(product(range(q),repeat=2))-hits
    assert remain=={(a,a*s%q) for s in slopes for a in range(1,q)}
    price=(F(m,q)+F(2*(q-1),q*q))**2+(q-1)*(F(2,q**3)-F(4,q**4))
    print("gate",q,"hit",len(hits),"cost",price)
    return slopes,price


def terminal(q0,q1,s0,s1,z,full):
    R=q0*q1
    d=R*z
    s=s0+q0*((s1-s0)*pow(q0,-1,q1)%q1)
    assert s%q0==s0 and s%q1==s1 and gcd(R,s)==1
    new=set()
    seeds=pool(d,-1)
    for k in range(z+1):
        u,v=(1,k) if k<z else (0,1)
        p,w=next(seeds)
        x,y=pow(w,z*s+R*v,p),p-pow(w,z+R*u,p)
        h,g=fk.order(x*x%p,p),fk.order(y*y%p,p)
        assert (h,g)==(R*(z if v else 1),R*(z if u else 1))
        assert max(h,g)==lcm(h,g)==d
        # Distinct powers check the complete line via its two CRT factors.
        assert pow(x,1,p)*pow(p-y,-s,p)%p==pow(w,R*(v-u*s),p)
        assert pow(x,z,p)==pow(p-y,s*z,p)
        assert pow(x,R*u,p)==pow(p-y,R*v,p)
        col={(a,a*v%z) for a in range(z)} if u else {(0,b) for b in range(z)}
        assert len(col)==z
        new.update(col)
        if full or k in (0,1,z-1,z):
            _,_,cells=points(p,(0,1),0,(x,y))
            lift={((2*a+i*h)%d,(2*b+1+j*g)%d) for a,b in cells
                   for i in range(d//h) for j in range(d//g)}
            assert len(lift)==d and all((b-a*s)%R==0 and (a%z,b%z) in col
                                        for a,b in lift)
            stats["whole lifts"]+=1
            stats["zero points"]+=len(lift)
        brief(p,x,y,0)
    assert len(new)==z*z
    stats["terminals"]+=1
    stats["low inputs"]+=(q0-1)*(q1-1)
    stats["blocks"]+=z*z
    return F((z+1)**2,R*z*z)


def recursion():
    # Lost fraction for a single discounted depth in the high-prime schedule.
    for k in range(7):
        f=F(99,100)
        for _ in range(k):
            a=f
            f=a*a+2*(1-a)*f
        assert 1-f==F(1,100)**(2**k)
        stats["isolated discounts"]+=1


if __name__=="__main__":
    q0,q1=7,11
    L,c=first(q0,1)
    M,d=first(q1,2)
    zs=iter(q for q in fk.primes_upto(1000) if q>q1)
    e=F()
    for j,(s0,s1) in enumerate(product(L,M)):
        e+=terminal(q0,q1,s0,s1,next(zs),j<2)
    assert stats["low inputs"]==len(L)*len(M)*(q0-1)*(q1-1)
    assert stats["low inputs"] < (q0*q1)**2
    assert c+d+4*e>1
    assert stats["rows"]==len(used)
    print("B",float(c+d),"+ f_2 *",float(e),"bare",float(c+d+e))
    print("primes",len(used),min(used),max(used),"SHA256",digest.hexdigest())
    recursion()
    print(dict(stats),"PASS")

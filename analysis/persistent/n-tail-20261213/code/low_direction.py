#!/usr/bin/env python3
"""Here: python3 -I -B -S code/low_direction.py"""
from math import gcd, isqrt, prod, lcm
from collections import defaultdict,Counter
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk, fac, divisors
from angle_moment import key, J
from rms_window import log,lift

def check_lattice(R,d,x,y,rows,Q,c):
    g=gcd(x,y,d); t=d//g
    W=isqrt(2*R)
    dirs=sorted((i*i+j*j,i,j) for i in range(-W,W+1) for j in range(-W,W+1)
              if 0<i*i+j*j<=2*R and (x*j-y*i)%d==0)
    a,u,v=dirs[0]
    assert a<=2*t
    if a*R<t*t:
        c["thin"]+=1
        points=[(u*k,v*k) for k in range(1,R//t+1)]
    else:
        c["wide"]+=1
        assert len(dirs)*t<=100*R
        points=[(i,j) for _,i,j in dirs]
    total=prod(p for p,r in rows)
    for p,r in rows:
        assert r%t==0
        if a*R<t*t:
            assert pow(9,Q*u*(r//t),p)==pow(25,Q*v*(r//t),p)
        assert any(pow(9,Q*i,p)==pow(25,Q*j,p) for i,j in points)
        c["assign"]+=1
    assert (total.bit_length()*t)**2<=(1000*Q)**2*R**3

def orders(c):
    packs=defaultdict(list)
    for p in fk.inert_primes(5,1201):
        h,f=fk.periods(p);D=lcm(h,f)
        q=max(fac(D));Q=q**fac(D)[q];r=D//Q
        if r>55:continue
        packs[q,Q].append((p,r));c["p"]+=1
    for (q,Q),rows in packs.items():
        R=max(r for p,r in rows)
        by=defaultdict(list)
        for p,r in rows:
            for d in divisors(r):
                line={(x,y) for x,y in product(range(d),repeat=2)
                      if pow(9,(Q*r//d)*x,p)==pow(25,(Q*r//d)*y,p)}
                assert len(line)==d
                for x,y in line:
                    by[d,x,y].append((p,r))
                    assert all((x*v-y*u)%d==0 for u,v in line)
        for (d,x,y),pack in by.items():
            check_lattice(R,d,x,y,pack,Q,c)
    for R,d,x,y in [(81,81,0,1),(55,45,1,1),(25,25,1,0),(75,15,0,3),(11,9,2,4)]:
        check_lattice(R,d,x,y,[],1,c)

def weight(r,x,y,pool):
    return sum((v for (i,j),v in pool[r].items() if (x*j-y*i)%r==0),F(0))

def moments(c):
    for L in [45,63,105]:
        rs=divisors(L);R=L
        def mk(r):
            uniq={key(r,i,j):(i,j) for i,j in product(range(r),repeat=2) if gcd(i,j,r)==1}
            assert len(uniq)==J(r)
            return {v:F(1+(2*v[0]+v[1])%9,11) for v in uniq.values()}
        pool={r:mk(r) for r in rs}
        B=sum(v*v/r for r in rs for v in pool[r].values())
        points=[(x,y,gcd(x,y,L),sum(weight(r,x,y,pool) for r in rs)) for x,y in product(range(L),repeat=2)]
        for l in rs:
            if l>35:continue
            for x,y in product(range(l),repeat=2):
                g=gcd(x,y,l)
                tot=F(0);sq=F(0)
                for r in rs:
                    d=gcd(l,r)
                    G=sum((x*j-y*i)%d==0 for i,j in pool[r])
                    assert G==J(r)//J(d//gcd(g,d))
                    # Conditional Haar weights and squared dual contributions.
                    sq+=F(d*d*G,r)
                    tot+=F(d,r)*sum((w for (i,j),w in pool[r].items() if (x*j-y*i)%d==0),F(0))
                assert tot*tot<=B*sq
                assert sq<=R*g*(1+sum(F(1,i) for i in range(2,R+1)))*len(divisors(l))
                c["prefix"]+=1
            table=defaultdict(F)
            for x,y,g,f in points:
                table[x%l,y%l]+=f*F(l*l,L*L)
            for (x,y),val in table.items():
                s=F(0)
                for r in rs:
                    d=gcd(l,r)
                    s+=F(d,r)*sum((w for (i,j),w in pool[r].items() if (x*j-y*i)%d==0),F(0))
                assert s==val
                c["crt"]+=1
        for M in [1,3,5,L]:
            for k in [1,2,3,6]:
                moment=sum(f**k for x,y,g,f in points if g<=M)/L**2
                assert moment**2<=(M*R*(1+L.bit_length())*len(rs)*B)**k
                c["mom"]+=1


def nonzero(c):
    packs=defaultdict(list)
    for p in fk.inert_primes(5,1103):
        h,g=fk.periods(p);D=lcm(h,g)
        q=max(fac(D));Q=q**fac(D)[q];r=D//Q
        a,b=h//gcd(h,Q),g//gcd(g,Q)
        if gcd(h,Q)==Q:x,y,i=a,b,0
        else:x,y,i=b,a,1
        t=gcd(h,g,Q)
        for d in divisors(r):
            w=x//gcd(x,d);v=y//gcd(y,d)
            packs[Q,t,i,d].append((p,r,w,v))
            if p>211:continue
            X=gcd(d,a);Y=gcd(d,b)
            assert lcm(X,Y)==d and h*g==X*Y*Q*t*w*v
            for par in fk.CLASSES:
                for z in range(1,p):
                    counts=Counter((aa%X,bb%Y) for aa,bb in fk.fibre(p,par,z))
                    for N in counts.values():
                        m=Q*t*w*v
                        assert N<=1+F(4*m,p) or (N-1)**3<=64*m
                        if p**3>(h*g)**2:assert N**3<=125*m
                        c["fixed nonzero"]+=1
                        c["different axes"]+=X!=Y
    for (Q,t,i,d),rows in packs.items():
        R=max(r for p,r,w,v in rows);U=1+R.bit_length()
        p0=sum((F(p.bit_length(),Q*w*w) for p,r,w,v in rows),F(0))
        p1=sum((F(p.bit_length(),t*v*v) for p,r,w,v in rows),F(0))
        p2=sum((F(p.bit_length(),Q*t) for p,r,w,v in rows),F(0))
        # ln p < bit_length(p), use generous constants also for singletons.
        assert p0<=8*d*U**2 and p1<=8*d*U**2 and p2*Q*d<=8*R**2
        assert p0*p1*p2*Q<=512*U**4*d*R*R
        for p,r,w,v in rows:
            assert (2**len(fac(r//d)))**3*d<=512*R
        c["holder"]+=1

def scales(c):
    for b in (40,41,70,512,1000,10**4):
        B=b-3*log(b);assert B>F(b,2)
        assert F(2,b)+log(33*b)-log(b)+F(33*b,33*b-1)<F(47,10)
        assert F(1,b*b)+log(2)<F(71,100)
        assert lift(F(47,20))+F(1,40)<F(12,5)
        assert lift(32)*F(3,5)>19
        assert lift(32)*F(6,5)>32
        c["interval"]+=1

def budget():
    new=F(1,10**8)
    assert F(999,1000)/4+F(1,25000)+new<F(1,4)
    assert F(1,6)+F(1,25000)+F(2,4*10**9)+new<F(167,1000)
    assert F(219,2000)+F(1,20)+F(167,1000)<F(1,3)
    assert F(1,25000000)+F(1,2**22)+6*new<100*new
    s=F(798137,10**6)+F(44,219)+F(17,10**6)+F(89,256000)+F(19,100000)+F(1,2**87)
    assert s<F(99961,10**5)
    print("budget upper 1e-14",s*10**14//1+1)

if __name__=='__main__':
    c=Counter();orders(c);print(dict(c),flush=True);moments(c);nonzero(c);scales(c);budget();print(dict(c))

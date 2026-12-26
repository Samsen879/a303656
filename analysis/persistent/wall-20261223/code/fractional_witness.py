#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/fractional_witness.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from witness_sparsity import fk, out, transform, phi

stat=Counter()


def image(q,x,y,mode):
    if mode==5:           # all but the common origin become horizontal
        return (x,y*pow(x,-1,q)%q) if x else (x,y)
    if mode==6:
        return (x*pow(y,-1,q)%q,y) if y else (x,y)
    return transform(q,x,y,mode)


def point(D,x,y,mode):
    a=b=0
    for q in fk.factorize(D):
        t=D//q
        r=t*pow(t,-1,q)
        u,v=image(q,x%q,y%q,mode)
        a+=r*u
        b+=r*v
    return a%D,b%D


def all_images():
    for q in (3,5,7,11,13):
        for mode in range(7):
            grid=set(product(range(q),repeat=2))
            assert {image(q,x,y,mode) for x,y in grid}==grid
            stat['permutations']+=1
    for D in (3,5,7,11,15,21,33,35,39,55,77,105):
        for mode in range(7):
            yield D,mode,[[point(D,x,s*x,mode) for x in range(D)]
                          for s in range(D) if gcd(s,D)==1]


def lift_counts():
    # Project the actual h by g table, including high q-adic digits.
    tabs={}
    for p in fk.inert_primes(7,239):
        h,g=fk.periods(p)
        d=lcm(h,g)
        for c in fk.CLASSES:
            zero=fk.fibre(p,c,0)
            assert len(zero) in (0,h*g//d)
            for d0 in fk.factorize(d):
                assert d%d0==0
            tabs[p,c]=(h,g,d,zero)
    for D,mode,lines in all_images():
        assert len(lines)==phi(D)
        for h,g,d,zero in tabs.values():
            d0=gcd(d,D)
            a,b=gcd(h,D),gcd(g,D)
            t=d//d0
            assert t==lcm(h//a,g//b)
            assert gcd(h,g)//gcd(gcd(h,g),D)<=t
            if gcd(gcd(h,g),D)==1:
                assert min(h,g)**2<=h*g<=D*t*t
                stat['no common block']+=1
            weights=Counter((2*i%a,(2*j+1)%b) for i,j in zero)
            assert all(count*t==(h//a)*(g//b) for count in weights.values())
            if not zero:
                continue
            n=sum((x%a,y%b) in weights for line in lines for x,y in line)
            mean=F(n,t*D*len(lines))
            assert mean<=F(2**len(fk.factorize(d0)),d)
            stat['conditional zero checks']+=1
            stat['nontrivial lifts']+=t>1 and n>0
            stat['prime powers']+=gcd(d0,t)>1 and n>0


def direct():
    # Exhaustive joint torus, with both a capped fractional score and
    # the union of ALL zero fibres of up to a specified relative period.
    labels=(7,11,19,31,43,71)
    D=105
    periods={p:lcm(*fk.periods(p)) for p in labels}
    M=lcm(D,*periods.values())
    nlines=phi(D)
    assert M==315 and nlines==48
    tab={}
    for p in labels:
        d=periods[p]
        r=pow(2,-1,d)
        for c in fk.CLASSES:
            tab[p,c]=[[out(p,c,x*r%d,(y-1)*r%d) for y in range(d)]
                       for x in range(d)]
    best=F()
    for mode in range(7):
        for mix in (False,True):
            numerator=Counter()
            budget=Counter()
            total=0
            for s in range(1,D):
                if gcd(s,D)!=1:
                    continue
                edges=[]
                for j,p in enumerate(labels):
                    c=fk.CLASSES[(s+j)%4]
                    d=periods[p]
                    # Integers in tenths. Targets are fixed across lifts.
                    w=(s*9+j*j+3)%11
                    z=tab[p,c][s%d][j%d] if mix and j%2 else 0
                    edges.append((p,c,z,w,d))
                    budget[p]+=w
                for x in range(D):
                    a,b=point(D,x,s*x,mode)
                    for X,Y in product(range(a,M,D),range(b,M,D)):
                        total+=1
                        hit=[(p,z,w,d//gcd(d,D)) for p,c,z,w,d in edges
                             if tab[p,c][X%d][Y%d]==z]
                        value=min(10,sum(w for p,z,w,t in hit))
                        numerator['score']+=value
                        stat['strict saturation']+=sum(w for p,z,w,t in hit)>10
                        for B in (1,2,3):
                            near=any(z==0 and t<=B for p,z,w,t in hit)
                            far=sum(w for p,z,w,t in hit if z==0 and t>B)
                            other=sum(w for p,z,w,t in hit if z)
                            assert value<=10*near+far+other
                            numerator[B,'near']+=near
                            numerator[B,'far']+=far
                            numerator[B,'other']+=other
            assert total==nlines*M*M//D
            score=F(numerator['score'],total*10)
            best=max(score,best)
            for B in (1,2,3):
                mass=F(sum(budget.values()),nlines*10)
                assert F(numerator[B,'far'],total*10)<=mass/B
                assert score<=F(numerator[B,'near'],total)+mass/B+F(numerator[B,'other'],total*10)
            stat['point checks']+=total
    print('joint modulus',M,'maximum score',best)


def nonzero():
    # One shared prime block, correlated input on exactly q distinct
    # points. Test all nonzero outputs on each image of a line.
    for p,q in ((781351,5209),(407707,5227),(408019,5231),(345379,5233)):
        assert fk.is_inert(p) and fk.is_prime(q) and q*q>=300**3
        h,g=fk.periods(p)
        assert gcd(h,g)%q==0
        d=lcm(h,g)
        assert gcd(q,d//q)==1
        r=d//q*pow(2*(d//q),-1,q)
        peak=0
        for c in fk.CLASSES:
            A=[pow(3,2*((x*r+2)%h)+c[0],p) for x in range(q)]
            B=[pow(5,2*(((y-1)*r+5)%g)+c[1],p) for y in range(q)]
            assert len(set(A))==len(set(B))==q
            for mode,s in product(range(7),(1,2,157,q-1)):
                vals=Counter((A[u]+B[v])%p for x in range(q)
                             for u,v in [image(q,x,x*s%q,mode)])
                vals.pop(0,None)
                m=max(vals.values(),default=0)
                assert (F(m)-F(4*q*q,p))**3<=F(41,20)**3*q*q
                peak=max(peak,m)
                stat['nonzero lines']+=1
                stat['nonzero outputs']+=len(vals)
        print('q,p,peak nonzero count',q,p,peak)
    for v in (F(1,10**3),F(1,10**6),F(1,10**9)):
        u=v/12
        assert 2*u+F(3,4)*v<F(23,10)*v
        assert F(23,10)+F(1,5)+F(1,15)==F(5,2)+F(8,120)
        assert u/3 < v/15 and F(215,100)*v+u/3<F(1,2)


if __name__=='__main__':
    lift_counts()
    direct()
    nonzero()
    print(dict(stat),'PASS')

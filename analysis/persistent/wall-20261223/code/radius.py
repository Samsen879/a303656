#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/radius.py"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from signed_height import phi
from twin_panel import candidates,cells,Q


def rays(R):
    return [(i,j) for i in range(R+1) for j in range(-R,R+1)
            if gcd(i,j)==1 and (i or j>0)]


def native():
    counts=Counter()
    for p in fk.inert_primes(7,263):
        h,g=fk.periods(p)
        D=lcm(h,g)
        counts['p']+=1
        counts['unequal']+=h!=g
        for R in range(1,isqrt((D-1)//2)+1):
            W=rays(R)
            assert len(W)*2>=R*R
            m=len(W)*phi(D)
            Z=[(i*t%D,j*t%D) for i,j in W for t in range(1,D) if gcd(t,D)==1]
            assert len(set(Z))==len(Z)==m
            for c,d in fk.CLASSES:
                pr=Counter(((x-c)*pow(2,-1,h)%h,(y-d)*pow(2,-1,g)%g)
                           for x,y in Z)
                assert max(pr.values())<=D**2//(h*g)
                counts['coefficients']+=len(Z)
                zhits=0
                for z in range(p):
                    pts=fk.fibre(p,(c,d),z)
                    mass=sum(pr[t] for t in pts)
                    assert mass*h*g<=len(pts)*D**2
                    counts['fibres']+=1
                    if z==0:
                        zhits=mass
                witnesses=sum(pow(9,i,p)==pow(25,j,p) for i,j in W)
                assert witnesses<=1
                assert zhits<=witnesses*phi(D)
                counts['zero']+=zhits>0
    print('native',sorted(counts.items()))


def example():
    # Everything lies in the same 257 x 257 torus.
    R=3
    W=rays(R)
    assert len(W)==16 and Q==257
    rejected={j*pow(i,-1,Q)%Q for i,j in W if i}
    assert len(rejected)==len(W)-1
    slopes=sorted(set(range(Q))-rejected)
    assert all(s and all((s*i+j)%Q for i,j in W) for s in slopes)
    omitted={(t*i%Q,t*j%Q) for i,j in W for t in range(1,Q)}
    assert len(omitted)==len(W)*phi(Q)==4096
    pool=list(candidates())
    assert len(pool)==4771
    cover=Counter()
    data=sha256()
    rows=0
    for (p,w),entry in zip(pool,[('line',s) for s in slopes]+
                          [('point',ij) for ij in sorted(omitted)]):
        kind,t=entry
        if kind=='line':
            s,z=t,0
        else:
            s=slopes[rows%len(slopes)]
            i,j=t
            z=(pow(w,s*i,p)-pow(w,j,p))%p
            assert z!=0
        assert fk.order(w,p)==Q and p%60==47 and fk.is_inert(p)
        pts=cells(p,w,s,(0,1),z)
        if kind=='line':
            assert pts=={x*Q+(x*s)%Q for x in range(Q)}
        else:
            assert pts=={i*Q+j}
        cover.update(pts)
        rows+=1
        data.update(f"{p},{w},{s},{z}\n".encode())
    assert len(cover)==Q**2 and rows==len(slopes)+len(omitted)
    assert sorted(Counter(cover.values()).items())==[(1,Q*Q-1),(len(slopes),1)]
    print('real labels in pool',len(pool),'used range',pool[0][0],pool[rows-1][0])
    print('ray count, lines, points, rows, covered',len(W),len(slopes),len(omitted),
          rows,len(cover))
    print('row sha256',data.hexdigest())


def margins():
    for j in (1,2,10,100,10000,10**6):
        for cap in (F(1,8),F(1,12)):
            gap=cap/(j+1)
            rho=cap-gap
            v=gap/100
            assert v<=F(".001")
            assert 2*rho+32*v < F(1,4)
            assert rho+9*v<F(1,4)-2*v
            assert 2*(F(1,4)-2*v)+F("2.2")*v<F(".5")
            assert 24-12-F("2.1")-F("1.5")>F("2.75")
            assert 24-18-F(".75")>F("2.75")
            assert -F(".5")+F("5.15")*v+3*F("3.75")*v<0
            assert 2*rho+25*v<F(1,2)-F("2.2")*v
            assert F("5.95")*v < rho+F("6.8")*v-v/10
            assert 2*rho+28*v < F(".25")-2*v-v/10
            assert F(".12")+2*rho+25*v < F(".383")-v/10
            assert F(".5")+2*rho+25*v < F(".8")-v/10
            if cap==F(1,12):
                assert 2*rho+25*v<F(1,6)-10*v
    print('margins PASS')


if __name__=='__main__':
    margins()
    native()
    example()
    print('PASS')

#!/usr/bin/env python3
"""Replay here: python3 -I -B -S code/order_blind.py"""
import csv
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk,points,root


def exponents():
    a=F(1,1000)
    assert F(1,2)-F("2.2")*a>F(".49")
    assert F("2.2")*(1+50*a)*a<F(".0024")
    assert F(".49")*(1-50*a)>F(1,4)+F(".003")
    assert F(1,6)-4*a>F(".1")
    assert F(1,12)>a*a
    assert (F(".9761")+F("1e-5"))**2<F(".955")


def composite():
    p=358667
    D=7*11*17
    w=root(p,D)
    s=310
    assert gcd(s,D)==1 and fk.order(w,p)==D
    fixed=changed=states=law=0
    for ell in (7,11,17):
        d=D//ell
        t=next(j for j in (1,2,3) if j!=s%ell)
        v=(s+(t-s)*pow(d,-1,ell)*d)%D
        assert v%d==s%d and v%ell==t
        for ax in (0,1):
            mult=(v*pow(s,-1,D) if not ax else s*pow(v,-1,D))%D
            z=(pow(w,s,p),-w%p)
            zz=(pow(w,v,p),-w%p) if not ax else (pow(w,s,p),-pow(w,mult,p)%p)
            assert z[1-ax]==zz[1-ax]
            for c in (0,1):
                for i in range(D):
                    j=((mult*(2*i+c)-c)*pow(2,-1,D))%D
                    assert j%d==i%d
                    assert pow(zz[ax],2*i+c,p)==pow(z[ax],2*j+c,p)
                    changed+=int(j!=i)
                    fixed+=int(j==i)
            for i in range(-10,11):
                for j in range(-10,11):
                    if not (i or j):
                        continue
                    e=D//gcd(D,s*i+j)
                    g=D//gcd(D,v*i+j)
                    assert e==g or e==ell*g or g==ell*e
                    assert fk.order(pow(zz[0],2*i,p)*pow(zz[1],2*j,p)%p,p)==g
                    law+=1
            # A common zero-line constraint reduced to ell, either reading direction.
            for c in fk.CLASSES:
                for x in range(ell):
                    assert sum((t*(2*x+c[0])-2*y-c[1])%ell==0 for y in range(ell))==1
                    assert sum((t*(2*y+c[0])-2*x-c[1])%ell==0 for y in range(ell))==1
                    states+=2
    print("composite",fixed,changed,"orders",law,"gates",states)


def threshold():
    q=257
    fn=Path(__file__).with_name("receipts")/"twin_panel.csv"
    assert sha256(fn.read_bytes()).hexdigest()==(
        "8a02dc591a7673dad1fa8bae582a297b52490c997a92e5820e5960a7f1da33a9")
    with fn.open() as fp:
        rs=[(int(row["p"]),int(row["w"])) for row in csv.DictReader(fp)]
    assert len(rs)==len({p for p,_ in rs})==768
    count=0
    for p,w in rs:
        assert fk.is_inert(p) and fk.order(w,p)==q
        assert len({pow(pow(w,j,p)-1,q,p) for j in range(1,q)})==q-1
        count+=q-1
    axes=[(i,0) for i in range(1,q)]+[(0,i) for i in range(1,q)]
    def check(k,t,ax):
        p,w=rs[k]
        s=k+1 if k<q-1 else 1
        z=0 if k<q-1 else (pow(w,axes[k-q+1][0],p)-pow(w,axes[k-q+1][1],p))%p
        u,v=pow(w,s,p),-w%p
        if ax==0:
            b=(pow(w,t,p),v)
        else:
            b=(u,-pow(w,s*pow(t,-1,q)%q,p)%p)
        assert b[1-ax]==(u,v)[1-ax]
        assert set(pow(b[ax],i,p) for i in range(0,2*q,2))==set(pow((u,v)[ax],i,p) for i in range(0,2*q,2))
        assert set(pow(b[ax],i,p) for i in range(1,2*q,2))==set(pow((u,v)[ax],i,p) for i in range(1,2*q,2))
        h,g,S=points(p,(0,1),z,b)
        assert h==g==q
        return {((2*i)%q,(2*j+1)%q) for i,j in S}
    neg=set()
    for k in range(len(rs)):
        neg.update(check(k,k+1 if k<q-1 else 1,k%2))
    assert len(neg)==q*q
    # Every subset of at most 255 fully queried rows has at most 255 surviving slopes.
    assert 1+255*(q-1)+768-255==65794<q*q
    assert 2*768<q*q and 1+256*(q-1)+768-256==q*q
    print("panel rows",len(rs),"difference classes",count,"covered",len(neg))
    for r in (0,31,127,255):
        # Expose first r slopes, hide the remaining axis chosen separately per row.
        pos=set()
        for k in range(len(rs)):
            t=k+1 if k<r else 1
            pos.update(check(k,t,(k*k+k//7)%2))
        assert len(pos)==1+max(1,r)*(q-1)+512
        print("expose",r,"old targets now hit",len(pos),"cap",1+max(1,r)*(q-2)+768)


if __name__=="__main__":
    assert __debug__
    exponents()
    composite()
    threshold()

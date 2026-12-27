#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/repair.py"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk, root
from signed_height import parts, primitive, cyclo, phi


def parameters():
    for j in (1,2,10,100,10**6):
        a=F(1,1000*j)
        v=a*a
        assert 3*a-(12+F("2.1")+F("1.5"))*v > F("2.75")*v
        assert 3*a-2*a-F(".75")*v > F("2.75")*v
        assert 2*F(1,8)+F("2.2")*v < F(1,2)
        assert -F(1,2)+F("5.15")*v+12*a<0
        assert 4*a+F("2.2")*v < 5*a
        assert F("5.95")*v < 8*a*(a-F("2.2")*v)
        assert 5*a < 42*a/8
        assert F(1,2)+4*a < F(2,3)-F(1,10)
        assert (1-50*a)*a/2 > v/10 and a-F("2.2")*v > a/2
        assert F(".5")+4*a < 1
        assert F(".12")+4*a < F(".385")-v/10
    assert F(8,9)<1 and F(1,8)+F(1,8)<F(2,5)
    print("parameter margins PASS")


def bases(p,s):
    n=(p-1)//2
    w=root(p,n)
    x=pow(3,n,p)*pow(w,s,p)%p
    y=pow(5,n,p)*w%p
    assert gcd(s,n)==1 and fk.order(x*x%p,p)==fk.order(y*y%p,p)==n
    assert pow(x,n,p)==pow(3,n,p) and pow(y,n,p)==pow(5,n,p)
    return x,y


def matches(p,base,W):
    x,y=base
    out={}
    for i,j in W:
        r=fk.order(pow(x,i,p)*pow(y,j,p)%p,p)
        e=r//gcd(2,r)
        if e<=19:
            out[(i,j),r]=p
    return out


def example():
    labels=list(fk.inert_primes(7,6079))
    assert labels[-1]==6079
    W=primitive(11)
    real=defaultdict(set)
    for p in labels:
        for key in matches(p,(3,5),W):
            real[key].add(p)
    old=defaultdict(set)
    for key in real:
        old[key].update(real[key])
    key=((5,-8),6)
    val=cyclo(*parts(*key[0]),6)
    assert val==prod(real[key])==152493027799
    assert sorted(real[key])==[7,31,103,1879,3631]
    fake={}
    def reassign(p,s):
        for key in old:
            old[key].discard(p)
        fake[p]=bases(p,s)
        new=matches(p,fake[p],W)
        for key in new:
            old[key].add(p)
        print("assigned",p,s,fake[p],"new matches",sorted(new))
    def check():
        excess=[]
        for w in W:
            a,b=parts(*w)
            for e in range(1,20,2):
                for r in (e,2*e):
                    target=w,r
                    cap=cyclo(a,b,r)
                    assert cap%prod(real[target])==0
                    if prod(old[target])>cap:
                        excess.append(target)
        return sorted(excess)
    assert not check()
    reassign(6079,812)
    over=check()
    assert over==[((-5,8),6),((5,-8),6)]
    assert sorted(real[key])[-1]==3631
    reassign(3631,13)
    assert check()==over
    reassign(1879,13)
    assert not check()
    assert prod(old[key])==7*31*103*6079
    for W0,r in old:
        if old[W0,r]-real[W0,r]:
            e=r//gcd(r,2)
            prefix=prod(p for rr in (e,2*e) for p in real[W0,rr] if p<=7)
            # ln prefix < T/8. Here prefix is either 1 or 7, and e^2>7.
            assert prefix==1 or (prefix==7 and max(map(abs,W0))*phi(e)>=16)
    print("tested",len(labels),"labels",len(W),"directions",
          len(W)*20,"signed inequalities per stage")
    print("native cap, after, remaining factor",val,prod(old[key]),F(val,prod(old[key])))
    print("PASS")


if __name__=="__main__":
    parameters()
    example()

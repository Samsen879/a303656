#!/usr/bin/env python3
"""Bounded native control for the conditional Gaussian projection carry."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import json
import sys


def cycle(g,q):
    seen={}
    x=1%q
    while x not in seen:
        seen[x]=len(seen)
        x=g*x%q
    return tuple(seen)[seen[x]:]


def norm_density(q):
    a=Counter(x*x%q for x in range(q))
    out=Counter()
    for x,i in a.items():
        for y,j in a.items():
            out[(x+y)%q]+=i*j
    assert out.total()==q*q
    return tuple(F(out[z],q) for z in range(q))


def profile(parts):
    q=prod(parts)
    assert all(gcd(a,b)==1 for i,a in enumerate(parts) for b in parts[:i])
    densities=tuple((p,norm_density(p)) for p in parts)
    a,b=cycle(3,q),cycle(5,q)
    mass=Counter((x+y)%q for x,y in product(a,b))
    def value(n):
        return sum(k*prod(v[(n-s)%p] for p,v in densities)
                   for s,k in mass.items())/mass.total()
    return value


def mean(xs):
    return sum(xs)/len(xs)


def receipt():
    q,d=60,216
    Q=lcm(q,d)
    assert Q==1080
    coarse=profile((4,3,5))
    fine=profile((8,27,5))
    # Independent direct q=60 Gaussian count in the same common exponent period.
    direct=profile((60,))
    for r in (2,23):
        n=tuple(r+d*j for j in range(q//gcd(q,d)))
        assert len({x%q for x in n})==len(n)==Q//d
        assert all(0<=x<Q and x%d==r for x in n)
        for x in n:
            a=coarse(x)
            assert a==direct(x)
            v=tuple(fine(x+q*j) for j in range(Q//q))
            assert mean(v)==a  # Ambient tower, prior to disintegration by r.
        if r==23:
            assert all(coarse(x)==fine(x) for x in n)
            print("r=23: the added conditional shell vanishes on all five targets")
            continue

        old=tuple(coarse(x) for x in n)
        adapted=tuple(fine(x) for x in n)
        assert old==(F(7,8),F(7,8),F(7,8),F(2,3),F(7,8))
        assert adapted==(F(11,20),F(11,20),F(27,40),F(7,15),F(27,40))
        shell=tuple((b-a)**2 for a,b in zip(old,adapted))
        cross=tuple(a*(b-a) for a,b in zip(old,adapted))
        assert mean(shell)==F(53,800) and mean(cross)==-F(101,480)
        moments=tuple(mean(tuple(x*x for x in row)) for row in (old,adapted))
        assert moments==(F(101,144),F(2497,7200))
        assert moments[1]-moments[0]==mean(shell)+2*mean(cross)==-F(851,2400)
        print("r=2: H60 means and H1080 means",mean(old),mean(adapted))
        print("r=2: true shell, cross, naive energy difference",mean(shell),mean(cross),moments[1]-moments[0])

        # At X=2^(2^64), Q(X)=60: 36<64*log2+log(log2)<49.
        assert 64*F(2,3)-1>36 and 64*F(7,10)<49
        log2lo=sum(F(1,j*2**j) for j in range(1,9))
        assert F(2,3)<log2lo and log2lo+F(1,9*2**8)<F(7,10)
        x=pow(2,2**64,Q)
        assert x==736
        start=(x-r)//d+1
        t=(2*x-r)//d-(x-r)//d
        tail=tuple((start+j)%5 for j in range(t))
        assert tail==(4,0,1)
        corrections=tuple(sum(row[j] for j in tail)-t*mean(row)
                          for row in (old,adapted,shell,cross))
        assert corrections==(F(1,8),F(1,40),F(21,400),-F(9,80))
        print("actual r=2 doubled-window tail slots",tail,
              "shell correction +21/(400*N_2); same five physical cells")

    # A rational endpoint probe catches both possible reversals of the half-open convention.
    r=2
    for x,lo,hi in ((F(109,1),218,218),(F(218,1),434,434),(F(437,2),434,434)):
        Ns=tuple(n for n in range(x//1+1,(2*x)//1+1) if n%d==r)
        assert Ns==(lo,) and Ns[-1]==hi
        assert len(Ns)==(2*x-r)//d-(x-r)//d
    print("real-window r=2 endpoints: 218 admitted at X=109, excluded at X=218")


if __name__=="__main__":
    if sys.argv[1:]:
        deps=json.loads(Path(__file__).with_name("ANCHORS.json").read_text())
        for spec,src in zip(deps["pins"],sys.argv[1:],strict=True):
            b=Path(src).read_bytes()
            assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==spec["blob"]
    receipt()

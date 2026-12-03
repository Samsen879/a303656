#!/usr/bin/env python3
"""Exact direct-conic local/global contrast, with no #771 lift replay."""
from fractions import Fraction as F
from hashlib import sha1
from math import isqrt
from pathlib import Path
import json
import sys


def sum_on_base(p,q):
    # Y^2=X^3+135X^2+1800X, the curve for the two base square conditions.
    x,y=p
    z,w=q
    assert all(b*b==a*(a+15)*(a+120) for a,b in (p,q))
    if x==z:
        assert y==w and y
        s=(3*x*x+270*x+1800)/(2*y)
    else:
        s=(w-y)/(z-x)
    xx=s*s-135-x-z
    yy=s*(x-xx)-y
    assert yy*yy==xx*(xx+15)*(xx+120)
    return xx,yy


def rational_sqrt(q):
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    assert (a*a,b*b)==(q.numerator,q.denominator)
    return F(a,b)


def red(q,m):
    return q.numerator*pow(q.denominator,-1,m)%m


def unit_hensel_root(q,p,depth):
    assert red(q,p)==1
    z,m=1,p
    for j in range(1,depth):
        d,rem=divmod(red(q,m*p)-z*z,m)
        assert not rem
        z+=m*(d*pow(2*z,-1,p)%p)
        m*=p
        assert (z*z-red(q,m))%m==0
    return z


def polynomials():
    # W denotes Z^2. These identities have degree at most two in W.
    for W in (F(0),F(1),F(2)):
        t=500*W*W+180*W
        assert t+9==9*(1+F(10,3)*W)*(1+F(50,3)*W)
        assert t+16==4*(1+5*W)*(4+25*W)
        assert t+13==13*(1+10*W)*(1+F(50,13)*W)


def replay():
    p=(F(1),F(44))
    d=sum_on_base(p,p)
    q=sum_on_base(d,d)
    X,_=sum_on_base(q,d)
    x,y,z=(rational_sqrt(a) for a in (X,X+15,X+120))
    assert x==F(182474397681687851811779132999,42034264643268630632933383944)
    assert y==F(244540583279749127131206068071,42034264643268630632933383944)
    assert z==F(495300347568357723668767410361,42034264643268630632933383944)
    assert 0<X<30
    lam=(30-X)/9
    assert 0<lam<F(10,3)
    assert (F(10,3)-lam,5-lam,F(50,3)-lam)==((x/3)**2,(y/3)**2,(z/3)**2)
    polynomials()
    assert x.numerator%11!=0 and x.denominator%11==0 and x.denominator%121!=0

    # This Q_11 lift uses the scalar Pell parameter, not a #771 coordinate.
    a,b=10-lam,F(50,13)-lam
    u,v=a/(x/3)**2,b/(x/3)**2
    assert (u,v)==(1+60/X,1+F(60,13)/X)
    assert red(u,121)==red(v,121)==1
    U=unit_hensel_root(u,11,14)
    V=unit_hensel_root(v,11,14)
    assert red(u,11**14)==U*U%11**14 and red(v,11**14)==V*V%11**14
    assert red(X+60,13)==5 and pow(5,6,13)==12
    assert red(a,13)==5*pow(9,-1,13)%13==2
    assert pow(red(a,13),6,13)==12
    # Even permitting zero as a square, the three stated square conditions
    # already have no integral 11-adic scalar x.
    squares={i*i%11 for i in range(11)}
    survivors=[a for a in sorted(squares) if all((a+c)%11 in squares for c in (15,120,60))]
    assert survivors==[]
    # Literal substitution of the #771 gauge 2 also fails a base norm input.
    assert red(F(2**2+15),11)==8 and pow(8,5,11)==10
    print("the exact [6](1,44) scalar",x)
    print("both #772 base norm factors are rational; v_11(x)=-1")
    print("normalized Q_11 +13 roots mod 11^14",U,V)
    print("rational obstruction: 10-lambda is a unit nonsquare 2 mod 13")
    print("no integral x mod 11 survives the three stated square tests")
    print("gauge confusion control: #771 value 2 gives x^2+15=8 mod 11, a nonsquare")


if __name__=="__main__":
    if sys.argv[1:]:
        meta=json.loads(Path(__file__).with_name("ANCHORS.json").read_text())
        for s,path in zip(meta["source_pins"],sys.argv[1:],strict=True):
            b=Path(path).read_bytes()
            assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==s["blob"]
    replay()

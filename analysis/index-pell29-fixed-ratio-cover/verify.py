#!/usr/bin/env python3
"""Exact receipts for the two-fixed-ratio failure and three-ratio local cover."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as F
from hashlib import sha1
from math import gcd
from pathlib import Path
import json
import sys

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
p=47


def pell(n,m):
    def mul(a,b):
        y,w=a
        u,v=b
        return (y*u+29*w*v)%m,(y*v+w*u)%m
    h,g=(1,0),(9801,1820)
    for digit in bin(n)[2:]:
        h=mul(h,h)
        if digit=="1":
            h=mul(h,g)
    return h


def conic(y,w,r):
    return 13*y*y+9*w*w+448*w*y*r+(4453*w*w+9*y*y)*r*r


def f(k,r,m):
    return conic(*pell(R+M*k,m),r)%m


def fterms(k,m):
    _,w=pell(R+M*k,m)
    return (1+90*w*w)%m,(13+450*w*w)%m


def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n)


def receipt():
    assert 9801**2-29*1820**2==1
    assert pell(R,16)==pell(M,16)==(1,0)
    assert pell(R,p**3)==(8789,54764) and pell(M,p**3)==(1,16*p*p)
    y,w=pell(R,p*p)
    assert w%p==9 and y%p==0 and y%(p*p)!=0
    assert {r for r in range(p) if f(0,r,p)==0}=={6,41}
    disks=[]
    for u in (6,41):
        d=448*w*y+2*(4453*w*w+9*y*y)*u
        a=f(0,u,p*p)
        assert a%p==0 and d%p
        b=u+p*((-a//p)*pow(d,-1,p)%p)
        assert f(0,b,p*p)==0
        disks.append(b)
    assert disks==[1886,1028]

    slopes=(1886,208674,196278)
    assert tuple(r%(p*p) for r in slopes)==(1886,1028,1886)
    affine=[]
    for r in slopes:
        assert r%4==2
        a,b=(f(i,r,p**3) for i in (0,1))
        assert a%(p*p)==b%(p*p)==0
        alpha=a//(p*p)
        slope=448*9*r*29*9*16 % p
        assert (b-a)//(p*p)%p==slope
        affine.append((alpha,slope))
    assert affine==[(21,44),(26,3),(22,44)]
    # The first forms are negatives off their common zero; the third is 1 there.
    root=-21*pow(44,-1,p)%p
    assert root==7 and (26+3*root)%p==0 and (22+44*root)%p==1
    assert pow(-1%p,(p-1)//2,p)==p-1
    print("three fixed ratios",slopes,"mod-47 affine forms",affine)

    first,second=19207,1283
    a,b=291*first**2,641*second**2
    ell=a*b
    z=crt(1098525,a,338003,b)
    k=crt(z,ell,root,p*p)
    period=ell*p*p
    assert (k,period)==(125544035050027197045186,250218329233852420194219)
    assert pell(M*period,first**3)==pell(M*period,second**3)==pell(M*period,p**4)==(1,0)
    U,V=fterms(k,first**3)
    assert U==5241*first**2 and V%first==8
    U,V=fterms(k,second**3)
    assert V==1196*second**2 and U%second
    assert tuple(f(k,r,p**4) for r in slopes[:2])==(41*p**3,34*p**3)
    assert f(k,slopes[2],p**3)==p*p
    for prime,expected in ((4259,17108403),(719,436433)):
        m=prime**2
        U,V=fterms(k,m)
        t=(U*V-13)%m
        assert (2*t+73 if prime==4259 else t+36)%m==expected
    print("dual failure class and full period",k,period)
    print("original +13 factors at 19207, 1283 each have depth two")
    print("two ratios have exact depth three at 47; third has depth two, unit one")

    assert gcd(a,b)==gcd(ell,47)==1
    d0,d1=F(2*first,291*(first+1)),F(2*second,641*(second+1))
    survivor=(1-d0)*(1-d1)
    assert survivor==F(1138641728123,1150106870808)
    single=F(p-1,2*p)/(1-F(1,p*p))
    assert single==F(47,96) and survivor*(1-2*single)==F(1138641728123,55205129798784)
    print("two-ratio failure lower density on the original index line",survivor*(1-2*single))


if __name__=="__main__":
    if sys.argv[1:]:
        meta=json.loads(Path(__file__).with_name("ANCHORS.json").read_text())
        for x,path in zip(meta["pins"],sys.argv[1:],strict=True):
            data=Path(path).read_bytes()
            assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==x["blob"]
            if x["pr"]==770:
                params={node.targets[0].id:literal_eval(node.value)
                        for node in parse(data).body
                        if isinstance(node,Assign) and len(node.targets)==1
                        and isinstance(node.targets[0],Name) and node.targets[0].id in ("R","M")}
                assert params=={"R":R,"M":M}
    receipt()

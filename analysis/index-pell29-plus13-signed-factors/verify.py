#!/usr/bin/env python3
"""Signed two-factor obstruction on the literal #770 second progression."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as F
from hashlib import sha1
from math import gcd, isqrt
from pathlib import Path
import json
import sys

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240


def power(a,e,q):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+29*y*v)%q,(x*v+y*u)%q
    r=(1,0)
    for d in bin(e)[2:]:
        r=mul(r,r)
        if d=="1":
            r=mul(r,a)
    return r


def pell(e,q):
    return power((9801,1820),e,q)


def values(k,q):
    _,w=pell(R+M*k,q)
    return (1+90*w*w)%q,(13+450*w*w)%q


def leg(a,p):
    return pow(a%p,(p-1)//2,p)


def rootset(a,p):
    r=pow(a%p,(p+1)//4,p)
    return {r,(-r)%p} if r*r%p==a%p else set()


def subgroup_test(p,h,which):
    # Any root must lie in the actual coset Pell(R) < Pell(M) >.
    num,den=((1,90),(13,450))[which]
    w2=-num*pow(den,-1,p)%p
    A,B=pell(R,p)
    def possible(y,w):
        translated=((A*y-29*B*w)%p,(A*w-B*y)%p)
        return power(translated,h,p)==(1,0)
    return {(y,w) for w in rootset(w2,p) for y in rootset((1+29*w2)%p,p) if possible(y,w)}


def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n)


def local(p,h,divs,c,which,expected):
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert pell(M*h,p*p)==(1,c*p) and c%p
    assert all(pell(M*(h//q),p)!=(1,0) for q in divs)
    assert not subgroup_test(p,h,1-which)
    assert len(subgroup_test(p,h,which))==2
    out=[]
    for k in expected:
        y,w=pell(R+M*k,p)
        assert (y,w) in subgroup_test(p,h,which) and y*w%p
        a=values(k,p*p)[which]
        b=values(k+h,p*p)[which]
        step=((180,900)[which]*y*w*c)%p
        assert a%p==b%p==0 and (b-a)//p%p==step and step
        digit=(-a//p)*pow(step,-1,p)%p
        assert values(k+h*digit,p*p)[which]==0
        out.append((k,a//p,step,digit))
    assert len(set(expected))==len(expected)==2 and len({pell(R+M*k,p) for k in expected})==2
    return out


def protected(k):
    for q,budget in ((4259**2,17108403),(719**2,436433)):
        u,v=values(k,q)
        t=(u*v-13)%q
        _,w=pell(R+M*k,q)
        assert (40500*w**4+1620*w*w)%q==t
        assert (2*t+73 if q==4259**2 else t+36)%q==budget


def replay():
    assert 9801**2-29*1820**2==1 and pell(R,4)[1]==pell(M,4)[1]==0
    p0,h0=19207,291
    p,h=1283,641
    old=local(p0,h0,(3,97),4551,0,(0,159))
    new=local(p,h,(641,),350,1,(196,441))
    assert old==[(0,9122,3030,3775),(159,12583,16177,13766)]
    assert new==[(196,403,603,527),(441,185,680,745)]
    assert leg(-pow(90,-1,p),p)==p-1
    assert values(338003,p**3)[1]==1196*p*p
    assert values(231433246,p**4)[1]==216*p**3
    for k in (338003,231433246):
        protected(k)
    print("second-factor p=1283: tame period and branches",h,new)
    print("native p=1283 depth 2/3 controls",338003,231433246)

    m,n=h0*p0,h*p
    k=crt(0,m,196,n)
    assert (k,m*n)==(145152484890,4596605276511)
    assert values(k,p0*p0)[0]==9122*p0 and values(k,p*p)[1]==403*p
    assert pell(M*m*n,p0*p0)==pell(M*m*n,p*p)==(1,0)
    protected(k)
    print("dual odd-factor arithmetic progression",k,m*n)
    print("each factor is 1 mod 4 and the factors are coprime: at least four inert odd valuations")
    mm=h0*p0*p0
    k=crt(1098525,mm,196,n)
    assert (k,mm*n)==(17299529299431198,88286997545946777)
    assert values(k,p0**3)[0]==5241*p0*p0 and values(k,p*p)[1]==403*p
    assert pell(M*mm*n,p0**3)==pell(M*mm*n,p*p)==(1,0)
    protected(k)
    print("exact even-19207 branch still vetoed on this CRT progression",k,mm*n)

    d0=F(2*p0,h0*(p0+1))
    d=F(2*p,h*(p+1))
    assert d0*d==F(24642581,1150106870808)
    assert d0+d-d0*d==F(11465142685,1150106870808)
    print("index density: new screen, both, either",d,d0*d,d0+d-d0*d)


if __name__=="__main__":
    if sys.argv[1:]:
        meta=json.loads(Path(__file__).with_name("ANCHORS.json").read_text())
        for pin,path in zip(meta["pins"],sys.argv[1:],strict=True):
            data=Path(path).read_bytes()
            assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==pin["blob"]
            if pin["pr"]==770 and pin["path"].endswith("verify.py"):
                assigns={n.targets[0].id:literal_eval(n.value)
                         for n in parse(data).body
                         if isinstance(n,Assign) and len(n.targets)==1 and isinstance(n.targets[0],Name)
                         and n.targets[0].id in ("R","M")}
                assert assigns=={"R":R,"M":M}
    replay()

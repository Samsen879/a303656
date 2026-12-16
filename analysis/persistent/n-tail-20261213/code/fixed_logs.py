#!/usr/bin/env python3
"""Here: python3 -I -B -S code/fixed_logs.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from rms_window import log,lift

nodes=(36,40,45,48)
mat=((2,3,2),(3,5,3),(5,7,4))
fs=[((-a,1),v) for a,v in zip(nodes,(28,38,25,23))]
fs.extend([((1740,-84,1),1),((-75,2),2)])

def ev(f,x):return sum(a*x**i for i,a in enumerate(f))
def deriv(f):return tuple(i*f[i] for i in range(1,len(f)))
def phi(x):return sum(w*ev(deriv(f),x)/ev(f,x) for f,w in fs)-66/x

def poly():
    p=[1]
    for f,w in fs:
        for _ in range(w):
            v=[0]*(len(p)+len(f)-1)
            for i,a in enumerate(p):
                for j,b in enumerate(f):v[i+j]+=a*b
            p=v
    return p

def roots():
    p=poly()
    assert len(p)==119 and all((-1)**i*c>0 for i,c in enumerate(p))
    low=gcd(*(c*720**i for i,c in enumerate(p)))
    assert low==720**66
    assert F(28,144)>F(66,36**2)
    for l in (36946,37250,37772,42857,46682,47070):
        a,b=F(l,1000),F(l+1,1000)
        assert phi(a)>0 and phi(b)<0
        up=1
        for f,w in fs:
            assert ev(f,a)*ev(f,b)>0
            assert ev(deriv(f),a)*ev(deriv(f),b)>0
            up*=max(abs(ev(f,a)),abs(ev(f,b)))**w
        frac=up/a**66
        assert 5*10**38*frac<1
        assert log(frac.numerator)-log(frac.denominator)<-F("89.23")
        print("maximum",l,log(frac.numerator)-log(frac.denominator))
    assert log(abs(ev(p,-52)))-66*log(52)+F("1.02")*66<F("343.5")
    assert F("89.23")-F("1.02")*66>F("21.9")
    assert log(2*34*12*48**2)+4<19
    assert log(2*52**3)+4+F("343.5")*(2+F(19,1)/F("21.9"))<1010
    assert F("343.5")<16*F("21.9")
    assert F(16*30,17)*log(10)+F(1010,17)<55*log(10)
    assert 48*log(10**10)>1010+16*log(2)+2
    assert 92<95
    assert abs(det(mat))==1 and sum(map(sum,mat))==34
    for row,i in zip(mat,(2,3,5)):
        assert prod(F(b,a)**r for a,b,r in zip(nodes,nodes[1:],row))==i

def integrals():
    p=poly();v=[1]
    for n in range(1,7):
        q=[0]*(len(p)+len(v)-1)
        for i,a in enumerate(v):
            for j,b in enumerate(p):q[i+j]+=a*b
        v=q
        if n%2:continue
        D=lcm(*range(1,66*n+1));mat0=[]
        for j in range(4):
            Q=v[66*n-j]*D
            A=[]
            for x in nodes:
                w=0
                for i,r in enumerate(v):
                    u=i-66*n+j
                    if not u:continue
                    a,b=divmod(r*D*x**max(u,0),u*x**max(-u,0))
                    assert not b
                    w+=a
                A.append(w)
            mat0.append([Q]+[b-a for a,b in zip(A,A[1:])])
        d=det(mat0)
        assert d!=0
        print("integrals",n,"bits",d.bit_length())

if __name__=='__main__':
    roots()
    integrals()

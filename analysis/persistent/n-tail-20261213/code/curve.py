#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/curve.py. Decimal diagnostics, not interval certificates."""
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from functools import cache
from math import factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from endpoint import saddle


def integ(x,b):
    # integral exp(b v/x) dv/v from 1 to x
    a=x.ln();r=a;m=D(1)
    w=D(1)/x
    for k in range(1,5*int(b)+1000):
        m*=b/k
        v=m*(1-w)/k
        w/=x
        r+=v
        if k>2*b and v<r*D('1e-74'):break
    else:raise AssertionError
    return r


@cache
def curve(x):
    a=x.ln()
    b=a+1/a
    for j in range(10):
        s=b/x
        T=(b.exp()-s.exp())/s
        L=integ(x,b)
        delta=(b.exp()-s.exp()-L-x)/(b.exp()-s.exp()/x-T/x)
        if abs(delta)<D('1e-69'):break
        b-=delta
    else:raise AssertionError
    assert a<b<a+2/a and abs(s*T-L-x)<D('1e-65')*x
    assert 1<b*L/b.exp()<1+2/b
    bp=(1+(1-s)*s.exp()/x)/(b.exp()-s.exp()/x-T/x)
    d=1+b.exp()/x
    h=d-2
    dp=(d-1)*(bp-1/x)
    z=s/d
    zp=((bp-s)/x-z*dp)/d
    B=b*(1-1/d)
    Bp=bp*(1-1/d)+b*dp/d**2
    K=integ(x,B)
    Kp=(B/x).exp()/x+Bp*(B.exp()-(B/x).exp())/B
    assert abs(x*bp-1)<4/a and abs(x*dp)<5/a
    assert abs(a*h-1)<5/a
    assert abs(B-a/2-D('0.25'))<5/a
    assert abs(Bp*x)<6
    assert abs(Kp)*x.sqrt()*a<50
    assert abs(K*a/x.sqrt()/(2*D('0.25').exp())-1)<12/a
    assert x*x/a<T<2*x*x/a and a/(3*x)<z<a/x
    assert a/(4*x*x)<-zp<a/(x*x)
    assert (1+D('0.5')/a)<T*a/x**2<1+2/a
    u=(1+2*h)*z/3
    assert a/6-1<u*x<a/6+1
    assert integ(x,u*x)<100*x**(D(1)/6)/a
    return a,b,s,T,L,z,K,d


def compare(x):
    a,b,s,T,L,z,K,d=curve(x)
    a0,b0,s0,T0,f0,L0=saddle(x)
    assert x*x/(3*a*a)<T-T0<3*x*x/(a*a)
    assert (x-L0+s0*T)/2<=x*(1+D('1e-58'))
    y=x*(1+1/(2*a))
    for j in range(8):
        U=saddle(y)
        v=(U[3]-T)/U[2]**(-1)/(1+(U[3]+U[2].exp()+(U[2]/2).exp())*(U[1]-1-1/(y+1).sqrt())/(y*y))
        if abs(v)<x*D('1e-40'):break
        y-=v
    else:raise AssertionError
    gap=(x-U[4]/2)*a*a/x
    assert F(1,4096)<gap<F(1)
    for y in [x/2,x*D('0.9'),x*D('0.98'),x*D('1.02'),x*D('1.1'),x*2]:
        a1,b1,s1,T1,L1,z1,K1,d1=curve(y)
        diff=x+z*(T1-T)-y
        assert (x-y)**2/(512*x)<diff<128*(x-y)**2/x
        assert abs(K1-K)<200*abs(y-x)/(x.sqrt()*a)
        assert y-K1-y**D('0.2')<=x-K+z*(T1-T)-D('0.5')*x**D('0.2')
    print('a, a theta, Ka/sqrt(x), gap*a^2/x',*(format(v,'.10f') for v in (a,a*(d-2),K*a/x.sqrt(),gap)))


def main():
    with localcontext() as c:
        c.prec=85
        for k in (2049,4096,8192):
            x=D(2)**k
            compare(x)
    assert F(798137,10**6)+F(44,1000)/F(21799,100000)+F(1,100000)<1
    print('PASS')
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/symmetric_lemma.py"""
from fractions import Fraction as F
from math import gcd,lcm,isqrt
from itertools import product
from pathlib import Path
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moment4 import fk,divisors,params,rho,cubert

def constants():
    # number-of-hit constants for T >= 9 and T >= 66
    for t0,alpha,coef,troot in ((9,F(42,100),3,3),(66,F(46,100),F(213,100),8)):
        assert troot**2<=t0
        y=2/F(coef)+(1+alpha/coef)/t0
        assert (alpha-1/F(t0))*(2-y)>y*y/2
        assert 2*alpha+alpha/troot<1 and 2+alpha/t0<F(21,10)
        for j in range(100*t0,30001,5):
            t=F(j,100)
            i=int(alpha*t)
            m=-int(-(2*t*t+i)//(coef*t))
            assert 2*t*i>m*i+F(m*(m-1),2) and m*t*coef>=2*t*t+i
            assert 2*t*t+i<F(21,10)*t*t
    # endpoint bounds and X <= .247
    assert F(145,100)**2>F(21,10) and F(145,100)+F(10,21)<F(41,20)
    assert 300001>66**3 and 300001*F(247,1000)**9>1
    assert 300001*15**2>300**3
    assert F(21,10)*13800**2<400000000 and 13800**3>=300**5
    assert F(13800**3,300)>93000**2
    assert F(2*300,93000)<F(82,1000)**2 and F(2,300)<F(82,1000)**2
    a=F(582,1000);b=F(1194,1000)
    assert F(41,20)*F(247,1000)<a
    assert max(F(41,20)*a,F(41,20)*F(247,1000)*F(213,100))<=b
    assert a*(F(1,6)+F(145,100))<1
    assert F(41,100)**3>F(1,15) and a*(F(1,2)+F(145,100)*F(41,100))<F(7,10)
    assert b**3*F(7,12)<1
    for l,z in ((3,F(829,1000)),(5,F(7,10))):
        assert b**3<l*z**3 and a*(F(1,6)+F(145,100)*z/b)<z
    assert a*F(17,15)**2<2 and a+F(1,15)<F(7,10)
    assert a*F(7,60)+F(4,7)<F(7,10)
    assert (5*b+4*F(7,10))/9<1
    assert (3*b+4*F(829,1000))/7<1
    print("all rational bounds verified")

def caps(D,u,d,Y):
    v=gcd(d,u)
    a,b=D//d,u//v
    s=a//b
    t=max(i for i in divisors(s) if i*i<=s and gcd(i,s//i)==1)
    x,y=b*t,a//t
    P=max(Y,2*D+1);n=a*b;c=cubert(n)
    k=41*c//20 if n>=27000000 else 3*c
    if 10*P<=21*c*c:k=max(k,n//P+isqrt(P-1)+1)
    return x,y,min(x,k)

def check_fibres():
    n0=n1=n2=0
    for p in fk.inert_primes(7,400):
        h,g,D,u,q,L,r,_=params(p)
        K=caps(D,u,1,4)[2]
        for a,b in product((0,1),repeat=2):
            parts=defaultdict(list)
            for i,j in product(range(h),range(g)):
                z=(pow(3,2*i+a,p)+pow(5,2*j+b,p))%p
                parts[z].append((i,j))
            for d in divisors(r):
                v=gcd(d,u)
                x,y,k=caps(D,u,d,4)
                X=h//gcd(h,d);Z=g//gcd(g,d)
                assert x+y<=X+Z and x*y==X*Z and min(X,Z)<=x
                for z,points in parts.items():
                    if not points:continue
                    count=Counter((i%gcd(h,d),j%gcd(g,d)) for i,j in points)
                    tot=sum(val*val for val in count.values())
                    if z:
                        assert max(count.values())<=k and len(points)<=K
                        assert tot<=min(K*K,K*k,K+(x-1)*(y-1)-(u//v-1))
                        n1+=1
                    else:
                        assert v*tot==u*u
                        n0+=1
                    n2+=len(points)
    print("full-fibre projections p<=400",n0,n1,n2)

def sampling():
    import random
    R=random.Random(156)
    states=hot=0
    for _ in range(400):
        s=R.randrange(15,601,2)
        u=max(s*s,300001//s+1)*(1+2*R.randrange(4))|1
        D=s*u
        q=max(fk.factorize(D));r=D
        while r%q==0:r//=q
        def env(d):
            if d>s:return .582*min(1,d/s**2)+s/d
            return max(1.194*(d/s)**(1/3),.582*(.5/d+1.45*(d/s)**(1/3)))
        w=sum(float(rho(r,d))*env(d) for d in divisors(r))
        assert w<1
        K=caps(D,u,1,400000000)[2]
        for d in divisors(r):
            v=gcd(d,u)
            x,y,k=caps(D,u,d,400000000)
            assert K*k*v<=2*u*u or d>s
            states+=1;hot+=env(d)>1
    print("rho samples 400, divisors, envelope > 1",states,hot)

if __name__=="__main__":
    constants()
    check_fibres()
    sampling()

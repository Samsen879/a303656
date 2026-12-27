#!/usr/bin/env python3
"""Here: python3 -I -B -S code/orbit_pool.py"""
from collections import Counter,defaultdict
from functools import cache
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from neighbour_mass import orbit,phi,monic_div
from hankel_box import det
from native_window import beta
from rms_window import log

def sample():
    c=Counter()
    for p in fk.inert_primes(5,70000):
        M=lcm(*fk.periods(p))
        if M>1500:continue
        v=p
        for r in (1,3,5,7,9,15,21,35,45):
            if M<3*r:continue
            j=gcd(M,r);b=r//j;M0=M//j
            u0,w0=pow(9,M0,v),pow(25,M0,v)
            for i in range(j):
                z=u0*pow(w0,i,v)%v
                if fk.order(z%p,p)==j:break
            else:raise AssertionError(p)
            dlog={pow(z,k,v):k for k in range(j)}
            h,k=dlog[u0],dlog[w0]
            assert gcd(h,k,j)==1 and not sum(t*pow(z,i,v) for i,t in enumerate(phi(j)))%v
            for L in sorted({M//r,M//r+1}):
                a=b*L-M0;t=a*j
                assert gcd(a,b)==1 and -b<=a<=b and j==gcd(t,r)
                assert pow(9,b*L,v)==pow(9,a,v)*pow(z,h,v)%v
                assert pow(25,b*L,v)==pow(25,a,v)*pow(z,k,v)%v
                if gcd(b,15)==1:c['prime-to-15 denom']+=1
                c['real lifts']+=1;c['negative']+=int(a<0)
                if p<=200:
                    for s in (2,3,4):
                        R=p**(s-1)
                        assert pow(z,j*R,p**s)==1
                        assert not sum(q*pow(z,i*R,p**s) for i,q in enumerate(phi(j)))%p**s
                        assert pow(9,b*L*R,p**s)==pow(9,a*R,p**s)*pow(z,h*R,p**s)%p**s
                        assert pow(25,b*L*R,p**s)==pow(25,a*R,p**s)*pow(z,k*R,p**s)%p**s
                        c['higher lifts']+=1
                if r<=5 and M<=55:
                    for f in [(1,1,-9**L-25**L),(1,0,-9**L)]:
                        n=norm(b,j,a,h,k,f)
                        w=225**max(-a,0)
                        num=abs(n*w**(b*(len(phi(j))-1)))
                        assert num.denominator==1 and num and not num.numerator%v
                        V=b*b*(len(phi(j))-1)
                        assert num<=sum(map(abs,f))**V*225**(abs(a)*V//b)
                        c['norms']+=1
    print(c)

@cache
def red(j,r):
    return monic_div([0]*(r%j)+[1],phi(j))[1]

def norm(b,j,a,h,k,f):
    # Basis X^iY^u Z^w in the power-orbit algebra
    n=len(phi(j))-1;K=b*b*n
    A=[[0]*K for _ in range(K)]
    Q=225**max(-a,0)
    for i in range(b):
        for u in range(b):
            for w in range(n):
                row=(i*b+u)*n+w
                A[row][row]+=f[2]*Q
                for l,m,y in ((1,0,f[0]),(0,1,f[1])):
                    t,s=divmod(i+l,b);e,z=divmod(u+m,b)
                    q=Q*F(9)**(a*t)*F(25)**(a*e)
                    assert q.denominator==1
                    for v,c in enumerate(red(j,w+h*t+k*e)):
                        A[row][(s*b+z)*n+v]+=y*c*q.numerator
    return F(det(A),Q**K)

def classes():
    c=Counter()
    for j in range(1,100,2):
        pts=Counter(orbit(j,i,k) for i in range(j) for k in range(j) if gcd(i,k,j)==1)
        t=len(phi(j))-1
        assert set(pts.values())=={t}
        for b in (1,3,5,7):
            assert len(pts)*t*b*b==(b*j)**2*beta(j)
            c['orbits']+=len(pts);c['pools']+=1
    print(c)

def boxes():
    c=Counter()
    for L in (1000,10000,10**6,10**9,10**18,10**40):
        H=L*log(25)
        for u in (F(1),F(1,2),F(1,7),F(1,100),F(1,10**4),F(1,10**12)):
            if not u*H>64*log(2*L*4):continue
            D=-(-12//u);N=(D+1)*(D+2)//2
            h=log(N)+(D*H+log(N))/(N-1)
            assert h<u*H/4
            assert h+6*D*u*u*H/256<u*H
            assert D*H+h+2*D*log(2)<20*H/u
            assert 60000*D*D*(1+log(D))+20/u**2<11000000*(1+log(13/u))/u**2
            assert 2*D*D+20/u**2<360/u**2
            c['boxes']+=1
    print(c)

if __name__=='__main__':
    sample()
    classes()
    boxes()

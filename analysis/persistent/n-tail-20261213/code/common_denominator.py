#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/common_denominator.py"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log,G
from degree_descent import image_curve,stabilizer,X,Y,sp
c=Counter()


def rationals():
    p=log(9)/log(25)
    r=(p.l+p.h)//2
    A={}
    for d in range(1,115):
        a=A[d]=[]
        for k in range(1,2*d+1):
            u=(r*k+G//2)//G
            if not u or gcd(u,k)!=1:continue
            if 25**(2*d*u-1)<=9**(2*d*k)<=25**(2*d*u+1):
                a.append((k,u))
        assert a
        c["degrees"]+=1
        c["several choices"]+=int(len(a)>1)
    for e,d in combinations(A,2):
        for (k,u),(m,v) in product(A[d],A[e]):
            if (k,u)==(m,v):
                c["common"]+=1
                continue
            z=m*u-k*v
            assert z and (k*(m*p-v)-m*(k*p-u)).l<=z*G<=(k*(m*p-v)-m*(k*p-u)).h
            a,b=abs(p.l*m-v*G),abs(p.l*k-u*G)
            assert k*a+m*b>=G
            c["different"]+=1


def pairs():
    for L,(a,b) in product((1,3),((1,1),(2,1),(3,5),(1,3),(5,3))):
        i,j=25**(L*b)-1,1-9**(L*a)
        g=gcd(i,j)
        C=sp.Poly((i//g)*(X**a-1)+(j//g)*(Y**b-1),X,Y)
        d=max(a,b)
        grid={}
        for t in (1,3,5,7,9):
            s=len(stabilizer(C,t))
            P=image_curve(a,b,i//g,j//g,t)
            assert P.eval({X:9**(L*t),Y:25**(L*t)})==0
            R=sp.Poly(P.as_expr().subs({X:X**t,Y:Y**t}),X,Y)
            assert R.exquo(C).eval({X:9**L,Y:25**L})!=0
            e=P.total_degree();assert e*s==d*t
            grid[t]=(R,int(e),s)
            for h in (Q(1),Q(t*t+1),Q(10**15)):
                H=t*t*h/s
                assert (1+h)*t*t<=2*s*(1+H)
                for k in (1,7,49):
                    U=Q(d**4,k**3*L)*(1+h)
                    V=Q(e**4,k**3*t*L)*(1+H)
                    assert U*t**5<=2*V*s**5
                    c["fifth powers"]+=1
        for t,u in combinations(grid,2):
            if gcd(t,u)>1:continue
            assert sp.gcd(grid[t][0],grid[u][0]).primitive()[1] in (C,-C)
            c["shared pullbacks"]+=1


def bounds():
    for K in (3**16,2**26,3**25,10**12,10**24):
        b=log(K)/log(3)
        assert 1000*b<K*Q(1,1000)
        assert 10**61*5<K**9
        assert Q(257,1000)*Q(32,11)+Q(1,4)+Q(9,10**6)<1
        assert Q(11,27)+Q(5,27)*Q(1,4)+Q(12,10**6)<Q(455,1000)
        assert Q(17,36)+Q(9,10**6)<Q(473,1000)
        assert 10**6*85*1000*K**16<K**20
        assert 8*1000<K and 4*85<K
        assert 9*10**54<K**8
        assert 2*9*10**54*8**5<K**10
        assert Q(473+10,990)<Q(489,1000)
        assert 2*Q(49,100)<1
        assert 601*(1+14*b+K*Q(2,5000))<10**4*(b+K*Q(1,1000))
        c["starts"]+=1
    assert Q(455,1000)*Q(3,2)<Q(75,100)
    assert Q(455,1000)*2<Q(75,100)*Q(3,2)
    for j in range(26,421):
        b=j*log(2)/log(3)
        assert b>j*Q(1,2) and b<j and b*b*b<2**j and b*b>250
        c["dyadic"]+=1
    assert 10**8*3*13000<10**13
    assert 10**4*3*13000<5*10**8
    assert (5*10**8)*8<=4*10**9


if __name__=="__main__":
    rationals();pairs();bounds();print(dict(c))

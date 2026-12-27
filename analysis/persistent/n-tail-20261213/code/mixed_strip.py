#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/mixed_strip.py"""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter,defaultdict
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log
from degree_descent import image_curve,X,Y,stabilizer,sp


def index(C):
    a,b=C.monoms()[0]
    return gcd(*(abs((i-a)*(l-b)-(j-b)*(k-a))
                 for (i,j),(k,l) in combinations(C.monoms()[1:],2)))


def checks(c):
    for L,(a,b) in product((1,3),((1,1),(2,1),(3,5),(2,3),(5,5),(4,1))):
        i,j=25**(L*b)-1,1-9**(L*a)
        g=gcd(i,j)
        U=sp.Poly((i//g)*(X**a-1)+(j//g)*(Y**b-1),X,Y)
        A={}
        for t in (1,2,3,4,5,7):
            s=len(stabilizer(U,t))
            C=image_curve(a,b,i//g,j//g,t)
            assert C.eval({X:9**(L*t),Y:25**(L*t)})==0
            R=sp.Poly(C.as_expr().subs({X:X**t,Y:Y**t}),X,Y)
            B=R.exquo(U)
            assert B.eval({X:9**L,Y:25**L})!=0
            e=C.total_degree()
            assert e*s==max(a,b)*t and index(C)*s==index(U)
            A[t]=(int(e),s,index(C),R)
            c['images']+=1
        for v,u in combinations(A,2):
            if gcd(u,v)>1:continue
            e1,s1,sz1,R=A[u]; e2,s2,sz2,S=A[v]
            assert sp.gcd(R,S).primitive()[1] in (U,-U)
            assert s1<=sz2 and s2<=sz1
            c['pairs']+=1
            c['reversed degrees']+=e1<e2
            for h0 in (F(0),F(1,10**10),F(123,7),F(10**30)):
                # Arbitrary nonnegative height, incl. zero as an algebra test.
                h1,h2=F(u*u,s1)*h0,F(v*v,s2)*h0
                a1=1+h1+log(2*e1)
                a2=1+h2+log(2*e2)
                assert e2<=s1*e1 and h2<=s1*h1 and (a2<s1*a1 or (s1==1 and e1==e2 and h1==h2))
                Q1=F(e1**5,(L*u)**3)*a1
                Q2=F(e2**5,(L*v)**3)*a2
                assert F(u,v)**2*Q2<s1**6*Q1
                c['quotients']+=1


def cutoffs(c):
    for K in (3**16,2**26,3**21,10**15,10**40):
        # K log_3 D estimates in natural logs.
        l3=log(3); b=log(K)/l3
        assert 1000*log(K)<F(1,1000)*K*l3
        assert log(5)+61*log(10)<(F(3,4)-F(32,11)*F(257,1000))*K*l3
        assert 8*K<K**2 and 4**5*K**2<K**3
        assert 3*log(20000)+9*log(K)<F(6,1000)*K*l3
        assert 10**57*K**18*(4*K)**3<K**30
        assert 35*b+F(2,1000)*K<F(3,1000)*K
        assert F(601,1000)*F(100,99)+F(1,99)<F(62,100)
        assert F(100,99)*F(1,4)<F(26,100)
        assert F(62,100)+F(26,100)<1
        assert 4*log(10)+log(10**3)+log(K)<F(1,10)*F(99,100)*K*l3
        assert 601**2*(2*K+1)*(1+3*(35*b+F(2,1000)*K))<10**9*K*(b+F(K,1000))
        c['price ranges']+=1
    assert 3*13000*32000<=2*10**9 and 32000**2>10**9
    for j in range(26,701):
        b=j*log(2)/log(3)
        assert j> b > F(j,2) and b>16
        assert b*b*b*b*b<2**j and b*b*b*b>1000
        assert 2*(j**5)>(j+1)**5
        c['tails']+=1


def strips(c):
    for K,w in product((27,60,97,333),(0,1,4,7)):
        # Small cell widths for a stand-alone packing check.
        rows=defaultdict(list)
        L3=3**K
        for a in range(2*K+1):
            m=3**a
            for b in range(2*K+1):
                if m>=L3**2:break
                if m>=L3:rows[(a//11,b//11)].append((m,a,b))
                m*=5
        for g in rows.values():
            base=min(g)[0]
            H=[(a,b) for m,a,b in g if m<=base*3**(3*w)]
            by_a=Counter(a for a,b in H)
            assert max(by_a.values())<=3*w+1
            c['cells']+=1


if __name__=='__main__':
    c=Counter()
    checks(c);cutoffs(c);strips(c)
    print(c)

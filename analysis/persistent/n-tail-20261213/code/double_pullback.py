#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/double_pullback.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log
from degree_descent import image_curve,stabilizer,X,Y,sp
from mixed_strip import index

c=Counter()

def geometry():
    for L in (1,3,5):
        bases=[]
        for a,b in ((1,1),(3,1),(2,3),(1,3),(3,5)):
            i,j=25**(b*L)-1,1-9**(a*L)
            g=gcd(i,j);i//=g;j//=g
            U=sp.Poly(i*(X**a-1)+j*(Y**b-1),X,Y)
            T={}
            for t in (1,3,5):
                S=len(stabilizer(U,t));V=image_curve(a,b,i,j,t)
                R=sp.Poly(V.as_expr().subs({X:X**t,Y:Y**t}),X,Y)
                assert R.exquo(U).eval({X:9**L,Y:25**L})!=0
                assert V.eval({X:9**(L*t),Y:25**(L*t)})==0
                assert V.total_degree()*S==U.total_degree()*t
                T[t]=(V,R,S,index(V))
            bases.append((U,T))
        for U,T in bases:
            for W,R in bases:
                if U==W:continue
                for t,u in combinations((1,3,5),2):
                    _,P,a,_=T[t];_,Q,b,_=R[t]
                    assert T[t][0]!=R[t][0]
                    assert sp.gcd(P,T[u][1]).primitive()[1] in (U,-U)
                    assert sp.gcd(Q,R[u][1]).primitive()[1] in (W,-W)
                    assert a<=T[u][3] and b<=R[u][3]
                    assert not sp.gcd(P,Q).total_degree()
                    c['ordered configurations']+=1
                    c['different stabilizers']+=int(a!=b)
                    for v in (t,u):
                        a=T[v][2];b=R[v][2]
                        for h0 in (0,1,10**15):
                            H=F(v*v*h0,b)+1
                            if H<v*v:continue
                            e=T[v][0].total_degree()
                            assert U.total_degree()*(h0+1)<=F(2*a*b*e,v**3)*H
                            c['height comparisons']+=1


def constants():
    for K in (3**16,2**26,3**21,10**15,10**40):
        b=log(K)/log(3)
        assert 1000*b<K*F(1,1000)
        assert (2*F(3001,3000)+F(251,1000))/5+F(2,5000000)<F(451,1000)
        assert 10**6*85*1000*K**16<K**20
        assert F(452+10,990)<F(47,100)
        assert F(452,990)<F(46,100)
        assert 32*K**(44+4)<K**50
        for n in (0,F(1,1000),F(1,5*20**2)):
            W=25*b+F(4,3)*n*K
            assert 601**2*(1+W)*(1+W)<3*10**8*(b+n*K)*(b+n*K)
            c['box constants']+=1
    assert 3*10**8*(3*13000)**2<10**18
    for j in range(26,501):
        b=j*log(2)/log(3)
        assert b>16 and b>j*F(1,2) and b<j
        assert 5*b*b*b<2**j and 5*b*b>1000
        c['scales']+=1
if __name__=="__main__":
    geometry();constants();print(dict(c))

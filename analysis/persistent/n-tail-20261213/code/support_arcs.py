#!/usr/bin/env python3
"""Here: python3 -I -B -S code/support_arcs.py"""
from collections import Counter,defaultdict
from math import gcd,comb
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from square_lift import mul,raised,order_at,val,norm
from rms_window import log


def add(C,D):
    A=Counter(C)
    A.update(D)
    return {q:x for q,x in A.items() if x}


def cosets(P,u,v,w):
    b=defaultdict(dict)
    for (i,j),c in P.items():
        r=((i-(j//v)*w)%u,j%v)
        b[r][i,j]=c
    return b


def models(c):
    for u,v in product(range(1,6),range(1,5)):
        for w in range(u):
            s=u*v
            S=[(i,j) for i,j in product(range(s),repeat=2)
               if i*u%s==0 and (i*w+v*j)%s==0]
            assert len(S)==s and len(set(i for i,j in S))==u
            assert len(set(j for i,j in S if i==0))==v
            c['groups']+=1
            for D in (1,3):
                x,y=9**D,25**D
                b=x**w*y**v-1
                a=x**u-1
                C={(u,0):b,(w,v):-a,(0,0):a-b}
                assert val(C,x,y)==0 and val(C,1,1)==0
                z=raised({(u,0):1,(0,0):-1},2)
                f=mul({(w,v):1,(0,0):-1},{(2,1):2,(0,2):-1,(1,0):1})
                B=add(add(z,f),{(0,0):1}) if D==1 else add(z,f)
                P=mul(C,B)
                pieces=cosets(P,u,v,w)
                Z=cosets(B,u,v,w)
                assert Z.keys()==pieces.keys()
                for g,G in pieces.items():
                    assert mul(C,Z[g])==G and val(G,x,y)==0
                    r=order_at(G,1,1)
                    assert 1<=r==1+order_at(Z[g],1,1)
                    c['pieces']+=1
                    c['multiple root']+=r>=2
                    # Hasse entries multiplied by both coordinate powers
                    for a1,a2 in S:
                        for h in range(r+1):
                            for k in range(h+1):
                                row=Counter()
                                for (i,j),t in G.items():
                                    row[(a1*i+a2*j)%s]+=t*comb(i,k)*comb(j,h-k)
                                assert len(row)<=1
                                if h<r:assert not any(row.values())
                        c['translated jets']+=1
                    e=max(map(sum,G))
                    assert r**3*min(s,F(e,r))<=1100000*e*e*(1+norm(G).bit_length())
            # Exact cells on the torus, all endpoints multiples of 1/(8s).
            n=8*s
            for a in {1,n//4,n//2,max(1,v*4-1),4*v,4*u,4*u+1}:
                masks=[0]*n
                for i,j in S:
                    b=sum(1<<((8*j+x)%n) for x in range(a))
                    for x in range(a):masks[(8*i+x)%n]|=b
                area=F(sum(x.bit_count() for x in masks),n*n)
                t=F(a,n)
                bound=min(1,t*u)*min(1,t*v)
                assert area>=bound>=t*t*min(s,1/t)
                c['areas']+=1;c['strict']+=area>bound


def constants(c):
    # M >= T, B >= 1+ln(e/M); conditional on e > 20000 v M
    for v,T,r,B in product((1,3,10**7),(1,10**5),(1,5,1100),(1,2,50,10000)):
        M=7*T
        e=20000*v*M+1
        r*=M
        H1=10**4*M*B
        assert 110*T+1100*M*(5+B)<=H1
        assert 16*v*r<e and 10**5*v**3*r*H1<10**19*v*v*e*M*B
        assert 2*e*T+4*e*(T+200*v*v*H1)<10**8*v*v*e*M*B
        c['price tests']+=1
    assert 110*10000<1100**2
    assert F(2*22,7*200)<F(1,3)/F(272,100)**2
    for e,T,s in product((1,10**4,10**30),(1,17,10**3),(1,10,10**6,10**12)):
        if T>e:continue
        for r in (1,2,7,e//2,e,3*e):
            if r==0:continue
            if r**3*min(s,F(e,r))>1100000*e*e*T:continue
            assert r**6*min(s*s,F(e,T))<=1100**6*e**4*T*T
            c['arc weights']+=1
    for K in (3**16,10**10,10**30):
        b=K.bit_length()
        assert 1000*b< K//1000
        assert 10**57*(4*K)**3*K**18<K**30
        assert 4**5*3*K<K**3
        assert 61*log(10)+log(5)<(1-F(257*32,11000)-F(1,4))*K
        assert (20000**3*K**9).bit_length()<K//200
        c['cutoffs']+=1


if __name__=='__main__':
    c=Counter()
    models(c)
    constants(c)
    print(c)

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/jet_gram.py"""
from collections import Counter
from itertools import product
from math import comb,gcd
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log
from hankel_box import det
from jet_index import tri,index
from shift_space import near

def rank_bounds(C):
    for s in range(1,200):
        n=s*(s+1)//2
        w=s*(s-1)*(s+1)//3
        for t in range(s+2):
            assert (3*(w+t*s)+(n+t))**2>=(n+t)**3
            C['r']+=1
    for b,h_ in [(100,9),(500,10),(1000,13),(10000,10)]:
        L=2**b;H=10**h_*b;R=L**10;M=R**9
        assert log(R**8*(M+1)*1024)<F(H,2)
        # log I exceeds 10^22 b²
        assert log(88*R**4)<10**22*b*b//2
        assert log(2**20*R**14*11)<10**22*b*b
        m=L//H+1;k=10**4*m
        if k*1000*b<=L:
            lam=10**9*k
            n=3*m*lam
            d=lam//100
            assert 2*d+1<=n and 3*4*(2*d+1)<lam
            assert (d+1)*(d+2)//2-n>=lam**2//30000
            assert 2*n<1201*m*(d+2)
            assert F(30000*L,lam)+30*b<F(4*L,100*k)
            C['record parameters']+=1

def phases(C):
    for t,u in product(range(1,4),repeat=2):
        labels=[(1,1,i,j) for i,j in tri(t-1)]+[(-1,1,i,j) for i,j in tri(u-1)]
        n=len(labels);D=tri(n)
        r=[[(a**(2*n-x-2*y))*b**y*comb(2*n-x-2*y,i)*comb(y,j)
             for x,y in D] for a,b,i,j in labels]
        assert index(r)[0]==n
        C['independent']+=1
        # check that small total degrees cannot give a nonzero minor.
        cols=list(zip(*r));B=[]
        for a in cols:
            if index(B+[a])[0]>len(B):B.append(a)
            if len(B)==n:break
        for k in [2,3,5,7]:
            Z=[[c*k**(i+j) for c,(_,_,i,j) in zip(v,labels)] for v in B]
            assert abs(det(Z))==abs(det(B))*k**sum(i+j for _,_,i,j in labels)
            C['scaling']+=1
    # Rational checks on combined Gram minors of rows equal modulo one to multiples of one vector
    for L in range(1,7):
        a=9**L;b=25**L;q=gcd(a-1,b-1)
        for t in range(1,6):
            B=q**t;N=t*(t+1)//2;E=tri(t-1)
            row=lambda k:[int(B*near(F(k*a**i*b**j,B))) for i,j in E]
            for x in range(1,7):
                mat=[row(x*7**r) for r in range(N)]
                for i in range(N):mat[i][i]+=B
                v=det(mat)
                assert v and v%B**(N-1)==0
                C["common"]+=1

def record(C):
    x=log(9)/log(25);z=F(1)
    for k in range(1,10001):
        y=k*x;u=(y.l+y.h+10**26)//(2*10**26)
        d=y-u if y>u else u-y
        if d<z:
            z=d
            if k<10:continue
            assert d<F(1,k) and gcd(k,u)==1
            for i in range(-k//8,k//8+1):
                j=1-(i*u+k-1)//k
                s=i*u+k*j
                if s==0:continue
                assert s>0 and i*x+j>F(3*s,4*k)
                C["near top"]+=1
        else:assert d>z
    assert C["near top"]>0

if __name__=="__main__":
    C=Counter();rank_bounds(C);phases(C);record(C);print(dict(C))

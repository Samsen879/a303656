#!/usr/bin/env python3
"""Here: python3 -I -B -S code/jordan_bound.py"""
from math import gcd,comb,prod
from itertools import product
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from jet_index import index,tri
from rms_window import log
from fractions import Fraction as F

cyclo={1:[-1,1],2:[1,1],3:[1,1,1],4:[1,0,1],5:[1]*5,6:[1,-1,1],8:[1,0,0,0,1]}

def multiply(P,Q):
    v=[0]*(len(P)+len(Q)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q):v[i+j]+=x*y
    return v

def modpow(P,h):
    d=len(P)-1
    v=[1]+[0]*(d-1)
    for _ in range(h):
        v=[x-v[-1]*z for x,z in zip([0]+v[:-1],P)]
    return v

def dilation(C):
    for i,A in cyclo.items():
        for j,B in cyclo.items():
            if i>=j:continue
            for a,b in product(range(1,4),range(1,4)):
                P=[1]
                for _ in range(a):P=multiply(P,A)
                for _ in range(b):P=multiply(P,B)
                D=(len(A)-1)*comb(a,2)+(len(B)-1)*comb(b,2)
                d=len(P)-1
                for r in (2,3,5,7,11):
                    v=abs(det([modpow(P,k*r) for k in range(d)]))
                    if gcd(r,i*j)==1:
                        assert v==r**D
                        C['dilation']+=1
                    elif v!=r**D:C['bad order']+=1
    assert C['bad order']>0
    for a,b in product(range(1,81),repeat=2):
        assert (a+b-1)**2+(a-b)**2==4*(comb(a,2)+comb(b,2))+1
        C['orders']+=1

def torsion(C):
    for n in range(1,10000):
        h=(2 if n%2 else ((1 if n%4==0 else 2)+n//2))
        assert gcd(h,n)==1
        if n%2==0:assert (h-(1 if n%4==0 else 2))%n==n//2
        C['conjugate']+=1
    for d in range(1,2000):
        assert comb(14*d+2,2)-comb(13*d+2,2)>11*d*d
        C['replace']+=1
    # Complete fat grids.  Detect all required highest jets using
    # independent coefficients on residue classes of i,j.
    for i,j in product(range(1,5),repeat=2):
        for m in (1,2,3):
            D=max(i,j)*m
            cols=tri(D)
            mat=[]
            for u,v in product(range(i),range(j)):
                for a,b in tri(m-1):
                    mat.append([(comb(k,a)*comb(l,b) if (k%i,l%j)==(u,v) else 0)
                                for k,l in cols])
            r=index(mat)[0]
            for L in (1,2):
                A=9**L;B=25**L
                z=[A**k*B**l for k,l in cols]
                assert index(mat+[z])[0]==r+1
                C['fat grid']+=1

def constants(C):
    for t in (34,50,100,500,1000):
        L=2**t;n=L**10
        assert log(L)>23
        assert 100*log(80*n)<10**22*t**2
        assert log(6*n**5*(L**90+1))<F(10**5,100)*log(L)
        assert log(1000*n)<L//100
        C['size']+=1
    assert 552**2*26<8*10**6

if __name__=='__main__':
    C=Counter();dilation(C);torsion(C);constants(C);print(C)

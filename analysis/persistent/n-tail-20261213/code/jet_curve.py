#!/usr/bin/env python3
"""Here: python3 -I -B -S code/jet_curve.py"""
from math import gcd,comb,prod
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_index import tri,index
from jet_height import gram,kernel
from inverse_jets import neg
from rms_window import log,G

def small(L,s,m,signed,cnt):
    a,b=9**L,25**L
    q0=q=gcd(a-1,b-1)
    if signed:
        while gcd(q,L)>1:q//=gcd(q,L)
    E=tri(s-1)
    # Start with (b-1)(M_1-1)-(a-1)(M_2-1), multiply by U^{m-1}.
    def coefficient(h,j):
        h-=m-1
        if h<0 or not h+j or h*j:return 0
        return (b-1 if h else 1-a)*(neg(L,h+j) if signed else int(h+j==1))
    f={(i,j):coefficient(i,j) for i,j in E}
    c=gcd(*(x for t,x in f.items() if sum(t)==m))
    assert c==q0*(L if signed else 1)
    # Also test primitive congruences with no content. The unscaled expression
    # vanishes through q^(s+1) after substitution (both coefficients contain q).
    for div,perturb in ((1,0),(q0,0),(q0,q**s)):
        # For the inverse branch (q,L)=1, so each M_i has a unique
        # preimage in q Z/q^s by lifting one digit of base q at a time.
        v={t:x//div for t,x in f.items()}
        v[s-1,0]+=perturb
        B=[[v.get((h-i,k-j),0) for h,k in E] for i,j in tri(s-m-1)]
        W=kernel(B)
        n=len(W)
        assert n==comb(s+1,2)-comb(s-m+1,2)
        h2=gram(B)
        for w in (1,2,11):
            H=max(1,sum(F(abs(x),w**sum(t)) for t,x in v.items()))
            assert h2<=H**(2*len(B))*w**(2*n*(s-1))
        need=q**s//gcd(q**s,(c//div)**(s-m))
        for N in (1,2,s-1):
            Z=tri(N)
            def coef(i,j,h,k):
                return (neg(L*i,h)*neg(L*j,k) if signed else comb(i,h)*comb(j,k))
            T=[[coef(i,j,h,k) for i,j in Z] for h,k in E]
            R=[[sum(x*y for x,y in zip(row,col)) for col in zip(*T)] for row in W]
            r,t=index(R)
            vals=[a**i*b**j for i,j in Z]
            u,y=index(R+[vals])
            if u>r:
                assert y%(need*t)==0
                cnt['independent']+=1
                cnt['nontrivial']+=int(need>1)
            else:cnt['dependent']+=1
            cnt['rank loss']+=r<n
            I=[]
            for z in R:
                if index(I+[z])[0]>len(I):I.append(z)
            assert len(I)==r
            assert gram(I)<=h2*index(I)[1]**2*sum(x*x for z in T for x in z)**r
            cnt['height']+=1

def parameters():
    cnt=Counter()
    for v in (1,2,3,10,100,10**4,10**8):
        for m in (1,2,4,30,1000,10**6):
            s,N=512*v*v*m,64*v*m
            n=comb(s+1,2)-comb(s-m+1,2)
            M=comb(N+2,2)
            assert 8*n<=N*N and 8*(M-n)>=3*N*N
            assert 2*n<=16*v*m*(N+2)
            for H in (2*m,100*m,100000*m*m):
                L=10**5*v**3*m*H
                assert log(s).h+2*N*G<s*G//2
                assert s*(F(L,v)-H)>s*s*H+2*N*L*F(322,100)+2*N
                assert F(s*s*H,M-n)+F(log(M).h,G)<200*v*v*H
                d=16*v*m
                assert 2*d*(200*v*v*H+3*d)<2*L
                cnt['large choices']+=1
    assert log(25).h*100<322*G
    print(cnt)

if __name__=='__main__':
    C=Counter()
    for L in (3,5,9,15,21,45,63):
        for s in (4,5,6):
            for m in (1,2):
                for b in (False,True):
                    small(L,s,m,b,C)
    print(C)
    parameters()

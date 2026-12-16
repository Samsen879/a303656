#!/usr/bin/env python3
"""Here: python3 -I -B -S code/jet_encoding.py"""
from math import gcd,comb
from collections import Counter
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_index import tri,index
from jet_height import gram
from square_lift import mul,norm,raised
from inverse_jets import basis
from rms_window import log,G

def add(P,Q,c=1):
    D=Counter(P)
    for k,u in Q.items():D[k]+=c*u
    return {k:u for k,u in D.items() if u}

def step(i,L):
    P={(0,0):1}
    for n,e in enumerate(L):P=mul(P,{(0,0):-1,((e,0) if n<i else (0,e)):1})
    return P

def jet(P,s):
    return {k:h for k in tri(s-1)
            if (h:=sum(c*comb(x,k[0])*comb(y,k[1]) for (x,y),c in P.items()))}

def encoding(P,s,B):
    m=min(map(sum,P))
    assert 1<=m<s and max(map(abs,P.values()))<=B**m
    J=P.copy();F={}
    for i,j in tri(s-1):
        t=i+j
        c=J.get((i,j),0)
        if not c:continue
        assert t>=m
        a,r=divmod(c,B**t)
        assert abs(a)<=(s*s+s**3)*2**s+1
        Q=add({},step(i,[B]*t),a)
        for k in range(t):
            r,z=divmod(r,B)
            if z:Q=add(Q,step(i,[B]*k+[z]+[1]*(t-k-1)))
        assert r==0
        F=add(F,Q)
        J=add(J,jet(Q,s),-1)
        assert not J.get((i,j),0)
    assert not J and jet(F,s)==P
    assert max(map(sum,F))<=s*B and norm(F)<2**(10*s)
    # Mod 2 force F(1,Y) to have a simple zero at Y=0.
    for j in (0,1):
        if sum(c for (x,y),c in F.items() if y==j)%2!=j:
            F=add(F,mul({(0,j):1},step(0,[1]*s)))
    assert all(sum(c for (x,y),c in F.items() if y==j)%2==j for j in (0,1))
    t=2**B.bit_length()
    C=add(step(s,[t]*s),F,2)
    assert max(map(sum,C))==s*t and norm(C)<2**(12*s)
    assert jet(C,s)=={k:2*v for k,v in P.items()}
    assert max(x for x,y in C)==s*t and C[s*t,0]==1
    return C

def real(s,M,L,cnt):
    a,b=9**L,25**L
    q=gcd(a-1,b-1)
    B=b
    H={(M,0):B**M,(0,M):-1}
    P=mul(H,{(1,0):(b-1)//q,(0,1):-(a-1)//q})
    C=encoding(P,s,B*B)
    assert sum(c*pow(a,i,q**s)*pow(b,j,q**s) for (i,j),c in C.items())%q**s==0
    cnt['real']+=1
    for n in (s-2,s-1):
        if n<M+1:continue
        E=tri(s-1);T=tri(n);B0=tri(s-M-2)
        rows=[[comb(i,u)*comb(j,v) for i,j in T]+
              [-P.get((u-i,v-j),0) for i,j in B0] for u,v in E]
        ker=[v[:len(T)] for v in basis(rows)]
        l=len(ker)
        assert l and index(ker)[0]==l
        assert gram(ker)>=index(ker)[1]**2*B**(2*l*M)
        cnt['saturated']+=1

def parameters():
    count=0
    for v in (1,2,10,1000):
        for M in (8,9,10,16,67,10**3,10**12,2**500):
            L=M*M*((log(M).h+G-1)//G)
            s=1024*v*v*M;t=M//2
            R=-(-10**5*v*v*L//(M*M))
            assert R*t*comb(t+2,2)*log(2).l>s*L*log(9).h
            assert log(4*s).h-log(M).l<R*log(2).l
            for m in {M,M+t}:
                n=64*v*m
                S=512*v*v*m
                assert n<S<=s and 8*(comb(n+2,2)-m*S)>=3*n*n
                assert 2*M<=2*m<=3*M
                count+=1
    print('parameters',count)
if __name__=='__main__':
    rng=Random(42)
    C=Counter()
    for s in (3,4,5,6,8,10):
        for m in {1,2,s//2,s-1}:
            for B in (2,3,7,10,19):
                P={k:rng.randint(-B**m,B**m) for k in tri(s-1) if sum(k)>=m}
                P[m,0]=-B**m
                encoding({k:v for k,v in P.items() if v},s,B)
                C['boxes']+=1
    for L in (1,3,5,21):
        for s in (5,6,7):
            for M in range(1,s-2):real(s,M,L,C)
    print(C)
    parameters()

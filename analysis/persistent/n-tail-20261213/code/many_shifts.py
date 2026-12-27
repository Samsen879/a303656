#!/usr/bin/env python3
"""From here: python3 -I -B -S code/many_shifts.py"""
from collections import Counter,defaultdict
from math import comb,prod
from itertools import product,permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac
from coupled_cosets import rank

def choose(e,j):
    return (-1)**j*comb(j-e-1,j) if e<0 else comb(e,j)
def mul(a,b,p):
    out=[0]*len(a)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:len(out)-i]):out[i+j]+=x*y
    return [x%p for x in out]
def powlin(e,z,l,p):
    return [choose(e,k)*pow(z,e-k,p)%p for k in range(l)]
def col(c,t,n,H,l,p):
    out=[1]+[0]*(l-1)
    for x,e in zip(c,n):
        if e:out=mul(out,powlin(e*H,t-x,l,p),p)
    return out
def seen(V,p):
    B={}
    for u in V:
        v=u[:]
        for j,x in enumerate(v):
            if not x:continue
            if j not in B:
                B[j]=[y*pow(x,-1,p)%p for y in v]
                break
            for k in range(j,len(v)):v[k]=(v[k]-x*B[j][k])%p
    return set(B)
def growth():
    C=Counter()
    for r,B in ((2,2),(3,2),(2,5),(3,3),(4,2),(5,2)):
        H=10*r*r*B**(r-1)
        d=r*(B-1)
        p=1000003
        assert fac(p)=={p:1} and H*d<p
        M=B**r
        l=(r+1)*(9*M//10)+1
        for c,t in [(list(range(1,r+2)),0),([2**i for i in range(r+1)],11)]:
            for s in (-1,1):
                V=[col(c,t,[-s*sum(a)]+[s*x for x in a],H,l,p)
                   for a in product(range(B),repeat=r)]
                A=seen(V,p)
                assert {0,1}<=A and len(A)*10>=9*M
                E={0}
                for _ in range(4*(r+1)):E={u+v for u in E for v in A if u+v<l}
                for n in range(1,l):
                    assert 4*(r+1)*sum(x<=n for x in A if x)>=n
                    assert 2*sum(x<=n for x in E if x)>n
                    C["prefix"]+=1
                assert set(range(l))<={u+v for u in E for v in E}
                C["rank"]+=len(A);C["cases"]+=1
    print(C)

def jets():
    C=Counter()
    for p in fk.inert_primes(7,140):
        h,g=fk.periods(p)
        for H,f in ((h,g),(g,h)):
            if min(f,H)<3:continue
            S=defaultdict(list)
            for y in range(1,p):
                if pow(y,f,p)==1 and y!=1:S[pow(1-y,H,p)].append(y)
            for b,J in S.items():
                if len(J)<3:continue
                q=max(d for d in divisors(f) if d<=23)
                if q<3:continue
                C["sets"]+=1; Z=set(J)
                for z in range(1,p):
                    if not(pow(z,q,p)==1 and all(pow(z,q//a,p)!=1 for a in fac(q))):continue
                    A=defaultdict(list)
                    for y in range(1,p):
                        if pow(y,f,p)!=1:continue
                        good=[j for j in range(q) if y*pow(z,j,p)%p in Z]
                        for tup in permutations(good,3):
                            A[tup].append(pow(y,-1,p))
                    cnt=sum(map(len,A.values()))
                    if len(J)*q>=8*f:
                        assert cnt*(2*f)**3>=f*len(J)**3*q*(q-1)*(q-2)
                        C["averages"]+=1
                    for tup,ts in sorted(A.items())[:3]:
                        c=[pow(z,j,p) for j in tup]
                        for t in ts[:4]:
                            assert len({pow(t-x,H,p) for x in c})==1
                            for m in [2,3,5]:
                                # inputs are Taylor polynomials in X-t, all reductions modulo u^m
                                n=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]
                                Mat=[]
                                for a in n:
                                    P=col(c,t,a,H,m,p)
                                    Pi=col(c,t,[-x for x in a],H,2*m,p)
                                    Q=[mul(P,[comb(i+j,j)*Pi[i+j]%p for i in range(m)],p)
                                       for j in range(m)]
                                    R=[sum((-1)**j*Q[j][u-j] for j in range(u+1))%p for u in range(m)]
                                    assert R==[v*pow(P[0],-1,p)%p for v in P]
                                    Mat.append([u[0] for u in Q]+P[:1])
                                    C["Taylor coefficients"]+=m
                                assert rank(Mat,p)<=m
                                C["first blocks full"]+=int(rank(Mat,p)==m)
                                C["agreements"]+=1
                        C["tuples"]+=1
    print(C)
    assert C["agreements"] and C["averages"]
if __name__=="__main__":
    growth();jets()

#!/usr/bin/env python3
"""From here: python3 -I -B -S code/fibre_genus.py"""
from collections import Counter,defaultdict
from math import comb,prod
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from many_shifts import fk,mul,choose,seen,rank

def nullspace(A,n,p):
    B={}
    for row in A:
        v=[x%p for x in row]
        for j in range(n):
            x=v[j]
            if not x:continue
            if j not in B:
                B[j]=[y*pow(x,-1,p)%p for y in v];break
            v=[(a-x*b)%p for a,b in zip(v,B[j])]
    for free in range(n):
        if free in B:continue
        v=[0]*n
        v[free]=1
        for j in sorted(B,reverse=True):
            v[j]=-sum(a*b for a,b in zip(v,B[j]))%p
        yield v

def comps(n,s):
    if s==1:yield (n,);return
    for i in range(n+1):
        for a in comps(n-i,s-1):yield (i,)+a

def powers(p,H,C,t,d,l):
    L={}
    for c in C:
        for i in range(d+1):
            L[c,i]=[comb(H*i,j)*pow(-c,j,p)*pow(1-c*t,H*i-j,p)%p
                    if H*i>=j else 0 for j in range(l)]
    for a in comps(d,len(C)):
        v=[1]+[0]*(l-1)
        for c,i in zip(C,a):
            if i:v=mul(v,L[c,i],p)
        yield v

def groups(p,H,C):
    ret=defaultdict(list)
    for t in range(p):
        a=[pow(1-s*t,H,p) for s in C]
        if min(a)>0:
            ret[tuple(x*pow(a[0],-1,p)%p for x in a)].append(t)
    return list(ret.values())

def genus():
    cnt=Counter()
    for p in fk.inert_primes(7,90):
        for H in set(fk.periods(p)):
            if H<3 or H>22:continue
            for C in ([1,2,3,4],[1,3,5,6,7]):
                if len(set(c%p for c in C))<len(C) or p in C:continue
                d=next((a for a in range(1,6) if
                       len(seen(powers(p,H,C[:-1],pow(C[-1],-1,p),a,H),p))==H),None)
                if d is None:continue
                S=groups(p,H,C)
                s=len(C)
                W=H*(d-1)+1
                z=sum((len(J)-1)**2 for J in S)
                g=sum(max(0,len(J)-1-(s-1)*j) for J in S for j in range(len(J)))
                assert z<=2*(s-1)*g and g<=W
                cnt["groups"]+=len(S);cnt["nontrivial"]+=sum(len(J)>1 for J in S)
                cnt["loss"]+=g
                for n in (d,d+1,d+3):
                    m=n*H+1
                    V=list(powers(p,H,C,0,n,m))
                    b=m-rank(V,p)
                    assert b<=W
                    if m>=sum(len(J)*((len(J)-2)//(s-1)+1) for J in S if len(J)>1):
                        assert b>=g;cnt["CRT"]+=1
                    else:cnt["short"]+=1
                # intersection, using the left null space
                n=2*d+1;m=n*H+1
                V=list(powers(p,H,C,0,n,m))
                E=list(nullspace(V,m,p))
                assert len(E)<=W
                for k in [1,2,4]:
                    if k>H:continue
                    M=[e[:m-k] for e in E]+[e[k:] for e in E]
                    A=list(nullspace(M,m-k,p))
                    assert len(A)>=m-k-2*W>0
                    v=A[0]
                    for e in E:
                        assert sum(x*y for x,y in zip(v,e))%p==0
                        assert sum(x*y for x,y in zip(v,e[k:]))%p==0
                    if k==1:
                        for J in S:
                            if len(J)<2:continue
                            for t in J:
                                assert sum(x*pow(t,i,p) for i,x in enumerate(v))%p==0
                                cnt["forced roots"]+=1
                    cnt["intersections"]+=1
                cnt["cases"]+=1
    print(cnt)

def axis():
    cnt=Counter()
    for p in fk.inert_primes(7,331):
        h,g=fk.periods(p)
        for H,f in {(h,g),(g,h)}:
            if min(H,f)<4:continue
            c=[t for t in range(1,p) if pow(t,f,p)==1][:3]
            if len(c)<3:continue
            r=len(c)
            S=next(J for J in groups(p,H,c) if 0 in J)
            D=defaultdict(list)
            for t in S:
                if t:D[pow(t,f,p)].append(t)
            for gamma,T in D.items():
                if len(T)<5:continue
                m=11;L=11;J=1
                for j in range(3):
                    A=[]
                    for t in T:
                        v=[]
                        for ex in product(range(3),repeat=2):
                            n=(-sum(ex),)+ex
                            R=[1]+[0]*j
                            for a,b in zip(c,n):
                                u=-a*t*pow(1-a*t,-1,p)%p
                                R=mul(R,[choose(H*b,k)*pow(u,k,p)%p for k in range(j+1)],p)
                            for l in [0,1,p+2]:
                                v.append(sum(R[k]*comb(f*l,j-k)*pow(gamma,l,p)
                                             for k in range(j+1))*pow(prod(1-a*t for a in c),j,p)%p)
                        A.append(v)
                    co=[[pow(t,k,p) for t in T] for k in range(1+r*j)]
                    assert rank([list(row) for row in zip(*A)]+co,p)==rank(co,p)
                    cnt["jet ranks"]+=1
                if (len(T)-r*J)*(m-(r+1)*J)<=(r*J+1)*L:continue
                # independent coefficients of B_j(X,T), with the diagonal constraints
                for j in range(1+J):
                    M=[[pow(t,u,p)*comb(k,l)*pow(t,k-l,p)%p
                        for u in range(r*j+1) for k in range(L+1)]
                        for t in T for l in range(m-j)]
                    assert rank(M,p)==(r*j+1)*(L+1)
                    cnt["diagonal"]+=1
                assert f%p and gamma
                assert rank([[comb(f*l,j)*pow(gamma,l,p)%p for j in (0,1)]
                             for l in (0,p+2)],p)==2
                cnt["sparse"]+=1
    print(cnt)
    assert cnt["diagonal"]>0
if __name__=="__main__":
    axis();genus()

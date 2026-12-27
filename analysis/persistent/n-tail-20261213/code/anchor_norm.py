#!/usr/bin/env python3
"""Here: python3 -I -B -S code/anchor_norm.py"""
from collections import Counter,defaultdict
from itertools import combinations
from fractions import Fraction
from pathlib import Path
from math import gcd,comb,prod
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk, divisors
from quiet_torsion import subgroup

def trim(a):
    while a and a[-1]==0:a.pop()
    return a

def add(a,b,k=1):
    c=list(a)+[0]*max(0,len(b)-len(a))
    for i,v in enumerate(b):c[i]+=k*v
    return trim(c)

def mul(a,b):
    c=[0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)

def div(a,b):
    a=trim(list(a))
    assert b[-1]==1
    q=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        k=len(a)-len(b)
        q[k]=a[-1]
        for j,x in enumerate(b):a[k+j]-=q[k]*x
        trim(a)
    return q,a

@cache
def phi(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in divisors(n)[:-1]:
        a,r=div(a,phi(d))
        assert not r
    return a

def determinant(M):
    n=len(M)
    d=s=1
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return 0
        if i!=j:
            M[i],M[j]=M[j],M[i]
            s=-s
        v=M[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                w=M[i][k]*v-M[i][j]*M[j][k]
                assert w%d==0
                M[i][k]=w//d
        d=v
    return s*d

def norm(g,q):
    n=len(phi(q))-1
    A=[]
    for i in range(n):
        r=div([0]*i+g,phi(q))[1]
        A.append(r+[0]*(n-len(r)))
    return determinant(A)

def one_minus(j):
    assert j>=1
    return [1]+[0]*(j-1)+[-1]

def evalpoly(f,x,p):
    v=0
    for a in reversed(f):v=(v*x+a)%p
    return v

@cache
def relation(H,i,k):
    # Norm over primitive H-th roots of (1-x^k)U - (1-x^i)W, W=1.
    n=len(phi(H))-1
    vals=[norm(add([-a for a in one_minus(i)],one_minus(k),u),H) for u in range(n+1)]
    L=[1]
    F=[]
    for j in range(n+1):
        F=add(F,L,vals[0])
        vals=[v-u for u,v in zip(vals,vals[1:])]
        L=[Fraction(x,j+1) for x in mul(L,[-j,1])]
    assert len(F)==n+1 and all(int(x)==x for x in F)
    assert sum(map(abs,F))<=4**n
    return list(map(int,F))

def homogeneous_mod(F,u,v,p):
    return sum(a*pow(u,j,p)*pow(v,len(F)-1-j,p) for j,a in enumerate(F))%p

def norm_at(F,j,k,q):
    vals=[]
    for i,a in enumerate(F):
        b=[a]
        for r in range(len(F)-1):b=div(mul(b,one_minus(j if r<i else k)),phi(q))[1]
        vals=add(vals,b)
    return norm(vals,q)

def panel():
    st=Counter()
    for p in fk.inert_primes(5,1000):
        h,g=fk.periods(p)
        for H,G,a,b in [(h,g,3,5),(g,h,5,3)]:
            if H>50:continue
            Y=subgroup(p,H)
            log={pow(Y,i,p):i for i in range(H)}
            for f in divisors(G):
                if not 3<=f<=min(H,21):continue
                z=subgroup(p,f)
                for c,d in fk.CLASSES:
                    W=[a**c*pow(Y,j,p)%p for j in range(H)]
                    A=b**d
                    groups=defaultdict(set)
                    for y in [pow(z,j,p) for j in range(f)]:
                        for x in W:
                            t=(x+A*y)%p
                            if t:groups[t].add(y)
                    t=max(groups,key=lambda v:len(groups[v]))
                    S=groups[t]
                    if len(S)<3:continue
                    for q in divisors(f):
                        if q<3:continue
                        w=pow(z,f//q,p)
                        P=[pow(w,j,p) for j in range(q)]
                        seen=set()
                        for y in sorted(S):
                            Z=A*y*pow(t-A*y,-1,p)%p
                            assert Z and Z not in seen
                            seen.add(Z)
                            table={}
                            for j in range(1,q):
                                y1=y*P[j]%p
                                if y1 not in S:continue
                                X=(t-A*y1)*pow(t-A*y,-1,p)%p
                                assert X==(1+(1-P[j])*Z)%p
                                table[j]=log[X]
                                st['ratios']+=1
                            if len(table)>=2:
                                j,k=list(table)[:2]
                                F=relation(H,table[j],table[k])
                                assert homogeneous_mod(F,1-P[j],1-P[k],p)==0
                                if st['norms']<900:
                                    n=norm_at(F,j,k,q)
                                    if n:
                                        assert n%p==0
                                        assert abs(n)<=(sum(map(abs,F))*2**(len(F)-1))**(len(phi(q))-1)
                                        st['norms']+=1
                                        if q<f:st['proper']+=1
                                    else:st['zero']+=1
                                st['tables']+=1
                        assert len(seen)==len(S)
                        for s in range(1,q):
                            few=sum(sum(y*zz%p in S for zz in P)<=s for y in S)
                            assert few<=s*(f//q)
                            if len(S)-s*(f//q)>1:st['surplus']+=1
                        # Root-count implication on non-homogeneous polynomials, including the boundary.
                        B=[1]
                        for v in sorted(seen):B=mul(B,[-v,1])
                        assert len(B)==len(seen)+1 and B[-1]==1
                        assert all(not evalpoly(B,v,p) for v in seen)
                        D=min(len(seen)-1,6)
                        V=[[pow(x,i,p) for i in range(D+1)] for x in sorted(seen)[:D+1]]
                        assert determinant(V)%p
                        st['sets']+=1
    print(dict(sorted(st.items())))

def scalars():
    for K in [2**i for i in (16,32,64,128,1024)]:
        r=5*K**12
        s=K**3
        assert s*K**8<=K**12//2 and K**16>r
        assert 20*K+3*r.bit_length()<s//2
        assert 2*r<K**16 and 5*K**12*3*K**18<=K**32
        assert K*K**16<2**min(100000,K)
    for r in range(2,31):
        for s in range(1,r+1):
            d=r//2
            actual={tuple(i for i in a if i>=s) for a in combinations(range(r),d)} if r<=11 else None
            if actual is not None:assert len(actual)<=2**(r-s)
            assert comb(r,d)*(r+1)>=2**r
    print('constant and projection checks passed')

if __name__=='__main__':
    scalars()
    panel()

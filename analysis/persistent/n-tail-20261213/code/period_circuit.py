#!/usr/bin/env python3
"""Here: python3 -I -B -S code/period_circuit.py"""
from itertools import product
from collections import Counter,defaultdict
from math import prod,gcd
Q=(29,31,37,95)
P=(29,58,120,149,186,128,66,0,95)
lam=(16,8,31,1)
R=((0,1,7),(2,3),(4,5),(6,8)),((1,2),(5,6)),((3,4),(0,6)),((7,8),)
H=prod(Q)
assert H==3159985
SIG=(-1,-1,1,-1,1,-1,1,2,-1)

def grids():
    cnt=0
    for i,M in enumerate(Q):
        assert gcd(M,H//M)==1
        for row in R[i]:
            assert tuple(j for j,x in enumerate(P) if (x-P[row[0]])%M==0)==row
        for j,h in enumerate(P):
            for v in set((0,int(j in (7,8)))):
                for k,e in product(range(4),range(2)):
                    u=(k*lam[i]+e*(475+29*v))%M
                    if not k and (not e or (i==3 and not v)):assert u==0;continue
                    assert 0 not in (u,(h-u)%M,(h+u)%M),(i,j,v,k,e)
                    cnt+=1
    print('macro inequalities',cnt)
    for m in (0,1,2):
        for match in (True,False):
            x=shiftcode(m,match)
            assert 0<x<H
            assert all(x%q==(l if match or m!=k else 0) for k,(q,l) in enumerate(zip(Q,lam)))
            print('shift code',m,match,x)
    assert 2*(3*H+504+186)<95*210000

def shiftcode(m,match):
    return sum((h if match or m!=i else 0)*(H//q)*pow(H//q,-1,q)
               for i,(q,h) in enumerate(zip(Q,lam)))%H

def snake(n):
    points=[(2*i,2*j) for i in range(n) for j in (range(n) if i%2==0 else reversed(range(n)))]
    V=[((x1-x)//2,(y1-y)//2) for (x,y),(x1,y1) in zip(points,points[1:])]
    V.append((0,1))
    return list(zip(points,V))

def trial(L,n):
    assert L%2 and 8*n<=L
    S=snake(n);N=n*n
    full=Counter();core={};rows={};marked=set()
    M=(29*L,31*L,37*L,95*L-2)
    key=lambda m,x:(m,x[0]%M[m],x[1]%M[m])
    for i,((a,b),(c,d)) in enumerate(S):
        active=list(range(8+(i<N-1)))
        X=[(a+c*P[j]*L,b+d*P[j]*L) for j in active]
        match=[set() for j in active]
        for m in range(3):
            for rr in R[m]:
                if i==N-1 and 8 in rr:continue
                for j in rr:match[j].add(m)
                r=key(m,X[rr[0]])
                assert r not in rows
                rows[r]={X[j] for j in rr}
        if i>0:
            r=key(3,X[7])
            assert r not in rows
            rows[r]={X[7],prev}
            match[7].add(3)
        if i<N-1:
            match[8].add(3)
            prev=X[8]
        for j,x in enumerate(X):
            assert x not in core;core[x]=(i,j)
            K=[shiftcode(m,m in match[j])*L for m in range(3)]
            K.append(5*M[3]+(3 in match[j])*M[0])
            for mask in range(16):
                u=sum(k for r,k in enumerate(K) if mask>>r&1)
                y=(x[0]-u,x[1]-u)
                if mask:marked.add(y)
                full[y]+=(-1)**mask.bit_count()*SIG[j]*2**(N-i-1)
    assert len(core)==9*N-1 and len(rows)==9*N-2
    assert not set(core)&marked
    seen=defaultdict(set)
    for x in core:
        for m in range(4):
            r=key(m,x)
            if r in rows:seen[r].add(x)
    assert seen==rows
    assert all(key(m,x) not in rows for x in marked for m in range(4))
    assert all(sum(full[x] for x in row)==0 for row in rows.values())
    buckets=Counter()
    for x,t in full.items():
        for m in range(4):buckets[key(m,x)]+=t
    assert all(t==0 for t in buckets.values())
    assert sum(map(abs,full.values()))<160*2**N
    off=3*H*L+1000*L
    assert all(0<=k+off<=10**7*L for x in full for k in x)
    assert max(max(x[0],0)+max(x[1],0) for x in marked)<186*L
    # Integral exponent estimates for all shared positive powers.
    assert 9**10<25**7 and 25>2
    print('L,side,core,rows,marked,full rows,norm/core',L,n,len(core),len(rows),
          len(marked),len(buckets),sum(map(abs,full.values()))//2**N)

def seed():
    rows=[(25,23),(15,3),(9,6),(15,9),(25,19),(15,4),(9,4)]
    cols=[198,168,24,144,169,49,148]
    for i,x in enumerate(cols):
        assert {j for j,(q,y) in enumerate(rows) if (x-y)%q==0}=={i,(i+1)%7}
    print("seed, odd cycle",len(cols))

if __name__=='__main__':
    assert __debug__
    seed();grids()
    for n in (2,3,6,10,20):trial(1000001,n)
    trial(1009,12)

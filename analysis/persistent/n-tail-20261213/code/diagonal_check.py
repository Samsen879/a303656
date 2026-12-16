#!/usr/bin/env python3
"""Replay: python3 -I -B code/diagonal_check.py .work/dgsmall.txt .work/dgsmL.txt ; python3 -I -B code/diagonal_check.py .work/dg0*.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod,isqrt,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from itertools import product

Z=1<<68
G=10**18

def down(x):
    assert x>=0
    return isqrt((x.numerator*Z*Z)//x.denominator)

def up(x):
    return -(-x.numerator//x.denominator)

def kappa(q):
    return F(4,3) if q<=31 else F(1)

def invsqrt_bound(l,entries,total,A):
    # z_e^2 = trial(e) times the exact weight marginal. Missing exponents may be omitted.
    I=F(4,3) if l<=31 else F(2)
    left=total-sum(w for k,w in entries.values())
    assert left>=0
    a=F(left,total)
    res=a
    e=0
    for f,(k,w) in sorted(entries.items()):
        assert 0<=e<f<=40 and 0<k<=1024*A and w>0
        b=F(w*k,total*A)
        ratio=(I*I if e==0 else F(1))/l**(f-e)
        den=I-ratio*(1 if e==0 else I)
        assert den>0
        res+=(b+ratio*a-2*F(down(ratio*a*b),Z))/den
        a=b
        e=f
    assert res>0
    return res

def dual(data,total,A,B):
    if not total:
        assert not data
        return 0
    D=Z
    for l,entries in sorted(data.items()):
        D=up(D*invsqrt_bound(l,entries,total,A))
    assert D>0
    return G*total*Z//(B*D)

def order_rows(lo,hi,Q,mode):
    rows=defaultdict(lambda:defaultdict(list))
    counts=[0,0,0]
    for p in fk.primes_upto(hi):
        if p<=lo or not fk.is_inert(p):continue
        counts[0]+=1
        if max(fac((p-1)//2))>Q: continue
        counts[1]+=1
        h,g=fk.periods(p)
        D=lcm(h,g)
        if (h!=g if mode=='eq' else max(h,g)!=D):continue
        counts[2]+=1
        q=max(fac(D))
        L=q**fac(D)[q]
        rows[q][D//L].append(L)
    return counts,rows

def checkrow(q,rows,data,n,m,total,A,B):
    assert sum(map(len,rows.values()))==n and len(rows)==m
    freq=defaultdict(Counter)
    W=0
    for u,Ls in rows.items():
        mass=kappa(q)*sum(F(1,L) for L in Ls)**2/u
        # An absent positive exponent means all corresponding nonnegative floor weights are zero.
        for l,e in fac(u).items():
            if e not in data.get(l,{}):
                mass=0
                break
            mass*=F(data[l][e][0],A)
        w=int(mass*B)
        W+=w
        if w:
            for l,e in fac(u).items():freq[l][e]+=w
    assert total==W
    assert {l:{e:w for e,(k,w) in z.items()} for l,z in data.items()}==freq

def run(path):
    with open(path) as f:
        header=f.readline().split()
        assert header[0]=='data' and len(header)==11
        lo,hi,Q=map(int,header[1:4])
        mode=header[4]
        assert mode in ('eq','long')
        A,B,steps,*counts=map(int,header[5:])
        assert A==21 and B==66 and 0<=steps<=50
        A,B=1<<A,1<<B
        small=hi<=10**6
        if small:
            cc,rows=order_rows(lo,hi,Q,mode)
            assert cc==counts
        primes=set(fk.primes_upto(Q))
        result=Counter()
        q=n=seen=ng=0
        data=None
        for line in list(f)+['q 0 0 0 0']:
            a=line.split()
            if a[0]=='q':
                if q:
                    if small:checkrow(q,rows.pop(q),data,n,m,total,A,B)
                    band=next(v for v in (3,31,97,997,10000) if q<=v)
                    result[band]+=dual(data,total,A,B)
                old=q
                q,n,m,total=map(int,a[1:])
                if q:
                    assert q in primes and q>old and n>=m>=1 and 0<=total<2**64
                    data=defaultdict(dict)
                    seen+=n
                    ng+=m
                continue
            l,e,k,w=map(int,a)
            assert l in primes and 3<=l<q and e not in data[l]
            data[l][e]=(k,w)
        assert seen==counts[2]
        if small:assert not rows
    print('range',lo,hi,Q,mode,*counts,ng,'lower/e18',sum(result.values()),
          *(result[v] for v in (3,31,97,997,10000)))
    return lo,hi,mode,sum(result.values())

def test():
    # Inverse formula verified by rational triangular factors after rescaling.
    checked=0
    for l in (3,5,31,37,211):
        I=F(4,3) if l<=31 else F(2)
        for E in ((0,1),(0,1,2,3),(0,2,5,7),(0,3,5,9,11)):
            t=len(E)
            J=[[F(l**min(i,j))*(I if i or j else 1) for j in E] for i in E]
            # J = diag(l^(e/2)) L diag(l^(e/2)).
            T=[[int(i==j) for j in range(t)] for i in range(t)]
            T[1][0]=-I
            for j in range(2,t):T[j][j-1]=-1
            for i,j in product(range(t),repeat=2):
                w=sum(T[i][a]*T[j][b]*J[a][b] for a,b in product(range(t),repeat=2))
                if i!=j:assert not w
                elif i==0:assert w==1
                else:assert w==I*(l**E[i]-(I if i==1 else 1)*l**E[i-1])
                checked+=1
            y=[F((i+2)**2,l**e) for i,e in enumerate(E)]
            g=[sum(J[i][j]*y[j] for j in range(t)) for i in range(t)]
            rho=[g[i]*y[i] for i in range(t)]
            # z_i = g_i/l^(e_i/2), so z L^-1 z = y^t J y.
            s=g[0]**2
            for i in range(1,t):
                s+=(g[i]-(I if i==1 else 1)*g[i-1])**2/(I*(l**E[i]-(I if i==1 else 1)*l**E[i-1]))
            assert s==sum(rho)
    print('rational matrix entries',checked)

if __name__=='__main__':
    assert __debug__
    test()
    rows=[run(path) for path in sys.argv[1:]]
    if rows and len(set(r[2] for r in rows))==1:
        rows.sort()
        assert all(a[1]<=b[0] for a,b in zip(rows,rows[1:]))
        print('sum of disjoint windows / 1e18',sum(r[3] for r in rows))

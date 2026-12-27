#!/usr/bin/env python3
"""Here: python3 -I -B -S code/factor_price.py [ .work/full4.bin ]"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt
from pathlib import Path
from struct import iter_unpack
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac,divisors,Cell,fk,fee,strip
from psd4 import E

def radical(n):return prod(fac(n))

def bonus(n):return prod(max(F(1),F(l**(e-1),e**12)) for l,e in fac(n).items())

def split(M,h,g,q):
    A,B=sorted((M//h,M//g))
    C=gcd(A,B);Q=M//strip(M,q);c=strip(C,q)
    assert M==Q*c*strip(lcm(h,g),q)
    return A,B,C,Q,c,Q*c//radical(c)

def rates(X,A,B,C,q,G,half=1):
    W=F(0);R=F(0);U=F(0);sel=0
    for m in divisors(lcm(A,B)):
        u=gcd(A,m);v=gcd(B,m)
        assert lcm(u,v)==m and u*v==m*gcd(m,C)
        w=min(F((u*v)**2),F(X,m*m))
        W=max(W,w)
        r=w*bonus(m)**2
        R=max(R,r)
        if r*G*G>U:
            U=r*G*G;sel=m
    price=A**4*q**half
    if A**8<=X*C*C:
        assert price<=W*q*q
    return [price<=w for w in (W*q*q,W*G*G,R*G*G)],sel

def checks():
    cnt=Counter()
    for j in range(7,17):
        X=2**j
        groups=defaultdict(list)
        for p in fk.inert_primes(X+1,2*X):
            M=(p-1)//2
            h,g=fk.periods(p)
            x=Cell(h,g)
            q=x.ell
            A,B,C,Q,c,G=split(M,h,g,q)
            assert q**fac(M)[q]==Q and c%q
            groups[q].append((x,M,A,Q,c,G))
            for u in divisors(A):
                for v in divisors(B):
                    m=lcm(u,v)
                    assert u*v<=m*gcd(m,C)
                    cnt['test divisors']+=1
            yes,sel=rates(X,A,B,C,q,G)
            if yes[-1]:cnt['neutral pass']+=1
            if Q!=q:cnt['high Q']+=1
            if G!=Q:cnt['high c']+=1
            cnt['total']+=1
        for q,rows in groups.items():
            tot=F(0);norms=defaultdict(F)
            pay=defaultdict(F);charge=F(0)
            for x,M,A,Q,c,G in rows:
                J=prod(e**2 for e in fac(c).values())
                tau=len(divisors(M))
                w=8*(1+j)*A*A
                pay[Q,c]+=F(w*len(divisors(x.r))**3,X*Q*c)
                charge+=F(w*tau**5,X*G)
                assert J<=tau**2
                for y,N,B,R,d,_ in rows:
                    v=E(x,y)
                    assert v>=fee(x,y)
                    tot+=v;cnt['pairs']+=1
                    if (Q,c)==(R,d):norms[Q,c]+=v
            assert len(norms)==len(pay)
            alpha=0;beta=0
            for (Q,c),price in norms.items():
                assert price<=pay[Q,c]
                w=F(1,radical(c)*prod(e**2 for e in fac(c).values()))
                alpha+=w;beta+=price/w
            assert tot<=alpha*beta and beta<=charge
            assert alpha<=(1+j)*(1+j)**2
            cnt['groups']+=len(pay)
    for l in [3,5,13,101,5009]:
        for e in range(1,13):
            b=bonus(l**e)
            assert b==max(F(1),F(l**(e-1),e**12))
            if b>1:cnt['bonus']+=1
    print('small',sorted(cnt.items()))

def scales():
    for k in range(256,8000):
        v=32*k-1
        assert 10*k+12<=v*32//100
        assert v+2<2**(v//100)
        assert 2**(v//16)>=1000*k
        assert 2**(v//20)>10**8*(v+1)
        assert 2**(v//2)>32*k
    print('scales',8000-256)

def cases():
    cnt=Counter()
    for M in range(3,3000,2):
        for A in divisors(M):
            for B in divisors(M):
                if B<A or A==M:continue
                C=gcd(A,B);q=max(fac(M//C));X=1<<((2*M+1).bit_length()-1)
                c=strip(C,q);Q=M//strip(M,q)
                yes,m=rates(X,A,B,C,q,Q*c//radical(c))
                if A**8<=X*C*C:
                    # Threshold for the walk, with F=1.
                    b=C
                    for l,e in fac(B//C).items():
                        for _ in range(e):
                            if b*b*q<A*A:b*=l
                    assert B%b==0 and b*b*q>=A*A and b*b<=q*A*A
                    assert A**4<=q*(A*b)**2
                    assert (A*b//C)**2*A**4<=q*X
                    cnt['walk']+=1
                if yes[-1] and not yes[0]:cnt['extra']+=1
                cnt['all']+=1
    print('formal',sorted(cnt.items()))

def diag(path):
    # Closed inequalities at L=sqrt(X), F=1. This is a classification only.
    cuts=[max(d for d in range(32) if d**8<=1<<j) for j in range(33)]
    cnt=Counter(); sample={}
    with open(path,'rb') as f:
        while raw:=f.read(1<<22):
            for p,q,h,g in iter_unpack('<4I',raw):
                j=p.bit_length()-1
                M=(p-1)//2;A=M//max(h,g)
                if A<=cuts[j]:
                    cnt[0]+=1
                    continue
                X=1<<j;A,B,C,Q,c,G=split(M,h,g,q)
                if A**8<=X*C*C:k=1
                else:
                    half,m=rates(X,A,B,C,q,G)
                    if half[0]:k=2
                    elif half[1]:k=3 if A**4*q<=Q*Q*max(min((r*gcd(r,C))**2,F(X,r*r)) for r in divisors(lcm(A,B))) else 4
                    elif half[2]:k=5
                    elif rates(X,A,B,C,q,G,0)[0][-1]:k=6
                    else:k=7
                cnt[k]+=1
                if k not in sample or p<sample[k][0]:sample[k]=(p,q,h,g,A,B,C,Q,c,G)
    print('diagnostic',sorted(cnt.items()),sum(cnt.values()))
    for k,info in sorted(sample.items()):print(k,*info)
    assert sum(cnt.values())==94650316

if __name__=='__main__':
    assert __debug__
    scales();checks();cases()
    if len(sys.argv)>1:diag(sys.argv[1])

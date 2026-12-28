"""Here: python3 -I -B -S code/intervalcheck.py"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import prod
from random import Random
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intervalmass import (table,R,S,top,cut,uend,fk,shift,value,Edge,Inter,Lifted,G)
from liftprice import History
def hall():
    x=R*cut
    cap={i:((S<<cut)//(((1<<cut)-1)*(i-1))) for i in range(x-3,24*R+1)}
    prime=[0]*(24*R+1)
    n=0
    for p in fk.primes_upto(2**24):
        if p>2**cut:
            k=(p**R).bit_length()
            prime[k]+=top(S,p-1);n+=1
    gap=S
    tests=0
    for k in range(x+1,24*R+1):
        t=k-shift(k)
        for i in range(t,k+1):
            assert i<=k and i+shift(max(i+1,x+1))>=k
        r=sum(cap[i] for i in range(t,k))
        for j in range(k,24*R+1):
            r+=cap[j]-prime[j]
            gap=min(gap,r)
            assert r>0
            tests+=1
    print('high primes',n,'all consecutive intervals',tests,'min gap x1e9',gap*10**9//S,flush=True)
def exact():
    # Accumulate over actual squarefree odd integers with upward-rounded weights.
    x=defaultdict(int);s=defaultdict(int);v=defaultdict(int)
    extra=2**80
    n=0;checks=0
    for d in range(1,2**18,2):
        D=fk.factorize(d)
        if any(t>1 for t in D.values()):continue
        t=d.bit_length()-1
        r=max(D,default=1).bit_length()
        c=top(S*extra,prod((p-1)*(3 if p<=31 else 1) for p in D))
        n+=1
        for j in range(r,19):
            x[t,j]+=c
            if d%3==0:s[t,j]+=c
            v[t,j]+=d*c
    for b in range(1,19):
        for u in range(1,19):
            m=sum(v[i,b] for i in range(u))
            for t in range(u+1):
                a,w,z=value(8*b,t,u)
                w0=sum(x[i,b] for i in range(t,u))
                assert a*extra>=w0,(b,u,t,a,w0,w0-a*extra)
                if (b,u,t)==(3,7,0):
                    ans=F(7*13*19,6*12*18)
                    assert F(a)-ans*S==F(122,81)
                    print('exact eight terms',ans,'gap x2^120',F(a)-ans*S)
                w1=sum(s[i,b] for i in range(t,u))
                assert w*extra>=w1,(b,u,t,w,w1,w1-w*extra)
                assert z*extra*2**u>=m
                checks+=1
    print('actual squarefree',n,'interval checks',checks,'PASS',flush=True)
def allrows():
    tests=0
    for h,(A,B,C,D,M) in table().items():
        for t in (A,B,C,D):
            assert all(u>=v for u,v in zip(t,t[1:]))
        for i in range(1,uend+1):
            assert A[i]>=C[i] and B[i]>=D[i] and M[i]>=0
            tests+=1
    print('endpoint signs',tests,'PASS',flush=True)
def samples():
    A=Lifted()
    B=History()
    rng=Random(1349)
    count=0;steps=0
    for _ in range(2048):
        j=rng.randrange(226,768)
        l=rng.randrange(5*G,j*20-1815-60)
        h=l+30
        b=rng.choice([0,18,22,26,28,32,36,40,44,48,56,64])
        v=A.row(j,l,h,b)
        w=B.row(j,l,h,b)
        assert 0<=v<=w
        count+=(v<w)
        steps+=1
    print('strips',steps,'strict',count,'PASS')
if __name__=='__main__':
    hall();exact();allrows();samples()

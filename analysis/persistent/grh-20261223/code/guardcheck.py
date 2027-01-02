"""Here: python3 -I -B -S code/guardcheck.py
Trial division, direct residue frequencies, and rational primal/dual inequalities.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import prod,isqrt,gcd
from random import Random
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairguard import Q,constants,average,row,slope
from lineguard import fk,N,small,residue,large
from linesieve import P,data
def support():
    bank=constants()[2]
    u=1<<17
    D=10**24
    x=y=m=n=0
    count=0
    for d in range(1,u+1):
        v=fk.factorize(d)
        if all(p>=19 and e==1 for p,e in v.items()):
            count+=1
            a=prod(p-2 for p in v)
            b=prod(p-3 for p in v)
            x+=(D-1)//a+1
            y+=((D<<len(v))-1)//b+1
            m+=D*4**len(v)//3**len(v)
            n+=D*prod(4*p+2 for p in v)//(b*3**len(v))
        if d>=32 and d&(d-1)==0:
            h,k,A,B=bank[d.bit_length()-6]
            assert x>=h*D and y>=k*D and m<=A*D and n<=B*D
    print('direct supports',count,'cutoffs',13,'PASS',flush=True)
def smallcheck():
    # Direct residue values at every D, with representative C chosen per state.
    for mask in (0,1,2,3,5,22,37,63):
        c=prod(p for i,p in enumerate(small) if mask>>i&1)
        count=[[0]*5 for i in range(64)]
        for D in range(P):
            h=sum(1<<i for i,p in enumerate(small) if D%p==0)
            v=count[h]
            v[0]+=1
            q=2*D*c+1
            if gcd(q,P)!=1:continue
            a=q%3==1;b=q%5 in (2,3)
            v[1]+=1;v[2]+=a;v[3]+=b;v[4]+=a!=b
        for h,v in enumerate(count):
            x,y=residue(h,mask)
            assert tuple(F(w,v[0]) for w in v[1:])==(x,*y)
    print('residue groups',8*64,'D per group family',P,'PASS',flush=True)
def prefix():
    # Every upper endpoint through 8192, without using the transition indexing rule.
    delta,mean,G=constants()
    c=10**13
    enters=[]
    for k in range(1,2*N,2):
        ps=fk.factorize(k)
        m=sum(1<<i for i,p in enumerate(small) if p in ps)
        x=prod(F(p-2,p-3)**3 for p in ps if p>=19)-1
        w=isqrt((718**2*32768**2-1)//(10**6*k))+1
        enters.append((m,int(x*c),w))
    count=0
    for m in range(65):
        for j in range(3 if m<64 else 1):
            mu=[]
            for k in range(64):
                x,y=residue(m,k)
                mu.append((int(y[j]*c),int((x-y[j])*c)) if m<64 else (c,0))
            pref=[0]
            for k,X,z in enters:
                a,b=mu[k]
                pref.append(pref[-1]+X*(a*32768+b*z))
            for y in range(4,11):
                lim=int(mean[m,y,j]*Q)*32768*c**2
                assert all(2*Q*v<=lim*max(2*n,(1<<y)+1) for n,v in enumerate(pref))
                count+=len(pref)-1
    print('weighted prefixes',count,'PASS',flush=True)
def checkbound():
    # Weighted Selberg coefficients on 128 small supports.
    rng=Random(1376)
    primes=large()[:10]
    links=0
    for i in range(128):
        n={p:rng.randrange(3) for p in primes}
        pr=[p for p in primes if n[p]]
        z=1<<rng.randrange(6,15)
        S=[v for j in range(4) for v in combinations(pr,j) if prod(v)<=z]
        H={v:prod(F(n[p],p-1-n[p]) for p in v) for v in S}
        A=sum(H.values())
        t=F(0)
        for v in S:
            g=prod(F(n[p],p-1) for p in v)
            lam=sum(H[w] for w in S if set(v)<=set(w))/(A*g)
            assert lam<=1
            t+=lam*F(4,3)**len(v)
        assert t*A==sum(prod(F(4*(p-1)+3*n[p],3*(p-1-n[p])) for p in v) for v in S)
        links+=len(S)
    for i in range(2001):
        x=F(i,1000)
        assert 8+11*x*x-x**4-18*x==(2-x)*(4+x)*(x-1)**2>=0
    print('lambda entries',links,'polynomial points',2001,'PASS')
if __name__=='__main__':support();smallcheck();prefix();checkbound()

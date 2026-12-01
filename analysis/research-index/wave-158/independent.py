from collections import Counter
from contextlib import redirect_stdout
from functools import cache
from io import StringIO
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent


def tails():
    X,H=2**17,500
    primes=[p for p in range(2,isqrt(X)+1) if all(p%d for d in range(2,isqrt(p)+1))]
    c,d=1,1
    labels=[]
    while c<X:
        d=1
        while c+d<X:
            labels.append(c+d)
            d*=5
        c*=3
    multiplicities=Counter(labels)

    @cache
    def counts(m):
        M=m
        degrees=[]
        for p in primes:
            if p*p>M:
                break
            e=0
            while M%p==0:
                M//=p
                e+=1
            if e%2 and p%4==3:
                degrees.append((p,e))
        if M>1 and M%4==3:
            degrees.append((M,1))
        high=sum(p>=7 and e>=3 and p**e>=H for p,e in degrees)
        return high,int(high>0 and high==len(degrees)),degrees

    totals=[]
    for r in (71,179):
        n=X//2+1+(r-(X//2+1))%216
        total=[0,0,0]
        for n in range(n,X+1,216):
            w,delta=0,0
            for s,k in multiplicities.items():
                if s>=n:
                    continue
                a,b,_=counts(n-s)
                w+=k*a
                delta+=k*b
            assert 0<=delta<=w
            total[0]+=1
            total[1]+=w*w
            total[2]+=delta*delta
        totals.append(total)
    assert totals==[[303,25,5],[303,41,13]]
    print("1750: independent trial division on actual windows",len(labels),"labels counted with multiplicity",totals)


def direct_W():
    Z,A,W=1188,100*1188**2+18,100*1188**4+36*1188**2+5
    u,v=843217,14088230
    assert W==u*u+v*v
    D,H=A//2+5*u,5*v
    assert D%8==6 and (A-D)%8==4 and H*H-D*(A-D)==44
    rows=[]
    for x in range(200):
        s=isqrt(D+11*x*x)
        if s*s-11*x*x!=D:
            continue
        w,r1=divmod(x*H-2*s,D)
        t,r2=divmod(s*H-22*x,D)
        if r1==r2==0 and x%5==0:
            rows.append((x,w,s,t))
    assert rows==[(155,146,8663,8160)]
    x,w,s,t=rows[0]
    for _ in range(3):
        N=x*x+w*w
        c=x*s+w*t
        assert x%5==0 and N%20==1 and gcd(x,w)==1
        assert x*t-w*s==2 and s*s+t*t==11*N+A
        assert c*c==N*(11*N+A)-4 and s*s-11*x*x==D and t*t-11*w*w==A-D
        # Apply the square of the norm-one unit to both rows.
        x,s=199*x+60*s,660*x+199*s
        w,t=199*w+60*t,660*w+199*t

    with redirect_stdout(StringIO()):
        src=run_path(str(ROOT/"sources/1751/verify_frozen.py"))
    e=2*(src["R"]+src["M"]*(src["K"]+205*src["T"]))
    p=1439
    q=p*p
    def mul(P,Q):
        a,b=P
        c,d=Q
        return (a*c+250*b*d)%q,(a*d+b*c)%q
    p0=(1,0)
    for bit in bin(e)[2:]:
        p0=mul(p0,p0)
        if bit=="1":
            p0=mul(p0,(39480499,2496966))
    z=p0[1]
    assert (z,(100*z**4+36*z*z+5)%q)==(1847142,276*p)
    print("1751: norm-D reconstruction",rows[0],"two extra unit iterates; frozen local remainder",276*p)


def half_class():
    C=(25**135-25**100+3**540-3**113+7986363)//(441*39929)
    N=C-2370**2
    assert gcd(C,N)==1 and (C%8,N%8)==(1,5)
    bound=isqrt(min(4*C+N,C+16*N)-1)+1
    assert bound.bit_length()==418
    p=39929
    assert p==100**2+173**2 and all(p%d for d in range(2,isqrt(p)+1))
    assert (-C*N)%p==26585 and pow(-C*N,(p-1)//2,p)==p-1
    out=[]
    for n,s,c,m,j,k in ((41,1,6,17,8,13),(89,7,66,293,116,13)):
        NN=(n*s*s)-c*c
        assert NN==5 and j*j-4*m*k==-4*n*NN
        # Recover a primitive norm-square presentation by direct integer search.
        pairs=[]
        for y in range(1,isqrt(m*m//NN)+1):
            u,r=divmod(m*m-NN*y*y,n)
            x=isqrt(u)
            if not r and x*x==u and gcd(x,y)==1:
                pairs.append((x,y))
        assert len(pairs)==1
        x,y=pairs[0]
        root=m*pow(c*y,-1,n)%n
        assert root*root%n==n-1
        # Extract the Gaussian orientation from the actual small integer norm.
        choices=[]
        for X in range(-isqrt(n),isqrt(n)+1):
            for Y in range(-isqrt(n),isqrt(n)+1):
                if X*X+Y*Y==n and (root*X+Y)%n==0 and (X-root*Y)%n==0:
                    choices.append(tuple(sorted((s*abs(X),s*abs(Y)))))
        assert len(set(choices))==1
        out.append(choices[0])
    assert out==[(4,5),(35,56)]
    print("1742: independent 418-bit lower bound, inert residue 26585 and recoveries",out)


if __name__=="__main__":
    tails()
    direct_W()
    half_class()


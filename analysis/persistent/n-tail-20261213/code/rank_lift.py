#!/usr/bin/env python3
"""Replay here: python3 -I -B code/rank_lift.py"""
from math import gcd,comb,prod
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from square_lift import act,mul,raised,norm,val,order_at,forced

def vector(P,x):
    d=max(j for i,j in P)
    a=[0]*(d+1)
    for (i,j),v in P.items():a[j]+=v*x**i
    return a

def syl(a):
    d=len(a)-1
    b=[i*t for i,t in enumerate(a)][1:]
    return [[0]*k+p+[0]*(2*d-1-len(p)-k) for p in [a,b] for k in range(2*d-len(p))]

def rank_int(a):
    # Integral row operations, divide each nonzero new row by its content.
    a=[v[:] for v in a]
    n=len(a);r=0
    assert all(len(v)==n for v in a)
    for j in range(n):
        i=next((i for i in range(r,n) if a[i][j]),None)
        if i is None:continue
        a[i],a[r]=a[r],a[i]
        for i in range(r+1,n):
            if not a[i][j]:continue
            b=[a[r][j]*s-a[i][j]*t for s,t in zip(a[i],a[r])]
            d=gcd(*b)
            a[i]=[v//d for v in b] if d else b
        r+=1
    return r

def direct(a):
    # Number of distinct complex roots via a completely separate rational gcd.
    b=[F(i*c) for i,c in enumerate(a)][1:]
    a=[F(t) for t in a]
    d=len(a)-1
    assert a[-1]
    while b:
        while len(a)>=len(b):
            v=a[-1]/b[-1]
            for k in range(1,len(b)+1):a[-k]-=v*b[-k]
            while a and not a[-1]:a.pop()
        a,b=b,a
    return d+1-len(a)

def basic(P,x):
    S=mul(P,act(P,2))
    a=vector(S,x)
    d=len(a)-1
    r=rank_int(syl(a))
    assert r==d-1+direct(a)
    return r

def bad():
    n=0
    for x,y in [(9,25),(-3,5),(-27,25),(3**7,5**7),(9**17,25**17)]:
        # Linear F meets its own substitution at (x,y). Vertical content is optional.
        a,b=y*y-y,x*x-x
        c=b*y-a*x;v=gcd(a,b,c)
        G={(1,0):a//v,(0,1):-b//v,(0,0):c//v}
        assert val(G,x,y)==val(G,x*x,y*y)==0
        assert val(G,x**4,y**4)!=0
        for j in range(1,4):
            for h in [0,1]:
                P=mul(raised(G,j),raised(act(G,2),h))
                P=mul(P,{(0,0):7,(3,0):1})
                B=max(i+k for i,k in P)
                assert abs(x)<=(18*B*B*norm(P)**2)**(6*B)
                assert basic(P,x)<max(basic(P,t) for t in (2,7,17))
                n+=1
    print("exceptional intersections",n)

def good():
    n=0
    for r,s,t,v in [(1,0,0,0),(2,1,0,1),(2,0,2,0),(1,1,1,1),(0,3,0,2)]:
        P={(0,0):1}
        for e,k,a in [(r,1,1),(s,1,-1),(t,2,1),(v,0,1)]:
            P=mul(P,raised({(0,1):1,(k,0):-a},e))
        p=basic(P,7)
        assert basic(P,0)<p
        for z in (2,-3,11,19):assert basic(P,z)==p
        b=max(i+j for i,j in P)
        bound=(18*b*b*norm(P)**2)**(6*b)
        L=bound.bit_length()
        assert 2**L>bound
        for x,y in [(9,25),(-3,5)]:
            assert basic(P,x**L)==p
            assert val(P,x**L,y**L)!=0
            assert val(P,x**(2*L),y**(2*L))!=0
            n+=1
    # Different factors may force P(Q)=P(Q^2)=0 while no single factor does both.
    for x,y in [(9,25),(-3,5),(81,625)]:
        G=forced(x,y,1,1)
        H=forced(x*x,y*y,1,1)
        P=mul(raised(G,2),H)
        R=mul(raised(act(G,2),2),H)
        assert val(P,x,y)==val(P,x*x,y*y)==0
        assert val(R,x,y)!=0
        assert norm(R)<=2**(3*3)*norm(P)
        assert order_at(P,1,1)==order_at(R,1,1)
    print("stable specializations",n,"selective substitutions",3)

def costs():
    assert 97*561*12<96*83**2
    for Z in (1,2,3,7,19,50,101,200):
        B=42*Z
        M=sum((83*Z-3*j)//2+1 for j in range(83*Z//3+1))
        assert 12*M>=83**2*Z**2 and 97*561*Z**2<96*M
        for m in [1,2,17,200]:
            H=M*(2*M*B**m)**96
            assert H<=(2*B)**(386*m)
            assert 18*B*B*H*H<=(2*B)**(780*m)
            for u in range(m+1):
                for v in [0,m-u]:
                    assert comb(B,u)*comb(B,v)<=B**(u+v)
    assert 6*780<5000 and 386+3<5000
    print("interpolation height and threshold",32)

if __name__=='__main__':
    assert __debug__
    bad();good();costs()

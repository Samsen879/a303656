#!/usr/bin/env python3
"""Here: python3 -I -B -S code/projective_curve.py"""
from collections import Counter
from math import gcd,comb
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from rms_window import log,G

def N(t):return (t+1)*(t+2)//2 if t>=0 else 0

def area(a,k,n):
    # Count u,v>=0 with n*u+k*v<a, via n-term blocks of v.
    if a<=0:return 0
    ans=0
    for j in range(n):
        w=a-k*j
        z=max(0,-(-w//(k*n)))
        ans+=z*(-(-w//n))-k*z*(z-1)//2
    return ans

def params():
    cnt=Counter()
    for a in range(1,33):
        for n in range(1,13):
            for k in range(1,n+1):
                assert area(a,k,n)==sum((a-1-k*j)//n+1 for j in range((a-1)//k+1))
                cnt['areas']+=1
    for d in (1,2,3,5,10,21,100,1001):
        for n in (1,2,3,5,16,21):
            for k in range(1,n+1):
                if gcd(k,n)>1:continue
                t=Q(k,n)
                for x in (0,d//10,d//3,d):
                    for y in sorted({0,(d-x)//5,d-x}):
                        mu=x*n+y*k
                        if mu>=k*d:continue
                        for c in (1,7,16):
                            g=Q(mu,n*d)+(t-Q(mu,n*d))*Q(c,16)
                            e=d*g-Q(mu,n)
                            r=-(-8*d*d//e);l=int(r*(g-e/(4*d)))
                            A=area(k*r,k,n);B=area(k*r-mu,k,n)
                            J=A-N(l)
                            D=B-J-N(l-d)
                            assert N(l)<=A<=r*r and l>=5*d and l<t*r
                            assert A-B<=x*r+y*(-(-k*r//n))<=Q(mu*r,n)+d
                            assert D>=r*e/2 and J/D<=2*r/e
                            assert 7*d*r/e<=63*d**3/e**2
                            cnt['ranks']+=1
    print(cnt)

def S(A):
    D=set(p for x in A for p in fk.factorize(abs(x)))
    def valuation(x,p):
        k=0
        while x%p==0:x//=p;k+=1
        return k
    return [(p,tuple(valuation(x,p) for x in A)) for p in D]

def check(A,f,cnt):
    assert gcd(*A)==1 and all(A)
    d=max(map(sum,f))
    assert all(sum(k)==d for k in f)
    assert not sum(c*A[0]**i*A[1]**j*A[2]**k for (i,j,k),c in f.items())
    V=max(map(abs,A))
    places=S(A)
    H=log(V);h=log(sum(map(abs,f.values())))
    denom=(d*(h+log(2*d)+1)/H).root()
    for i,j,l in permutations(range(3)):
        for k,n in ((0,1),(1,1),(1,2),(1,3),(3,5),(4,5)):
            t=Q(k,n)
            def dist(i,k):
                g=1
                for p,x in places:g*=p**min(k*x[i],n*x[j])
                if V!=abs(A[j]):
                    return (log(g)+log(Q(V**n,max(abs(A[i])**k*V**(n-k),abs(A[j])**n))))/(n*H)
                return log(g)/(n*H)
            a,b=dist(i,k),dist(l,n-k)
            p=A[i]**k*A[l]**(n-k);q=A[j]**n
            B=log(max(abs(p),abs(q))//gcd(p,q))/(n*H)
            assert (a+b+B).l<=G<=(a+b+B).h
            u=[n*x[i]+k*x[j] for x in f]
            rho=Q(min(u),d*n)
            tau=Q(min(n*x[l]+(n-k)*x[j] for x in f),d*n)
            assert 1-rho-tau==Q(max(u)-min(u),d*n)
            assert -22*denom<a-rho<12*denom
            assert rho+tau-a-b<10*denom
            cnt['projective']+=1
            if (a-rho).l<=0<=(a-rho).h:cnt['equality']+=1

def points():
    cnt=Counter()
    for d in range(2,10):
        for m in range(1,d):
            if gcd(m,d)>1:continue
            for z in (2,3,5):
                for i,j in ((1,1),(-1,3),(5,2),(2,-7)):
                    check((i*z**m,j*z**d,1),{(d,0,0):j**m,(0,m,d-m):-i**d},cnt)
    for L in (1,3,5,7,9,11):
        x=9**L;y=25**L
        check((x,y,1),{(1,0,0):1,(0,1,0):1,(0,0,1):-x-y},cnt)
        check((x-1,y-1,1),{(1,0,0):y-1,(0,1,0):1-x},cnt)
    print(cnt)

if __name__=='__main__':
    params()
    points()

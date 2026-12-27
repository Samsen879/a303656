#!/usr/bin/env python3
"""From here: python3 -I -B -S code/spectrum_glue.py"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb,gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from energy import divisors,fac
from jet_index import index
from jordan_bound import multiply,modpow
from dual_spectrum import power
from rms_window import log

def quotient(P,Q):
    P=P[:]
    n=len(P)-len(Q);v=[0]*(n+1)
    for i in range(n,-1,-1):
        a=P.pop()
        for j,c in enumerate(Q[:-1]):P[i+j]-=a*c
        v[i]=a
    assert not any(P)
    return v

@cache
def phi(r):
    v=[-1]+[0]*(r-1)+[1]
    for j in divisors(r):
        if j<r:v=quotient(v,phi(j))
    return v

def ev(v,t):
    a=0
    for c in v[::-1]:a=a*t+c
    return a

def exact():
    C=Counter()
    for i in range(1,25):
        A=phi(i);a=len(A)-1
        for j in range(i+1,35):
            B=phi(j);b=len(B)-1
            r=fac(j//i) if j%i==0 else {}
            p=next(iter(r)) if len(r)==1 else 1
            P=[modpow(A,v)+modpow(B,v) for v in range(a+b)]
            assert abs(det(P))==p**a
            C["resultants"]+=1
            if p==1:continue
            h=b//a
            assert a*h==b
            for s,t in product(range(1,21),repeat=2):
                L=sum(h*(t-v) + max(s-h*(1+v),0) for v in range(t))
                assert s*t<=L<=h*comb(t+1,2)+F(comb(s,2),h)
                C["paths"]+=1
            if a+b>12:continue
            for s,t in product((1,2,3),repeat=2):
                G=power(A,s);H=power(B,t)
                P=[modpow(G,v)+modpow(H,v) for v in range(a*s+b*t)]
                g=abs(det(P));assert g==p**(a*s*t)
                C["repeated"]+=1
                for L,r0 in product(range(1,6),(0,1,2)):
                    x=9**L;y=25**L
                    D0=gcd(ev(G,x)*ev(H,x),y-x**r0)
                    D1=gcd(ev(G,x),y-x**r0)*gcd(ev(H,x),y-x**r0)
                    assert D1%D0==0 and g*D0%D1==0
                    C["division"]+=1
                    C["loss"]+=int(D1>D0)
    print(C)

def orbits(r,t):
    Q=lcm(r,t)
    seen=set()
    for i,j in product(range(r),range(t)):
        if (i,j) in seen:continue
        h=gcd(Q,i*(Q//r),j*(Q//t));d=Q//h
        seen.update((i*u%r,j*u%t) for u in range(1,Q+1) if gcd(u,Q)==1)
        yield d,i*(Q//r)//h,j*(Q//t)//h
    assert len(seen)==r*t

def paired():
    C=Counter()
    for r,t in product(range(1,9),repeat=2):
        orb=list(orbits(r,t))
        P=[]
        for i,j in product(range(r),range(t)):
            P.append([c for d,u,v in orb for c in modpow(phi(d),(i*u+j*v)%d)])
        g=abs(det(P));assert g>=1 and g<=(2*(r*t)**2)**(4*r*t)
        C["split"]+=1
        C["orbits"]+=len(orb)
        for L in range(1,7):
            x=9**L;y=25**L
            D=gcd(x**r-1,y**t-1);Dj=1
            for d,u,v in orb:
                T=phi(d);e=len(T)-1
                rows=[]
                for i in range(e):
                    for a,b in ((u,x),(v,y)):
                        R=modpow(T,(i+a)%d)
                        R[i]-=b
                        rows.append(R)
                n,k=index(rows);assert n==e
                Dj*=k
            assert Dj%D==0 and D*g%Dj==0
            C['pairs']+=1;C["strict"]+=int(Dj>D)
    print(C)

def constants():
    v=log(10**10)
    assert log(2)/v+20<F('20.031')
    assert 4*F('20.031')+4/v<F('80.3')
    assert F('80.3')*(F(6,215)+F(1,90000))<F('2.25')
    assert log(2)*11+330*v<400*v
    print('constants passed')

if __name__=='__main__':
    constants()
    exact()
    paired()

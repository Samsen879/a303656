#!/usr/bin/env python3
"""Here: python3 -I -B -S code/grid_multiples.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbit_drawer import rows,tot,mul,raised,norm
from neighbour_mass import orbit,assign,fk,divisors
from rms_window import log


def ppart(q,p):
    v=1
    while q%p==0:
        q//=p;v*=p
    return v


def test_moduli(c):
    # Separate each prime by its order AFTER taking L.
    primes=[(p,lcm(*fk.periods(p))) for p in fk.inert_primes(5,50000)]
    for L in (1,3,5,11,21,25,45,105,175,315):
        by=defaultdict(int)
        S=defaultdict(lambda:1)
        H={}
        for p,D in primes:
            t=D//gcd(D,L)
            if t>30:continue
            h=gcd(9**(L*t)-1,25**(L*t)-1)
            q=ppart(h,p)
            assert q>=p and t%p
            H[p]=(q,D,t)
            o=assign(L,p,D)
            assert o[0]==t
            assert (q%ppart(gcd(9**D-1,25**D-1),p))==0
            S[o]*=q
            by[t]+=1
            c['placed']+=1;c['neighbours']+=D!=t*L
        for t in range(1,31):
            Q=gcd(9**(t*L)-1,25**(t*L)-1)
            d=prod(q for (u,a,b),q in S.items() if t%u==0)
            r=prod(ppart(Q,p) for p in H)
            assert r%d==0 and t%(r//d)==0
            c['lte gain']+=r>d
            c['lte']+=1
        for a in range(1,12):
            for b in range(1,6):
                m=3**a*5**b
                u=L//gcd(L,m);t=m//gcd(L,m)
                assert gcd(u,t)==1 and m*u==L*t
                c['decomposition']+=1


def test_grids(c):
    for a,b,v,w in ((1,1,2,1),(3,2,2,2),(2,3,1,5),(4,3,1,3),(1,2,10,3)):
        G=mul(raised({(a,0):1,(0,0):-1},v),raised({(0,b):1,(0,0):-1},w))
        e=max(2,(a*v+b*w+2)//3)
        T=1+norm(G).bit_length()+e.bit_length()
        for t in (1,2,3,4,5,6,9,10,12,15,21,36,51,81,105,243):
            rmap={}
            for x in range(t):
                for y in range(t):
                    r=(v if a*x%t==0 else 0)+(w if b*y%t==0 else 0)
                    if t<=12:
                        g=gcd(t,x,y);o=(t//g,*orbit(t//g,x//g,y//g))
                        if o not in rmap:
                            z=rows(G,o,r+1)
                            assert min(i+j for (i,j,k),z0 in z.items() if z0)==r
                            c['traces']+=1
                        rmap.setdefault(o,[]).append(r)
                    else:rmap[x,y]=[r]
            for o,ranks in rmap.items():
                if t<=12:assert len(ranks)==tot(o[0]) and min(ranks)==max(ranks)
            RR=[r for R in rmap.values() for r in R]
            m=sum(RR)
            assert m==t*(v*gcd(a,t)+w*gcd(b,t))
            assert sum(r**3 for r in RR if r*t<=100*e)<=1100000*e*e*T
            assert sum(r for r in RR if r*t>100*e)<=110*t*t*T
            assert sum(r*min(F(1,t),F(r,100*e))**2 for r in RR if r)<=110*T
            c['cap']+=any(r*t>100*e for r in RR)
            c['grids']+=1
            c['grid points']+=t*t


def synthetic(c):
    # r=Hasse multiplicity, d=size, w=log mass per point, beta paid as T+2Jr.
    for e in (10**14,10**30,10**72):
        J=e.bit_length()+2
        for T in (J,20*J,10**6):
            L=10**5*e*T
            for t in (1,7,9,77,1000,10**5,10**10):
                if t*T>e:continue
                A=[]
                for i in range(min(t*t,15)):
                    d=t*t//min(t*t,15)
                    r=i%5
                    w=F(100*T,L) if r==0 else (F(1,t*(i+2)) if i%3 else F(10**4*r,e))
                    A.append((d,r,w))
                b0=sum(d*(T+2*J*r) for d,r,w in A)
                m=sum(d*r for d,r,w in A)
                z=sum(d*w for d,r,w in A)/t
                Z=max(F(0),z-F(10**4*m,e*t)-F(110*t*T,L))
                E=sum(d*w*w/(T+2*J*r) for d,r,w in A if r and w*e>10**4*r)
                assert Z*Z*t*t<=E*b0
                assert b0**3<=(500*J)**3*e**2*T*t**4
                assert m**3<=214**3*t**4*e**2*T
                c['Cauchy']+=1;c['active']+=Z>0
    assert 104**3>1100000 and 214*10**4+110<3*10**6
    assert (2*10**11)**3<=(10**17)**2
    for K in (3**16,2**26,10**12,10**26):
        b=log(K)/log(3)
        assert F(42,5)*b<K*F(1,1000)
        assert (6*10**6)**3*K**9<K**12
        assert 12*b<K*F(9,1000)
        assert (10**17)**2*27<K**8
        assert 16*b+2*K*F(1,1000)<K*F(29,100)
        c['ends']+=1


if __name__=='__main__':
    c=Counter()
    test_moduli(c)
    test_grids(c)
    synthetic(c)
    print(c)

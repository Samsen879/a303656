#!/usr/bin/env python3
"""Here: python3 -I -B -S code/native_clip.py"""
from collections import Counter,defaultdict
from itertools import product
from math import gcd,lcm,prod,isqrt
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import log

def variables(h,g):
    D=lcm(h,g);q=max(fac(D));Q=q**fac(D)[q]
    t=gcd(h,g,Q)
    if h%Q==0:u,v=h//Q,g//t
    else:u,v=g//Q,h//t
    r=D//Q;w=gcd(h,g);k=D//w
    assert (h//w)*(g//w)==k and gcd(h//w,g//w)==1
    assert w==t*gcd(u,v)
    return D,q,Q,t,r,u,v,k

def geom(h,g,C):
    D,q,Q,t,r,u,v,k=variables(h,g)
    Zmax=F(0)
    for d in divisors(r):
        a,b=gcd(d,u),gcd(d,v);i,j=u//a,v//b
        m=r//d;N=Q*t*i*j
        assert lcm(a,b)==d and lcm(i,j)==m
        z2=F(d*d,a*b);z1=F(m*m,i*j)
        assert z2>=1 and 1<=z1<=m and F(Q,t)*z2*z1==k
        Z2=F((m*D)**2,Q*t*a*b*i*i*j*j)
        assert Z2==k*z1 and Z2<=F(k*k*t,Q)
        B6=F((Q*t*a*b)**3*(i*j)**6,N**4)
        assert B6*Z2**2<=F(r**6*Q,t**3)
        assert Q*t*u*v==a*b*N
        Zmax=max(Zmax,Z2)
        C["directions"]+=1;C["off top"]+=t<Q
        C["intermediate"]+=1<t<Q
    assert Zmax==F(k*k*t,Q)

def clip(p,h,g,C,targets=None):
    D,q,Q,t,r,u,v,k=variables(h,g)
    for par in fk.CLASSES:
        for target in (range(1,p) if targets is None else targets):
            pts=fk.fibre(p,par,target)
            if not pts:continue
            for d in divisors(r):
                A=gcd(h,d);B=gcd(g,d)
                N=h*g//(A*B);P=1+F(4*N,p)
                counts=Counter((i%A,j%B) for i,j in pts)
                # lambda=2^x; the comparison is by integer squaring
                for x in (-6,-2,0,1,3):
                    lam=F(2)**x
                    S=[v for v in counts.values() if v>2*P and (v-2*P)**2>lam*lam*Q*t/(A*B)]
                    if S:
                        av=F(sum(S),len(S))
                        assert (av-1)**3*len(S)<=64*N
                        assert sum(S)*lam**2*Q*t<=512*N*A*B
                        assert lam**6*(Q*t)**3<4**6*(A*B)**3*N**2
                        C["paid"]+=1
                    C["projected"]+=1
                    C["unequal"]+=A!=B

def moments(C):
    P=defaultdict(int);alpha=defaultdict(F)
    for p in fk.inert_primes(5,20000):
        h,g=fk.periods(p)
        if p**3<=(h*g)**2:continue
        P[h,g]+=F(69*(p.bit_length()-1),100)
        geom(h,g,C);C["primes"]+=1
    groups=defaultdict(list)
    for (h,g),z in P.items():
        D,q,Q,t,r,u,v,k=variables(h,g)
        w=gcd(h,g);A,B=h//w,g//w
        groups[A,B,w.bit_length()-1].append(F(z,D))
    for (A,B,e),x in groups.items():
        M=2**e;k=A*B
        for n,y in enumerate(sorted(x,reverse=True),1):
            assert n*y**4*k*k<44**4
        assert sum(x)**2*k<=10000*M
        assert sum(y**3 for y in x)**6*k**10<(10**10)**6*2*M*k
        C["classes"]+=1
    for m in range(2,61):
        for a,b in product(range(1,15),repeat=2):
            if a*b>m:continue
            for j in range(1,a*b):
                l=a*b-j
                s=[i//b for i in range(a*b)]
                assert b*(sum(s[l:])-sum(s[:j]))==j*l-(j%b)*(b-j%b)
                C["rectangle"]+=1
    for L in range(2,20):
        for x in range(1,25):
            for y in range(1,25):
                if gcd(x,y)!=1:continue
                eps=F(4,L*max(x,y));k=x*y
                h=isqrt((40*eps.denominator)**2//(eps.numerator**2*k))
                h+=h*h*eps**2*k<40**2
                a=isqrt(h*h*y//x);b=isqrt(h*h*x//y)
                assert a*b<=h*h and h*h*eps**2*k<=44**2
                assert (F(22*x,10*b)+F(33*y,10*a))**2*h*h<144*k
                C["round"]+=1

if __name__=="__main__":
    C=Counter()
    for p in fk.inert_primes(5,151):
        h,g=fk.periods(p)
        clip(p,h,g,C)
    for p,z in [(1483,679),(2003,2),(2347,347),(2731,2),(3571,2),(4447,2836),
                (4591,246),(4931,3937),(4951,4192),(5347,2921),(6763,1759)]:
        assert p%4==3 and all(p%q for q in range(2,isqrt(p)+1))
        clip(p,*fk.periods(p),C,[z])
    assert C["paid"]>0
    for h,g in product(range(3,160,2),range(3,160,2)):geom(h,g,C)
    moments(C)
    n=10000
    assert 15*log(10)+38*log(n)<F(n,2)/log(n)
    assert 8**5<1000**2 and 16*44**4+1000<10**10
    for b in (40,41,60,100,1000,10**5):
        W=b-3*log(b)
        assert W>b//2 and (log(b)+12)/W<1
        assert log(2)+F(2,b)<F(3,4)
        assert F(47,10)+F(3,2)+F(71,100)+F(6,5)<9
    print(dict(C))

def merge():
    new=F(1,10**8)
    assert F(999,1000)/4+F(1,25000)+2*new<F(1,4)
    assert F(1,6)+F(1,25000)+F(2,4*10**9)+2*new<F(167,1000)
    assert F(219,2000)+F(1,20)+F(167,1000)<F(1,3)
    assert F(1,25000000)+F(1,2**22)+7*new<100*new
    s=F(798137,10**6)+F(44,219)+F(17,10**6)+F(89,256000)+F(19,100000)+F(1,2**86)
    assert s<F(99960489825914,10**14)
    print("budget upper 1e-14",s*10**14//1+1)

def powers():
    count=0
    for v in range(1,201):
        a=max(min(F(6,3-F(i,v)),F(2*v,max(1,i)) if i else 1000,
                  F(2*v,v-1) if i and v>1 else (2 if not i else 1000)) for i in range(v+1))
        assert a<=F(8,3)
        if v==1:assert a==2
        if v in [1,2,3,4,5,6,7,8]:print("all t, main power",v,a)
    # P,S,K,R coded by integer binary logarithms. Check 4 choices of T^3.
    for R,P in product(range(1,20),range(1,20)):
        for S in range(P+1):
            for K in (P-S,P-S+R//2,P-S+R):
                for w in (0,1,2):
                    q=F(P,w) if w else 0
                    T3=[2*R-S,2*R+q-P,F(3*R+P,2)-S,F(7*R-5*P+8*K,6)]
                    Y=F(3,2)*(R+F(P,6)-F(S,2)-F(T3[0],3))
                    first=R-S-T3[0]+Y-K+min(2*Y,2*K+S-P)
                    fourth=R-S-T3[-1]+F(P+R,6)+F(4*K,3)+S-P
                    assert first<=0 and fourth==0
                    assert T3[1]+P==2*R+q and T3[2]+P+S==F(3*(P+R),2)
                    count+=1
    assert 1.2*32>38 and 10**15*16**3*2048<10**24
    assert 500+12*40<F(1,10)*2**55/40
    assert 10**10*10**24*4**6<2**140
    print("dyadic tests",count)

if __name__=="__main__":
    powers()
    merge()

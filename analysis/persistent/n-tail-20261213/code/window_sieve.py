#!/usr/bin/env python3
"""Here: python3 -I -B -S code/window_sieve.py"""
import sys
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt,comb
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
from itertools import combinations,product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import fk,phi,mu

def upper():
    checks=classes=0
    for z,B,w in product((2,6,10,23,51,100),(18,50,210,558),(1,2)):
        ds=[d for d in range(1,z+1) if mu(d) and gcd(d,B)==1]
        def rho(d):
            return w**len(fk.factorize(d))
        def h(d):
            return prod(F(w,q-w) for q in fk.factorize(d))
        G=sum(h(d) for d in ds)
        def coef(d):
            return sum(mu(m//d)*mu(m)*h(m) for m in ds if not m%d)/G*F(d,rho(d))
        W={d:coef(d) for d in ds}
        assert W[1]==1 and all(abs(v)<=1 for v in W.values())
        assert sum(W[d]*W[e]*F(rho(lcm(d,e)),lcm(d,e)) for d,e in product(ds,repeat=2))==1/G
        if w==2:
            U=[i for i in range(1,isqrt(z)+1) if gcd(i,B)==1]
            low=sum(F(1,i*j) for i,j in product(U,repeat=2) if gcd(i,j)==1)
            full=sum(F(1,i) for i in U)**2
            assert G>=low>=full/2
            for d in ds:
                assert sum(not (a*(B*a+1))%d for a in range(d))==rho(d)
                classes+=1
        else:assert G>=sum(F(1,i) for i in range(1,z+1) if gcd(i,B)==1)
        stop=1500
        def linear(i):
            return (i if w==2 else 1)*(B*i+1)
        num=sum(fk.is_prime(B*i+1) and (w==1 or fk.is_prime(i)) for i in range(z+1,stop+1))
        vec=sum(sum(v for d,v in W.items() if not linear(i)%d)**2 for i in range(1,stop+1))
        assert num<=vec<=F(stop,1)/G+z**4
        checks+=1
    print('Selberg boxes, two-root moduli',checks,classes)

def alternating():
    ps=(7,11,13,17,19)
    tests=0
    for es in product((1,2),repeat=len(ps)):
        factors=[phi(p**e) for p,e in zip(ps,es)]
        V=prod(1-F(1,d) for d in factors)
        subsets=[s for j in range(len(ps)+1) for s in combinations(range(len(ps)),j)]
        for ff in subsets:
            v=sum(F((-1)**len(s),prod(factors[i] for i in s)) for s in subsets if set(ff)<=set(s))
            assert v==V*(-1)**len(ff)/prod(factors[i]-1 for i in ff)
            tests+=1
    for n in range(170):
        for k in (1,3,5,9,11,17):
            a=sum((-1)**j*comb(n,j) for j in range(k+1))
            assert 0<=int(n==0)-a<=comb(n,k)
    print('exceptional twists, odd cutoffs',tests,170*6)

def toy():
    # R9 arithmetic in small windows; no asymptotic implication.
    start,stop=10**7,2*10**7
    ps=(7,11,13,17,19)
    for r,k in ((3,2),(3,3),(5,2),(5,3)):
        d=r**k;M=60*d
        n=next(a for a in range(1,30,2) if a%r==1 and 2*d*a%(15//r)==1)
        a=1+2*d*n
        data=[]
        for p in range(a+M*((start-a)//M+1),stop+1,M):
            if not fk.is_inert(p):continue
            if min(pow(w,(p-1)//r,p) for w in (3,5))==1:continue
            m=(p-1)//(2*d)
            if any(i>1 for i in fk.factorize(m).values()):continue
            h,g=fk.periods(p)
            assert not h%d and not g%d and d*m%lcm(h,g)==0
            data.append((p,m,h,g))
        least=len(data);tests=0
        for fs in product((0,1),repeat=len(ps)):
            Q=prod(p for f,p in zip(fs,ps) if f)
            must=sum(gcd(Q,m)==1 for p,m,h,g in data)
            actual=sum(gcd(Q,lcm(h,g))==1 for p,m,h,g in data)
            assert actual>=must>0
            least=min(least,must)
            tests+=1
        print('actual panels',r,k,len(data),least,tests)

def endpoints():
    assert (F(998,1000)-F(1002,1000)*F(2,3))*F(2,3)/16>F(1,200)
    assert 2**10*4*9<2**16
    assert 2**16*2*729*2*2<2**29
    for J in (1024,1032,2048,4096,12000):
        T=2**J;K=2*J+1
        B=F(J,64)
        assert B*F(7,6)+F(1,6)<=F(J,48)
        assert F(2,48)<=F(2,3*16)
        assert (2*T**9)*(F(3,96)**(2*J))<1
        assert 2**16*J*T*F(3,128)**K<1
        assert 2**30*2**(J*3//4)<2**(J*7//8)
        assert 2**(J//16)>1000*J
        assert 2**(2*J)>100*K
        # Ratio of log endpoints and linear sieve weights.
        assert F(200,1)*(1+18*(J+3))<2**16*J
        assert 2**(J//5)>1000*J
    print('bound groups OK')

if __name__=='__main__':
    assert __debug__
    setrlimit(RLIMIT_AS,(192<<20,192<<20))
    upper();alternating();toy();endpoints()

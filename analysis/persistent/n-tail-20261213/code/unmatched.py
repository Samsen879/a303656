#!/usr/bin/env python3
"""Here: python3 -I -B -S code/unmatched.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm,prod,comb,isqrt
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fee,fac,inflation,multiplier
from cross_projection import square,numbers,tau,rho,divisors

def budget(q):
    return 2+((q-1).bit_length()-1).bit_length()

def delta2(g,a,q):
    b=budget(q);v=F(b,b-1)
    return max([F(1)]+[(v**len(fac(t))*inflation(t))**2*min(t/a,(a/t)**2) for t in divisors(g)])

def convolution():
    ct=Counter()
    for b in range(2,80):
        for n in range(1,45):
            v=F(b,b-1)
            assert sum(1/(F(1 if i==0 else b)*(i+1)**2*v**int(i<n)) for i in range(n+1))<=1
            ct['powers']+=1
    for j in range(7,16):
        for p in fk.inert_primes(1<<j,2<<j):
            x=Cell(*fk.periods(p));q=x.ell
            b=budget(q);v=F(b,b-1)
            assert b<=2+(j-1).bit_length()
            g=x.r;u,w,h,f,a=numbers(x,x)
            assert h==g
            s=delta2(g,a,q)
            assert s<=square(g,a)
            if s<square(g,a):ct['strict']+=1
            A=B=0
            for L in divisors(g):
                t=g//L
                W=F(b**len(fac(L))*tau(L)**2)
                A+=1/(W*v**len(fac(t)))
                B+=rho(L)**2*W*L/inflation(L)
                assert min(f,F(L))**3*inflation(g)**2<=s*f*f*L*inflation(L)**2*v**(-2*len(fac(t)))
                ct['L']+=1
            assert A<=1
            assert B<=b**len(fac(g))*tau(g)**2*rho(g)**2*prod(F(l+1,l-1) for l in fac(g))*g/inflation(g)
            ct['labels']+=1
    print('convolution',sorted(ct.items()))

def crt(a,b):
    # zero modulo a, one modulo b.
    assert gcd(a,b)==1
    j=a*pow(a,-1,b)
    if j%2==0:j+=a*b
    assert j%a==0 and (j-1)%b==0 and j%2
    return j

def true_projection():
    q=83
    assert fk.periods(2*q+1)==(q,q)
    P=7*11*13;T=q*q
    pool=[17,19,23,29,31,37,41,43,47]
    values=[x*y for x,y in combinations(pool,2) if x*y<P]
    m=prod(pool)*q*P;lp=[];probes=Counter();cnt=Counter()
    for r in values:
        D=T*P*r
        for t in range(1,100000,2):
            if gcd(t,3*5*m)>1:continue
            p=2*D*t+1
            if pow(9,D*t,p)!=1 or pow(25,D*t,p)!=1:continue
            if any(gcd(pow(x,D*t//l,p)-1,p)>1 for x in [9,25] for l in fac(D)):continue
            # Every prime divisor is 1 mod D. D>sqrt(p).
            assert D*D>p and p%4==3 and fk.is_prime(p) and p not in [a[0] for a in lp]
            h,g=fk.periods(p)
            assert h%D==g%D==0
            lp.append((p,r,t))
            break
        else:raise ArithmeticError(r)
    R=prod(pool);W=lcm(*(a[2] for a in lp))
    J=crt(W*R,q*q*P);K=crt(W*P,q*q*R)
    assert pow(9,J,2*q+1)==9 and pow(25,K,2*q+1)==25
    for p,r,t in lp:
        h,g=fk.periods(p)
        x=Cell(h//gcd(h,J),g//gcd(g,K))
        assert (x.h,x.g)==(T*P,T*r)
        M=(p-1)//2
        for b,d in [(pow(9,J,p),x.h),(pow(25,K,p),x.g)]:
            assert pow(b,d,p)==1 and all(pow(b,d//l,p)!=1 for l in fac(d))
        for u in divisors(M//x.h):
            for v in divisors(M//x.g):
                if M//h%u or M//g%v:
                    assert all(l>5 for l in fac(u*v))
                    probes[u,v]+=1
        y=Cell(q,q)
        assert fee(x,y)==inflation(P*r)/(T*P*q)
        assert fee(x,y)==q*fee(x,x)
        for s,r2,t2 in lp:
            z=Cell(T*P,T*r2)
            u,v,a,f,b=numbers(x,z)
            assert b==max(r,r2)
            assert fee(x,z)==inflation(P*lcm(r,r2))*gcd(r,r2)/(T*T*P*max(r,r2))
            cnt['ordered']+=1
    print('projection',len(lp),min(lp),max(lp),'J,K bits',J.bit_length(),K.bit_length(),
          'tests',len(probes),max(probes.values()),'ordered',cnt['ordered'])

def models():
    # A scaled model with a common first axis, variable second axis.
    ct=Counter()
    for q in [47,71,83,107,131]:
        for P in (3*5*7,5*7*11*13,7*11*13*17*19):
            L=[p for p in fk.primes_upto(q-1) if p>=q//2 and P%p]
            n=len(L)
            for h in range(1,4):
                bag=[prod(u) for u in combinations(L,h)]
                if not bag or max(bag)>P:continue
                # Fixed support expectation, without and with replacement.
                avg=sum(gcd(r,s) for r in bag for s in bag)
                assert avg<=len(bag)**2*(1+F(h*q,n))**h
                if len(bag)>1:
                    assert (avg-sum(bag))*len(bag)<=avg*(len(bag)-1)
                for a in (1,2,3,5):
                    T=q**a
                    y=Cell(q,q)
                    for r in bag:
                        x=Cell(T*P,T*r)
                        assert fee(x,y)*q==T*fee(x,x)
                        for s in bag:
                            z=Cell(T*P,T*s)
                            u,v,g,f,b=numbers(x,z)
                            assert b==max(r,s)
                            assert fee(x,z)==inflation(P*lcm(r,s))*gcd(r,s)/(T*T*P*max(r,s))
                            ct['ordered']+=1
                    ct['panels']+=1
    print('model',sorted(ct.items()))

def scales():
    assert 2*34**11<=3*33**11
    assert sum(F((a+1)**11,3**(a-1)) for a in range(1,32))+2*F(33**11,3**31)+2**14<2**40
    for v in range(131072,800000):
        B=v+3
        R=2*(12+(B-1).bit_length());k=v//(8*R)
        assert k>=256
        assert (2*k+1)*R+10<(v-1)//3
    print('scales',800000-131072)

if __name__=='__main__':
    assert __debug__
    scales();convolution();true_projection();models()

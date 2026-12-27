#!/usr/bin/env python3
"""Here: python3 -I -B -S code/shared_power.py"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors

def primepart(n,q):
    v=1
    while not (n%q):
        v*=q;n//=q
    return v

def check():
    ct=improved=tests=zeros=alltargets=sharp=sign=0
    for p in fk.inert_primes(7,100000):
        M=(p-1)//2
        h,g=fk.periods(p);H=max(h,g)
        D=lcm(h,g);u=gcd(h,g);s=D//u
        q=max(fac(D));U=primepart(u,q);L=primepart(D,q)
        r=D//L;C=M//D;a=M//H;b=M//min(h,g)
        for d in divisors(r):
            v=gcd(u,d);x=h//gcd(d,h);y=g//gcd(d,g)
            assert u%U==0 and u//U>=v and v*v*U<=u*d
            assert F(D**3,d**3*(x*y)**2)==F(s*v**2,d*u)
            assert F(s*v**2,d*u)<=F(s,U)
            if d==u//U:
                assert F(s*v**2,d*u)==F(s,U)
                sharp+=1
            if U>1:improved+=1
            assert F(D,d*max(x,y))<=D//H and F(4*D,p*d)<F(2,C)
            assert F(s,U)*C**3==F(a*b*C,U)
            assert L%U==0 and s%(L//U)==0
            ct+=1
            if p>200:continue
            for ro in range(2):
                for so in range(2):
                    for i in range(h//x):
                        T=[pow(3,2*(i+j*h//x)+ro,p) for j in range(x)]
                        for k in range(g//y):
                            S=[pow(5,2*(k+j*g//y)+so,p) for j in range(y)]
                            A=[0]*p
                            for a1 in T:
                                for b1 in S:A[(a1+b1)%p]+=1
                            assert A[0]==0 or F(D*A[0],d*x*y)==1
                            zeros+=bool(A[0])
                            bnd=F(D*max(A[1:]),d*x*y)
                            assert bnd<=D//H and (bnd-F(2,C))**3<=5**3*F(s,U)
                            tests+=1;alltargets+=p
                            if d==r:sign+=1
    print('entries, improved structural terms, equality in v:',ct,improved,sharp)
    print('coset tests, targets, active zeros, full low support:',tests,alltargets,zeros,sign)

if __name__=='__main__':check()

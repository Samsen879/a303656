#!/usr/bin/env python3
"""Here: python3 -I -B -S code/splitting.py"""
from itertools import product
from math import gcd,lcm,log,pi,exp,sqrt,prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from reciprocal_check import phi


def det(A):
    t=1
    sign=1
    for i in range(len(A)-1):
        j=next(j for j in range(i,len(A)) if A[j][i])
        if j!=i:
            A[i],A[j]=A[j],A[i];sign=-sign
        for j in range(i+1,len(A)):
            for k in range(i+1,len(A)):
                u=A[i][i]*A[j][k]-A[i][k]*A[j][i]
                assert u%t==0
                A[j][k]=u//t
        t=A[i][i]
    return sign*A[-1][-1]


def tr(m,r):
    return sum(u*(-1)**len(fac(m//u)) for u in divisors(gcd(m,r)) if all(e==1 for e in fac(m//u).values()))


def lattice():
    ct=0
    for m in range(3,32,2):
        t=phi(m)
        B=abs(det([[tr(m,i+j) for i in range(t)] for j in range(t)]))
        for a,b in product(divisors(m),repeat=2):
            d=a*b*t
            if d>90:continue
            basis=list(product(range(t),range(a),range(b)))
            def at(l,r):
                i,j,k=(u+v for u,v in zip(l,r))
                if j%a or k%b:return 0
                return tr(m,i)*a*b*3**(j//a)*5**(k//b)
            disc=abs(det([[at(l,r) for l in basis] for r in basis]))
            assert disc==B**(a*b)*(a**a*3**(a-1))**(t*b)*(b**b*5**(b-1))**(t*a)
            assert disc<=(225*d)**d
            for p in fk.primes_upto(97):
                if (15*m)%p:assert disc%p
            ct+=1
    print('trace determinants',ct)


def residue():
    n=w=0
    for p in fk.inert_primes(7,1200):
        h,g=fk.periods(p)
        a0,b0=((p-1)//2)//h,((p-1)//2)//g
        for m in (3,5,7,9,15,21,25,27,35,45,63,105,135):
            if 15*m%p==0:continue
            t=phi(m)
            for a,b in product(divisors(m),repeat=2):
                one=p%m==1 and not a0%a and not b0%b
                degree=lcm(m,h*a,g*b)
                assert one==(p%degree==1)
                if p%m==1:
                    prime_roots=sum(pow(x,a,p)==3%p for x in range(1,p))
                    second_roots=sum(pow(x,b,p)==5%p for x in range(1,p))
                    assert prime_roots*second_roots==a*b*int(one)
                    w+=1
                assert pow(p,t*a*b,degree)==1
                n+=1
    print('fibrekit indices',n,'split algebra',w)


def theta():
    # Normalized Z[zeta_3] is a hexagonal lattice, dual congruent to itself.
    def value(t):
        return sum(exp(-pi*t*(i*i-i*j+j*j)*2/sqrt(3)) for i,j in product(range(-30,31),repeat=2))
    for t in [.125,.25,.5,.875,1.,1.25,2.,3.,4.,8.]:
        assert abs(value(t)-value(1/t)/t)<1e-12
    for h in range(1,31):
        J=[[1]+[2*int(i==j) for j in range(h-1)] for i in range(h-1)]+[[1]+[-2]*(h-1)]
        assert abs(det(J))==h*2**(h-1)
    print('Gaussian 10, Jacobian 30')


def analytic():
    for V in (10**5,10**6,10**8,10**12):
        for x in [0,1,10,1000,10**20]:
            for d in [2,6,30,2000,10**5]:
                c=log(1000*d*(10+x))
                assert 3*d*log(1000*d)+(2*d+2)*log(7+x)<20*d*c
                assert (1.5*d*log(225*d)+1.5*d*log(1+x)+d*log(2)+log(2+x)
                       -(2*d+2)*log(max(2,x))<=3*d*log(1000*d))
                assert 2*F(3,2)*21*V*V<=200*V**2
        assert 2*4*3*2*201*(4*4+4)<10**6
        assert 3*V+log(10000)<4*V
    # Explicit locally integrated estimate of log(1+t)/(1+t*t)
    # on t in [0,1] and t>1; use log(1+t)<=log 2+log t for t>1.
    assert 2*(2*log(2)+1)<5
    print('strip and integral constants OK')


if __name__=='__main__':
    lattice();residue();theta();analytic()

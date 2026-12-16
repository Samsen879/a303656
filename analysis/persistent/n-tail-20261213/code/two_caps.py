#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/two_caps.py"""
from fractions import Fraction as F
from math import prod,lcm,gcd
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from batch import matrices,model
from energy import fk,fac,Cell,divisors,inflation


def scale():
    count=zero=tight=0
    for primes in ((7,19,163),(11,31,151,251,751),(43,71,211,491,1471),
                   (23,67,331,727,3631),(23,67,331,463,727,2311),(79,131,547,911,2731),(223,2591)):
        cells=[Cell(*fk.periods(p)) for p in primes]
        for c in product((0,1),repeat=2):
            for mode in [0,1]:
                labels=[];sc=[]
                for p,x in zip(primes,cells):
                    z=0 if mode==0 else (pow(3,c[0],p)+pow(5,c[1],p))%p
                    pts=fk.fibre(p,c,z)
                    W=F(len(pts),x.h*x.g)
                    labels.append((x,W))
                    sc.append(next(F(k,64) for k in range(1,65) if F(k,64)**18>=W*x.H))
                    if mode==0:
                        assert W==0 or W==F(1,x.D)
                        for a,b in pts:
                            A,B=2*a+c[0],2*b+c[1]
                            assert x.h//gcd(A,x.h)==x.g//gcd(B,x.g)
                            zero+=1
                raw=matrices(labels)
                for n in [2,3]:
                    for t in product(range(len(cells)),repeat=n):
                        R=lcm(*(cells[i].r for i in t))
                        beta=prod(sc[i] for i in t)
                        h=1/beta if n==2 else beta**2
                        L=raw(t)*h
                        U=F(1,R)*prod(F(cells[i].r,cells[i].H)*sc[i]**8 for i in t)
                        assert L<=U
                        tight+=int(L==U)
                        count+=1
    print('rescaled moments, equality, zero points',count,tight,zero)


def zero_law():
    k=0
    for P in ((3,5,7),(5,7,11),(3,7,11,13)):
        y={p:F(63+p%7,60) for p in P}
        for e in (1,2,3):
            def term(t):
                return prod((y[p]**n for p,n in fac(t).items()),start=F(1))
            r=prod(p**e for p in P)
            for d in (1,2,3):
                direct=sum(w*sum(term(h) for h in divisors(a))**d for a,w in model(r).items())
                tot=F(1)
                for p in P:
                    S=F(1);z=F(1)
                    for n in range(1,e+1):
                        diff=(S+y[p]**n)**d-S**d
                        z+=F(inflation(p),p**n)*diff
                        S+=y[p]**n
                    tot*=z
                assert tot==direct
                k+=1
    print('nested law',k)


def sample():
    from math import log,exp,log1p
    for q in [3,5,7,31,37,101,1009]:
        x=log(q)
        z=min(.1,log1p(x)/(4*x))
        d=2.5;c=(d-1)**(d-1)/d**d
        P=1.
        for l in fk.primes_upto(q-1):
            if l==2:continue
            j=1.;p=1.;v=l**z
            for m in range(1,101):
                h=j+v**m
                p+=float(inflation(l))*(h**d-j**d)/l**m
                j=h
            P*=p
        delta=.25 if q<=31 else .5
        E=(q**(1-z)-1)*(1.e-6*(1-delta)*(1.e-5*delta)**(d-1)/(c*P*q*x*x))**(1/d)
        print(q,'z %.8g P_0 %.9g intercept %.9g'%(z,P,E))


def main():
    scale();sample()
    zero_law()
    for p in (3,5,7,11,13,17,31,101,419):
        for t in (F(1),F(17,16),F(33,32),F(9,8)):
            if t**9*2>p:continue
            # (1+y)^(9/4) <= y^(9/4)+(9/4)y^(5/4)+6 y^(1/4)
            assert (1+t**4)**9<=(t**9+F(9,4)*t**5+6*t)**4
            A=t**9/p
            assert sum((n+1)**3*A**n for n in range(2,28))<188*A*A
    assert F(798137,10**6)+F(44000,217975)+F(3,10**6)<1
    assert F(2,3**32)<F(1,4*10**6)
    assert F(2,2*10**9)<F(1,22*10**6)
    assert F(1,3)+F(1,2)<1
    print('budget',float(F(798137,10**6)+F(44000,217975)+F(3,10**6)))
if __name__=='__main__':main()

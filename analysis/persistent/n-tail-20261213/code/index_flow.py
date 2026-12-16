#!/usr/bin/env python3
"""Here: python3 -I -B -S code/index_flow.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, lcm, prod, log, sqrt
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from energy import fk, Cell, divisors, fac
from batch import model, histories
from rms_window import log as ln

def bounds():
    b=10**8-4
    z=ln(b)
    inc=F(1,10000)
    assert F(1,10**8)+F('.998')+4*(inc+F(1,b))+(inc+F(1,b))**2<1-4*z/b
    assert ln(4*6)+(b-z)/2 < (F(b,5)-1)*ln(16)
    assert ln(16*2**45)<4*z
    assert 72*z/b+6*F(1,b)+F(1,b)<F('.00003')
    assert 6*F(1,b)<F('.00001')
    assert ln(2*(b+14))+b*ln(2)/4<(b-z)/2
    assert F(7,100000)*F(b,5)>5+F(2,b)
    assert F(2,10**8)+1<F('1.000001')
    assert F(3*10**12,2**44)*8 < 2
    assert F(2,b**2)<F(1,10**8)
    assert ln(10**12)+ln(4*b)<b
    assert ln(130)<5

def adversarial():
    rng=Random(303656)
    stat=Counter()
    for b in (10**8-4,10**8+.7,4*10**12):
        u=.5-2*log(b)/b;B=ceil(b)
        for _ in range(12000):
            a=rng.uniform(.1,2)
            g=a if a*a<=.998 else a-sqrt(a*a-.998)
            if rng.randrange(3)==1:
                g*=rng.random()
            # Choose either the almost extremal curve or a random atomic distribution.
            if rng.getrandbits(1):
                n=rng.randrange(20,190)
                mass=g/n
                atoms=[(a-g+mass*(i+.5),mass) for i in range(n)]
                t=sum(x*v for x,v in atoms)
                atoms=[(x*u/t,v) for x,v in atoms]
            else:
                atoms=sorted((3.3*rng.random(),rng.random()) for i in range(30))
                t=sum(x*v for x,v in atoms)
                atoms=[(x,v*u/t) for x,v in atoms]
            h=sum(v for x,v in atoms)
            if h >= g+.0001:
                stat['direct']+=1
                continue
            for x,v in atoms:
                y=min(3,int(x*B)/B)
                if y>0 and y+h>=a+.0001:
                    stat['cut']+=1
                    stat['cut past V']+= y>1
                    break
                h-=v
            else:
                raise ArithmeticError((b,a,g,atoms))
    print(stat)

def native():
    stat=Counter()
    for p in fk.inert_primes(5,570):
        h,g=fk.periods(p)
        D=lcm(h,g);H=max(h,g);M=(p-1)//2
        assert M%D==0
        stat['extra factors']+= M>D
        for c in fk.CLASSES:
            pts={}
            for x,a in enumerate(pow(3,c[0],p)*pow(9,i,p)%p for i in range(h)):
                for y in range(g):
                    target=(a+pow(5,c[1],p)*pow(25,y,p))%p
                    pts.setdefault(target,[]).append((x,y))
            for d in divisors(M):
                j,k=gcd(h,d),gcd(g,d)
                for z,Fp in pts.items():
                    counts=Counter((x%j,y%k) for x,y in Fp)
                    # Exact worst probability at fixed residues mod d.
                    top=max(counts.values())*j*k
                    assert top*(D if not z else H)<=d*h*g
                    assert top*H<=gcd(d,H)*h*g
                    assert top<=len(Fp)*j*k
                    stat['proj']+=1
                    stat['zero proj']+=not z
                    stat['proper nonnative']+=D%d!=0 and 1<d<M
                    stat['lines']+=not z and len(Fp)>1
    print(stat)

def moment():
    stat=Counter()
    for S in (3,5,7,11):
        low=lambda n: prod(q**a for q,a in fac(n).items() if q<S)
        for q in (3,5,7,11,13):
            if q<S:continue
            primes=[p for p in list(fk.inert_primes(5,700))+[1091]
                    if (p-1)%(2*q)==0 and 105%low((p-1)//2)==0]
            if not primes:continue
            R=lcm(*(low((p-1)//2) for p in primes))
            P=histories(R)
            V=model(R)
            for c in fk.CLASSES:
                A=[];B=Counter()
                for i,p in enumerate(primes):
                    M=(p-1)//2
                    r=low(M)
                    h,g=fk.periods(p)
                    x=Cell(h,g)
                    z=(3**c[0]+5**c[1])%p if i%3 else 0
                    sol=fk.fibre(p,c,z)
                    a,b=gcd(h,r),gcd(g,r)
                    T=Counter((u%a,v%b) for u,v in sol)
                    w=1+i%5
                    B[r]+=F(w*r,x.H if z else x.D)
                    A.append((a,b,T,F(w*a*b,h*g)))
                    stat['inert padded']+=x.D%q!=0
                values=Counter()
                for (i,j),weight in P.items():
                    values[sum(w*T[i%a,j%b] for a,b,T,w in A)]+=weight
                for m in (1,2,3,7):
                    lhs=sum(t**m*w for t,w in values.items())/R**2
                    rhs=sum(weight*sum(B[d] for d in divisors(v))**m for v,weight in V.items())
                    assert lhs<=rhs
                    stat['moments']+=1
    print(stat)

if __name__=='__main__':
    assert __debug__
    bounds();adversarial();moment();native()

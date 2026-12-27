#!/usr/bin/env python3
"""Here: python3 -I -B -S code/hybrid_groups.py"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,prod,comb
from collections import Counter
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from both_cost import dyadic
from coupled_cosets import rank
from cluster_jets import coeff

def choose(x,h,p):
    return prod((x-v)*pow(v+1,-1,p)%p for v in range(h))%p

def fracjet(b,x,i,j,l,h,t,p):
    return sum(comb(l+x*i,v)*choose(-j*pow(b,-1,p),h-v,p)*(-1)**(h-v)*
               pow(t,l+h-v,p)*pow(1-t,v,p) for v in range(h+1))%p

def ranks():
    totals=Counter()
    for x,b,d,e,p in [(1,7,2,3,101),(2,5,3,2,193),(3,4,4,3,97),
                       (5,6,4,2,101),(6,5,3,3,193),(8,10,2,2,193),
                       (3,6,3,2,103),(4,6,3,4,109)]:
        N=d*e
        assert e<b
        for opt in range(3):
            T=sorted(range(2,p),key=lambda z: (z,pow(z,x,p),pow(1-z,4,p))[opt])[:N//2]
            def rows():
                for z,h in product(T,range(N)):
                    yield [fracjet(b,x,i,j,l,h,z,p)
                           for i,j,l in product(range(d),range(e),range(N))]
            r=rank(rows(),p)
            assert 100*r>=len(T)*N
            totals['ranks']+=1
            totals['sum']+=r
            totals['overlap']+=x<N
            totals['short clusters']+=len(set(pow(t,x,p) for t in T))==len(T)
    print(totals)

def real():
    st=Counter()
    for p in fk.inert_primes(5,211):
        h,g=fk.periods(p)
        M=(p-1)//2;K=h*g
        D=lcm(h,g);u=gcd(h,g);Q=2*M//D
        for H,f in ((h,g),(g,h)):
            for s in divisors(M):
                d1=gcd(H,s);d2=gcd(f,s);v=gcd(s,u)
                w1=d1//v;w2=d2//v;t=s//lcm(d1,d2)
                theta=s*s//(d1*d2)
                Z=Q//2*f*w1
                J=M//u
                x=f//d2;y=H//d1;b=2*M//y
                assert Z==M//(H//(u*w1)) and M%Z==0 and b*u==2*Z*v
                assert f%u==f%w2==f%v==(Q//2)%t==0
                assert F(J*v,Z)==F(H*v,u*u*w1)
                st['parameters']+=1
                st['improved']+=J*v>Z
                if b>=3 and max(x,y)<35:
                    for i,j,l,h0,z in product(range(2),range(3),range(3),range(min(5,p)),(2,3,p-1)):
                        assert fracjet(b,x,i,j,l,h0,z,p)==coeff(y,x,j,i,l,h0,z,p)
                        st['local jets']+=1
                for c in fk.CLASSES:
                    for z in (1,2,(3**c[0]+5**c[1])%p):
                        if not z:continue
                        pts=fk.fibre(p,c,z)
                        if H!=h:pts=[(j,i) for i,j in pts]
                        vals=Counter((i%d1,j%d2) for i,j in pts)
                        for N in vals.values():
                            P=dyadic(F(p))
                            T=F(M*N,s*x*y)
                            T0=dyadic(T)
                            L=2*T0*s*x/b
                            R=x*P/(b*L*L)
                            assert L<=N and T==F(b*N,2*s*x)
                            assert R==F(b*P,4*T0*T0*s*s*x)
                            price=F(T**4*theta**2*K**3,(p-1)**4*Z)
                            previous=T**4*theta**2*Q*K**4/((p-1)**6*v)
                            assert price/previous==F(2*J*v,Z)
                            assert price*R**2/K<=F(4,Z)
                            st['cells']+=1
    print(st)

def constants():
    assert 10**7>5*10**5
    assert 512*2<10**12
    assert 10**7*100<10**12
    assert 2000*4*3*10**48<10**55
    assert 96*F(5,2)*F(100000013,10**8)<300
    assert all(comb(i+2,2)*(i+1)**4<=comb(i+47,47) for i in range(301))
    for N in (10**6,10**12,10**20):
        for q in [1,N//100,N//100+1,N,2*N]:
            assert min(q,N//100)*1000>=q
if __name__=='__main__':
    assert __debug__
    ranks()
    real()
    constants()

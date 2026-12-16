#!/usr/bin/env python3
"""Here: python3 -I -B -S code/omega_profile.py"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slot_omega import projections
from energy import divisors,fk,fac
from rms_window import log as ln

def layer(x,u,a,k):
    if x<=u:return a*x
    return u+(a-1)*x-(k+2)*ln(F(a+1,2))

def bounds():
    b=10**8-4
    u=F(b,2)-12*ln(b)-7100
    assert ln(2**61)+8*ln(b+3)+u+ln(10002*(b+2))+2*ln(b)<F(b,2)+ln(b)/2
    assert u>10002*ln(F(3,2))
    assert 2**10002<4*2**10001
    n=0
    for x,k in product((45000,10**6,49992000,49993000,10**9),(1,1000,10000)):
        prev=None
        for t in (40001,45001,49992000,49993000,10**10):
            inc=[]
            for a in range(1,18):
                z=layer(x,t,a,k)
                w=layer(x,t,a-1,k) if a>1 else 0
                assert z-w>0
                if x>t:assert z-w<x
                if prev and z-w>prev[a-1]:
                    assert t>=x or a==1
                if prev:assert not z-w<prev[a-1]
                inc.append(z-w)
                n+=1
            prev=inc
    print('layer tests',n)

def sim_weight(x,u):
    # Toy version of exp(Omega) with coefficient 2 and no log inputs.
    return prod_F(min(r,u)*r**(a-1)*(F(2,a+1)**2 if r>u else 1)
                  for r,a in fac(x).items())

def prod_F(it):
    y=F(1)
    for x in it:y*=x
    return y

def real():
    c=Counter()
    for p in list(fk.inert_primes(5,310))+[367,643,883,1091,2311]:
        M=(p-1)//2
        for par,z in product(fk.CLASSES,(0,1,p-1,2)):
            prof=projections(p,par,z)
            if not prof[1]:continue
            for u in (3,5,17):
                w={d:sim_weight(d,u) for d in divisors(M)}
                for lam in (0,1):
                    x={d:w[d]**lam for d in w}
                    costs={}
                    for q,a in fac(M).items():
                        Q=q**a
                        # trial q penalties = (q+1)/q
                        costs[q]=max(F(M,d)*prof[d]*w[d]/x[d] for d in divisors(M//Q))
                        costs[q]*=F(q+1,q*Q)*w[Q]*x[M]/w[M]
                    idx=sorted(costs,key=costs.get)
                    vals={}
                    for s in divisors(M):
                        if s==1 or any(M//s%q==0 for q in fac(s)):continue
                        v=max(costs[q] for q in fac(s))/x[s]
                        # test against the uncombined formula
                        comb=max(F(M*(q+1),q*d*Q)*prof[d]*x[M//s]*w[d]/(x[d]*w[M//Q])
                                 for q in fac(s) for Q in (q**fac(M)[q],)
                                 for d in divisors(M//Q))
                        assert comb==v
                        vals[s]=v
                        c["choices"]+=1
                    best=min(vals.values())
                    s=1;opts=[]
                    for q in idx:
                        s*=q**fac(M)[q]
                        opts.append(vals[s])
                    assert best==min(opts)
                    c['profiles']+=1
                    c['strict vs all']+=best<vals[M]
                    c['strict vs one']+=best<opts[0]
                    c['strict interior']+=best<min(opts[0],opts[-1])
                    c['zero']+=z==0
    print(c)

if __name__=='__main__':
    bounds()
    real()

#!/usr/bin/env python3
"""Here: python3 -I -B -S code/profile_guard.py"""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, log, exp, sqrt
from decimal import Decimal as D, localcontext

def track():
    # Templates in projective charts. Use small thresholds so that every case is activated.
    checks=blocked=admit=ex=0
    for grid in ((3,5,7),(3,5,11),(5,7,11)):
        templates=[tuple((a*h+f)%h for h,f in zip(grid,s)) for a,s in
                   enumerate([(0,1,2),(2,1,3),(1,3,0),(2,2,2),(3,1,1),(2,1,2)])]
        for B in (6,10,16,23,35,51,80,123):
            for cap in (F(1,3),F(1,2)):
                hist={(tuple(1 for p in templates),False):F(1)}
                for z,h in enumerate(grid):
                    nex=Counter()
                    for (R,E),weight in hist.items():
                        active={i for i,r in enumerate(R) if r*h>=B}
                        use=len(active)<=cap*h
                        banned={templates[i][z] for i in active} if use else set()
                        assert F(len(banned),h)<=cap
                        raw={j for j in range(h) if j%3==0}|banned
                        alpha=F(len(raw),h);bad=max(0,2*alpha-1)
                        subtotal=paid=0
                        for j in range(h):
                            if j in banned:continue
                            if j in raw:c=F(bad,len(raw)-len(banned))
                            else:c=F(1-bad,h-len(raw))
                            assert c*h<=2;subtotal+=c
                            if j in raw:paid+=c
                            if c==0:continue
                            RR=tuple(r*(h if j==t[z] else 1) for t,r in zip(templates,R))
                            EE=E or not use
                            assert EE or max(RR)<B
                            nex[RR,EE]+=weight*c
                            checks+=1
                        assert subtotal==1 and paid==bad
                        if use and banned:blocked+=1
                    hist=nex
                assert sum(hist.values())==1
                ex+=sum(1 for r,e in hist if e)
                admit+=sum(1 for r,e in hist if not e)
    print('guard transitions, active exclusions, normal and exceptional histories',checks,blocked,admit,ex)

def crossing():
    # Directly verify the covariance inequality under several unequal Bernoulli laws.
    tests=strict=0
    for n in range(2,10):
        x=[i%4+1 for i in range(n)]
        for a in (1,3,7,11):
            p=[F(i+a,2*i+13) for i in range(n)]
            mu=sum(v*w for v,w in zip(x,p))
            law=Counter()
            for A in product((0,1),repeat=n):
                y=sum(i*j for i,j in zip(x,A))
                law[y]+=prod(v if j else 1-v for v,j in zip(p,A))
            assert sum(law.values())==1
            H=max(x)
            for j in range(0,2*sum(x)+1):
                z=F(j,2)
                cross=sum((s-mu)*v for s,v in law.items() if s>z)
                lower=sum(abs(s-mu)*v for s,v in law.items())/2-abs(z-mu)
                upper=mu*sum(v for s,v in law.items() if abs(s-z)<=H)
                assert lower<=cross<=upper
                tests+=1;strict+=lower>0
    print('covariance windows, positive lower bounds',tests,strict)

def lam(b):
    v=b;L=v
    for k in range(2,7000):
        v*=b/k;L+=v/k
        if k>b and v<L*D('1e-72'):return L
    raise ValueError()

def grid():
    for J in (1,2):
        for k in (128,256,512,1024):
            u=D(2)**k;b=(1+u/J).ln()
            L=lam(b);N=2*u-J*L;T=u*u/b
            assert u<N<2*u
            assert T>u*1000
            for ratio in (D('.01'),D('.2'),D('.3'),D('.75'),D('.99'),D(1),D('1.1'),D(2),D(4)):
                v=u*ratio;h=max(v,u/4)
                assert v+b/h*T>=2*u*(1-D('1e-65'))
            print('J, log2 u, b, M/u, T log M / M²',J,k,float(b),float(N/u),float(T*N.ln()/N**2))
    for n in (D(2)**120,D(2)**256,D(2)**512):
        assert 1/n**2>D(1000)/n**4

if __name__=='__main__':
    track();crossing()
    with localcontext() as ctx:
        ctx.prec=90
        grid()

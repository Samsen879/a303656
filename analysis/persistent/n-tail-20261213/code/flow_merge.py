#!/usr/bin/env python3
"""Here: python3 -I -B -S code/flow_merge.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm,gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,Cell,fac,inflation
from batch import histories
from real_prefix import root

def sqrt_bounds(t):
    n=isqrt((t.numerator<<160)//t.denominator)
    a=F(n,1<<80)
    return (a,a) if a*a==t else (a,a+F(1,1<<80))

def price(b,m):
    def T(n):return F(inflation(n),n)
    L=Counter({1:1})
    for _ in range(m):
        L1=Counter()
        for v,c in L.items():
            for d,e in b.items():L1[lcm(v,d)]+=c*e
        L=L1
    return sum(c*T(v)*sqrt_bounds(sum(a*T(lcm(v,d)) for d,a in b.items())/T(v))[0]
               for v,c in L.items())

def run():
    stats=Counter()
    for P in ((31,43,71,127,211),(31,43,127,211,631,883),(11,31,331,151,251)):
        X={p:Cell(*fk.periods(p)) for p in P}
        for S in (3,5,7):
            lo={p:prod(q**k for q,k in fac(x.D).items() if q<S) for p,x in X.items()}
            for j in (3,5,7,11):
                if j<S:continue
                # Other signs of a prime may have been assigned outside this group.
                signs={p:tuple(k for k in (0,1) if (p+S+2*k)%5)
                       for p,x in X.items() if x.D%j==0}
                if not signs:continue
                R=lcm(*(lo[p] for p in signs));H=histories(R)
                for c in fk.CLASSES:
                    data={}
                    for p,T in signs.items():
                        x=X[p];d=lo[p];a=gcd(d,x.h);b=gcd(d,x.g);u=x.D//d
                        s0=len([q for q in fac(u)])
                        assert s0>0
                        for k in T:
                            z=(3**c[0]+5**c[1])%p if k else 0
                            pts=fk.fibre(p,c,z)
                            e=F(len(pts)*x.D,x.h*x.g)
                            s=x.D//x.H if k else 1
                            assert 0<=e<=s
                            N=Counter((v%a,w%b) for v,w in pts)
                            w=Counter({h:F(N[h[0]%a,h[1]%b]*a*b,x.h*x.g) for h in H})
                            assert all(t<=F(s,u) for t in w.values())
                            data[p,k]=s0,F(s,u),e/s,w
                    for m in (2,3,6):
                        C=16
                        K=3*C*(2*m+1)
                        b=Counter()
                        for p,T in signs.items():
                            b[lo[p]]+=max(K**k*s*root(t*t,2*m+1)
                                          for k,s,t,w in (data[p,z] for z in T))
                        rhs=price(b,m)
                        modes=product(*signs.values())
                        for cfg in modes:
                            entries=[data[p,k] for p,k in zip(signs,cfg)]
                            vals=Counter()
                            for h,q in H.items():
                                vals[sum(K**k*w[h] for k,s,t,w in entries)]+=q
                            lhs=sum(z**m*sqrt_bounds(z)[1]*q for z,q in vals.items())/R**2
                            if R==1:
                                assert len(vals)==1 and next(iter(vals))<=b[1]
                                stats["empty low"]+=1
                            else:
                                assert lhs<=rhs,(lhs-rhs,m,S,j)
                                stats["nontrivial"]+=1
                            stats['multi-high']+=any(k>1 for k,*_ in entries)
    slots=F(8,2**20)+F(1,2**240)+F(1,10**4)+F(1,2**20)+F(1,2**25)+F(1,2**16)
    risk=F(".798137")+F(".044")/F(".219")+F(1,10**6)+F(1,2**720)+F(1,2**100)
    assert slots<F(1,4000) and risk<F(".9991")
    print(stats,'capacity*1e12 ceil',-(-slots*10**12//1),'risk*1e12 ceil',-(-risk*10**12//1))

if __name__=="__main__":run()

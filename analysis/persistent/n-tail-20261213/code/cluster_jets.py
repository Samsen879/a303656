#!/usr/bin/env python3
"""Here: python3 -I -B -S code/cluster_jets.py"""
from collections import Counter,defaultdict
from math import comb,gcd,prod
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from coupled_cosets import rank
from power_relation import resultant
from rms_window import log

def coeff(H,f,a,b,i,l,x,p):
    return sum(comb(i+f*b,v)*comb(H*a,l-v)*(-1)**(l-v)*pow(x,i+l-v,p)*pow(1-x,v,p)
               for v in range(l+1))%p

def ranks():
    c=Counter()
    for H,f,d,R,p in [(10,8,1,6,97),(22,8,1,8,193),(31,12,2,9,97),
                      (55,12,2,12,193),(19,8,1,12,97),(71,16,2,9,257),
                      (102,8,1,10,193),(130,12,2,12,193)]:
        A=d+1;B=-(-R//A)
        v=defaultdict(list)
        for x in range(2,p):v[pow(x,f,p)].append(x)
        T=[x for y in sorted(v)[:3] for x in v[y] if y!=1]
        assert len(T)==2*f and f>=4*A
        def rows():
            for x in T:
                for l in range(R):
                    yield [coeff(H,f,a,b,i,l,x,p) for a,b,i in product(range(A),range(B),range(R))]
        E=rank(rows(),p)
        assert E*100>=len(T)*R
        c['rank tests']+=1;c['rank sum']+=E
    for n in (1,3,7,100,1000):
        for R in (100*n,100*n+1,1000*n):
            E=F(n*R,100);a=E/R
            assert E+a*(R+2*a)<=3*E and 3*E/(R-a)<F(n,4)
            for A in (2,3,7,13):
                B=-(-R//A);M=A*B
                w=a
                s=w/A
                assert A*s*(B-s+1)-s*w>=s*M/2
                c['rank constants']+=1
    print(c)

def syzygies():
    c=Counter()
    for p in fk.inert_primes(7,300):
        h,g=fk.periods(p)
        for H,f in ((h,g),(g,h)):
            if H>60 or f>60:continue
            y=defaultdict(list)
            for x in range(2,p):y[pow(x,f,p),pow(1-x,H,p)].append(x)
            (u,v),T=max(y.items(),key=lambda z:len(z[1]))
            R=max(f,H)+1
            # Normalization at two different labels and actual p-specific targets
            V=Counter({(1,0,0):v,(0,1,0):u,(0,0,f):-1})
            for i in range(H+1):V[0,0,i]-=comb(H,i)*(-1)**i
            assert all(i<R for a,b,i in V)
            for k in range(R+H+f):
                assert sum(w*comb(a*H,k-i-b*f)*(-1)**(k-i-b*f)*pow(u,-b,p)*pow(v,-a,p)
                           for (a,b,i),w in V.items() if k>=i+b*f)%p==0
            for x in T:
                for l in range(R):
                    assert not sum(w*coeff(H,f,a,b,i,l,x,p) for (a,b,i),w in V.items())%p
                    c['jets']+=1
            c['syzygies']+=1;c['several']+=int(len(T)>1)
    print(c)

def polynomial(xs):
    v=[1]
    for x in xs:v=[a-x*b for a,b in zip([0]+v,v+[0])]
    return v

def short():
    c=Counter()
    for p,f in ((13,4),(31,6),(37,4),(43,7),(61,10),(73,12),(103,6)):
        roots=[x for x in range(1,p) if pow(x,f,p)==1]
        assert len(roots)==f
        for j in (0,1,2):
            xs=sorted(set(roots+[roots[i]+p for i in range(j)]+[-1]))
            P=polynomial(xs)
            # All repeated reduction roots consume resultant rank at least once.
            M=Counter(x%p for x in xs)
            j0=sum(v>=2 for v in M.values())
            dP=[i*P[i] for i in range(1,len(P))]
            R=abs(resultant(P,dP))
            assert R and R%p**j0==0
            tau=max(Counter(x**f for x in xs).values())
            w=sum(v==1 and pow(x,f,p)==1 for x,v in M.items())
            A=prod(abs(x**f-y**f) for x,y in product(xs,repeat=2) if x**f!=y**f)
            assert A%p**max(0,w*(w-tau))==0
            n=len(xs)
            assert A<=2**(n*n)*prod(max(1,abs(x)) for x in xs)**(2*f*n)
            c['coefficient']+=1;c['visible']+=int(w>tau)
            for L in (0,1,7):
                z=[i+p*(L+3) for i in roots]
                Q=polynomial(z)
                R=abs(resultant(P,Q))
                assert R and R%p**len(roots)==0
                assert R<=sum(map(abs,P))**len(z)*sum(map(abs,Q))**len(xs)
                c['coprime']+=1
    print(c)

def scales():
    c=Counter()
    for eps in (F(1,6),F(1,10),F(1,100),F(1,1000)):
        de=eps/100
        for u in (F(1,3)+eps,F(1,2),F(2,3)):
            r=(1+u)/2-10*de;d=(u+r-1)/2
            assert d>=70*de and d<=F(1,4)
            assert 3*r-2-d>=50*de and r-u>=90*de
            assert u-de-d>10*de and r<=1 and 1-r>=100*de
            assert 1-2*F(2,3)<=-3*(de+F(1,10))
            c['exponents']+=1
        for h in (10**5/eps**2,10**7/eps**2,10**11/eps**2):
            assert h*de>100*log(10)+log(h+3)
            x=F(1,10**100)
            assert 80*x**16+6*10**12*x**66+2400*x**15+F(1,100)+50*x**7<F(1,10)
            c['constants']+=1
    print(c)

if __name__=='__main__':
    ranks()
    syzygies()
    short()
    scales()

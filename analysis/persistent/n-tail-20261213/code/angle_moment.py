#!/usr/bin/env python3
"""Here: python3 -I -B -S code/angle_moment.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod,isqrt,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import log
def J(r):return prod((q+1)*q**(e-1) for q,e in fac(r).items())
def key(r,a,b):
    out=[]
    for q,e in fac(r).items():
        d=q**e
        assert gcd(gcd(a,b),q)==1
        if a%q:out.append(b*pow(a,-1,d)%d)
        else:out.append(d+a*pow(b,-1,d)%d)
    return tuple(out)
def real(st):
    for p in fk.inert_primes(5,353):
        h,g=fk.periods(p);D=lcm(h,g)
        q=max(fac(D));Q=q**fac(D)[q];r=D//Q
        s=gcd(h,Q);t=gcd(g,Q);h0=h//s;g0=g//t
        lines=set()
        for a,b in product(range(r),repeat=2):
            if pow(9,Q*a,p)!=pow(25,Q*b,p):continue
            c=gcd(gcd(a,b),r)
            if c==1:lines.add(key(r,a,b))
        assert len(lines)==1
        st['kernels']+=1
        for x,y in fk.CLASSES:
            L=Counter(((2*a+x)%h0,(2*b+y)%g0) for a,b in fk.fibre(p,(x,y),0))
            for (a,b),n in L.items():
                assert n*Q<=s*t and pow(9,Q*a,p)==pow(25,Q*b,p)
                st['nonempty']+=1
                st["unequal low"]+=h0!=g0
            if L:assert sum(L.values())==gcd(h,g)
            if p<=103:
                for z in range(1,p):
                    L=Counter(((2*a+x)%h0,(2*b+y)%g0) for a,b in fk.fibre(p,(x,y),z))
                    for n in L.values():
                        s=gcd(h,Q);t=gcd(g,Q)
                        assert n*Q<=s*t
                        assert n<=1+F(4*s*t,p) or (n-1)**3<=64*s*t
                        st['low']+=1
def moments(L,st):
    v=divisors(L)
    canonical={key(L,a,b):(a,b) for a in range(L) for b in range(L) if gcd(gcd(a,b),L)==1}
    assert len(canonical)==J(L)
    reps={r:{key(r,a,b):(a,b) for a,b in canonical.values()} for r in v}
    assert all(len(reps[r])==J(r) for r in v)
    weights={r:{k:1+(i*i+3*r)%13 for i,k in enumerate(C)} for r,C in reps.items()}
    for G in (1,3,5,15):
        bound={r:F(G**2*sum(x*x for x in weights[r].values()),r) for r in v}
        vals=[]
        for g in v:
            if g>G:continue
            for r in v:
                m=r//gcd(g,r)
                d=Counter(key(m,a,b) for a,b in reps[r].values())
                assert set(d.values())=={J(r)//J(m)} and max(d.values())<=G**2
                st['projections']+=1
            for a,b in canonical.values():
                row=[]
                for r in v:
                    row.append(sum(weights[r][k] for k,(x,y) in reps[r].items()
                                          if g*(x*b-y*a)%r==0))
                vals.append(row)
        for i,r in enumerate(v):
            assert r*sum(x[i]**2 for x in vals)<=len(vals)*bound[r]*J(r)
        for I in product(range(len(v)),repeat=3):
            l=lcm(*(v[i] for i in I))
            N=sum(row[I[0]]*row[I[1]]*row[I[2]] for row in vals)
            assert N*N*l<=len(vals)**2*prod(bound[v[i]]*J(v[i]) for i in I)
            st['triple']+=1
        for m in (1,2,3):
            Q=sum(sum(x)**(2*m) for x in vals)
            A=prod([sum(bound.values())]*m)
            H=sum(F(len(divisors(l))**(2*m+2),l) for l in range(1,120))
            # Direct all-tuple bound for the actual least common multiples dividing L.
            K=sum(F(len(divisors(l))**(2*m+2),l) for l in v)
            assert H>=K
            assert Q**2<=len(vals)**2*A**2*L**(2*m)*(1+L)**(2*m)*K
            st['moments']+=1
def constants():
    assert F(167,32)*log(3)<6
    assert 36*4==144
    assert F(1,3)+F(1,9)+F(1,27)+F(1,81)<F(1,2)
    assert F(1,4)*log(2)*2<F('.35')
    for a,d in product(range(1,18),range(1,14)):
        assert (a+1)**d<=comb(a+(1<<d)-1,a)
    assert 2**150>2**140*81
    assert 256//5>=51
    assert 2**640*10**10<2**680
    d=1024
    assert log(100*d*d)+log(2)<F(d,2)
    assert log(4*d)+2*log(2)<F(d,8)
    assert 2**20>200000
    assert 10**16*100000**4<10**40
    assert F(1,2)*F('1.1')<1
    assert 144*2**600*100000**2<2**650
    assert F(1,20)+F(1,6)+F(1,25000)+F('.219')/2<F(1,3)
    assert F('.78')+F('.219')+F(4,25000)<1
    assert F('.798137')+F('.044')/F('.219')+F('.000015')+F(1,1<<95)<F('.9991')
if __name__=='__main__':
    assert __debug__
    s=Counter()
    real(s)
    for L in (45,63,105):moments(L,s)
    constants()
    print(s)

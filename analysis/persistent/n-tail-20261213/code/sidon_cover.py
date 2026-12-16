#!/usr/bin/env python3
"""Here: python3 -I -B -S code/sidon_cover.py"""
from collections import Counter
from itertools import product
from pathlib import Path
from fractions import Fraction as F
from math import gcd,prod,isqrt,ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac
from rms_window import log as ln,lift

def crt(a,b,x,y):
    return x+a*((y-x)*pow(a,-1,b)%b)

def sample():
    totals=Counter()
    for d,P,U,V in ((1,5,7,11),(3,7,11,13),(5,11,7,13),(1,15,11,13),
                     (3,35,13,19),(5,63,17,29),(3,143,31,37),(7,255,41,43)):
        assert gcd(P,d*U*V)==1
        p0=P+1
        while fac(p0)!={p0:1}:p0+=1
        h=d*P*U;g=d*P*V;D=d*P*U*V
        assert U*V>=6*p0 and (max(U,V)**2<=d*P*min(U,V) or P<40)
        # A representative leaf, with offsets at each stage.
        pts=[]
        for t in range(P):
            ch=3*(t*t%p0)+t%2
            x=crt(d,P,1%d,(t+1)%P)
            y=crt(d,P,2%d,t)
            pts.append((crt(d*P,U,x,(ch+2)%U),crt(d*P,V,y,(ch+3)%V)))
        assert len({x for x,y in pts})==len({y for x,y in pts})==P
        pairs={((x-u)%h,(y-v)%g) for x,y in pts for u,v in pts if x!=u}
        assert len(pairs)==P*(P-1)
        totals['unique differences']+=len(pairs)
        for a,b in product(divisors(h),divisors(g)):
            i=gcd(P,a);j=gcd(P,b)
            A=P*gcd(i,j)//(i*j)
            X=U//gcd(a,U);Y=V//gcd(b,V);B=X*Y
            K=h*g//(a*b)
            assert K>=A*A*B
            top=Counter((x%a,y%b) for x,y in pts)
            counts=sorted(top.values(),reverse=True)
            assert counts[0]<=A
            S=sum(m*(m-1) for m in counts)
            assert S<=(A-1)*B
            assert S**3<=(g//b-1)**3*h*g//a
            assert S**3<=(h//a-1)**3*h*g//b
            R=0
            for n,c in enumerate(counts,1):
                R+=c
                assert (R-n)**3<=n*n*K
                totals['cell sums']+=1
            totals['projections']+=1
        for s in divisors(D):
            a=gcd(s,h);b=gcd(s,g)
            num=max(Counter((x%a,y%b) for x,y in pts).values())
            assert num*D*a*b<=h*g*s
            totals['common']+=1
    print(totals)

def feedback():
    tot=Counter()
    # rational feedback at left, right and varying fractions of available widths
    for a in (0,F(1,13),F(2,3),1,4,1000):
        for k in (100000,200000):
            t=F(1);U=a*k+10
            total=k*U+F(k*k,2)
            def prefix(i):return i*U+F(i*i,2)
            d,e=1,k
            while e-d>1:
                h=(d+e)//2
                if 2*prefix(h)>=total:e=h
                else:d=h
            h=e
            J=(2*prefix(h)-total+3)/(k-h)
            assert k<=2*h and h*5<=4*k
            assert 0<J<=12*(a+2)
            for e1,e2 in product((-1,1),repeat=2):
                P=prefix(h)+F(e1,10)
                R=total-prefix(h)+(k-h)*J+F(e2,10)
                assert F("2.8")<=R-P<=F("3.2")
                lb=(U+k+J+1)/R
                assert lb<F(".001")
                tot['segments']+=1
    for t in [10**8*200**6,10**40,10**70]:
        assert ln(F(t,2))-2>6*(ln(200)+2)
        assert t>10**4
    print(tot)

def division():
    n=0
    # after fixing the actual primes on a chain, every initial point,
    # P relation and R update is a partition of the old event
    for P,U,V in ((5,7,11),(7,11,13)):
        p0=7 if P==5 else 11
        c=Counter()
        for t in range(P):
            ch=3*(t*t%p0)+t%2
            for r,x,y in product(range(P),range(U),range(V)):
                c[(r-t)%P,(x-ch)%U,(y-ch)%V]+=1
                n+=1
        assert set(c.values())=={P} and len(c)==P*U*V
    print("states",n)

if __name__=='__main__':
    sample()
    division()
    feedback()

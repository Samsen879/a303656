"""Here: python3 -I -B -S code/center.py"""
from collections import Counter
from math import gcd,lcm,prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors

def allp():
    stat=Counter()
    panels={};steps={}
    for p in fk.inert_primes(7,310):
        h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g);k=D//n;C=p//2//D
        r=D;q=fk.top_prime(p)
        while r%q==0:r//=q
        for parity in fk.CLASSES:
            hits={}
            U=[pow(3,parity[0]+2*i,p) for i in range(h)]
            V=[pow(5,parity[1]+2*i,p) for i in range(g)]
            for i,x in enumerate(U):
                for j,y in enumerate(V):
                    z=(x+y)%p
                    if z:hits.setdefault(z,[]).append((i,j))
            for z,pts in hits.items():
                if p>120 and z not in (1,2,3,(U[0]+V[0])%p):continue
                E=len(pts);b=F(E,n)
                assert b<=F(1,2*C) or (b-F(1,2*C))**2<=F(p,n*n)
                idx=(parity,q,int(z==1))
                for d in divisors(r):
                    v=gcd(n,d);a=gcd(d,h);c=gcd(d,g)
                    cells=Counter((x%a,y%c) for x,y in pts)
                    x=F(v*sum(w*w for w in cells.values()),n*n)-b*b/d
                    b1=F(v*E,n*n);b2=F(k,d);b3=F(p*v,n*n)
                    assert x>=0 and x<=min(b1+b2,b3)
                    assert (max(F(0),x-b1))**2<=F(p*k**3,D*D)
                    assert b1<=b*k*d/D
                    stat['projection']+=1
                    stat['variance' if b3<=b1+b2 else 'ratios']+=1
                    if z==1:steps[p,parity,d]=a,c,cells,b,x
                if z==1:panels.setdefault(idx,[]).append((p,r))
    for (parity,q,_),block in panels.items():
        for p,r in block:
            for t,s in block:
                d=gcd(r,s)
                a,c,B,b,x=steps[p,parity,d]
                A,G,Y,z,y=steps[t,parity,d]
                def eta(a,c,B,p):
                    h,g=fk.periods(p)
                    return {(u,v):F(B[u%a,v%c]*a*c,gcd(h,g)) for u in range(d) for v in range(d)}
                e1=eta(a,c,B,p);e2=eta(A,G,Y,t)
                cross=sum(e1[u]*e2[u] for u in e1)/(d*d)
                assert (cross-b*z)**2<=d*d*x*y
                stat['self' if p==t else 'cross']+=1
                if cross<b*z:stat['negative']+=1
    print(stat)
if __name__=='__main__':allp()

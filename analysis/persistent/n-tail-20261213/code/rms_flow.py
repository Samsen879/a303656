#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rms_flow.py"""
from math import gcd,lcm
from fractions import Fraction as F
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac

def sq(M):return product(range(M),repeat=2)
def rem(x,d):return x[0]%d,x[1]%d

def test(panel,c,z,lam,I,eta,stats):
    # All quantities multiplied by N² times denominator(lam)².
    T={};H={};A={}
    for p in panel:
        h,g=fk.periods(p);D=lcm(h,g)
        pts=set(fk.fibre(p,c,0 if not z else (3**c[0]+5**c[1])%p))
        A[p]=[x for x in sq(D) if (x[0]%h,x[1]%g) in pts]
        T[p]=set(fac(D));H[p]=D
    N=lcm(*H.values());S=sorted(fac(N))
    assert len(S)<=3 and all(v==1 for v in fac(N).values())
    assert I<=lam and I<=4*eta*lam**2
    a=lam.numerator;b=lam.denominator
    def probs(M):
        tab={}
        for p,D in H.items():
            d=gcd(M,D);C=Counter(rem(x,d) for x in A[p])
            tab[p]=lambda x,C=C,d=d,D=D:C[rem(x,d)]*(N*d//D)**2
        return tab
    M=1;before=probs(1)
    for q in S:
        after=probs(M*q)
        J=[j for j in S if j>q]
        k={p:sum(j>=q for j in T[p]) for p in panel}
        R={}
        for x in sq(M):
            f={p:before[p](x) for p in panel}
            base={j:sum(f[p]*(b*b if k[p]==1 else a*b) for p in panel
                        if j in T[p] and q not in T[p]) for j in J}
            # Potential initially u+sqrt(2)*v. Completed event cost is rational.
            u=v=0
            for j in [q]+J:
                r=sum(f[p]*(b*b if k[p]==1 else a*b)
                      for p in panel if j in T[p] and k[p]<3)
                s=sum(f[p]*a*a for p in panel if j in T[p] and k[p]==3)
                u+=r*r+2*s*s;v+=2*r*s
            end=b*b*sum(f[p] for p in panel if q in T[p] and k[p]==1)
            u-=end**2
            R[x]=base,u,v,[]
        for y in sq(q*M):
            base,u,v,L=R[rem(y,M)]
            assert all(k[p]<=2 or q in T[p] for p in panel)
            Y={j:sum(after[p](y)*(b*b if k[p]==2 else a*b)
                     for p in panel if j in T[p] and q in T[p]) for j in J}
            L.append((sum(t*t for t in Y.values()),sum((Y[j]+base[j])**2 for j in J)))
        for base,u,v,L in R.values():
            # Each cell has den units under Haar. Split the quantile exactly.
            den=eta.denominator*I.numerator
            mass=q*q*den
            remove=mass*eta.numerator//eta.denominator
            need=mass*I.denominator//I.numerator
            assert mass>=remove+need
            kept=[]
            for w,y in sorted(L,reverse=True):
                drop=min(den,remove);remove-=drop
                if drop and w:
                    stats['positive drops']+=1
                    stats['fractions']+=drop<den
                if drop<den:kept.append((y,den-drop))
            # The largest possible expected new potential among all admissible kernels.
            val=0
            for y,z0 in sorted(kept,reverse=True):
                amt=min(need,z0);val+=amt*y;need-=amt
            assert not need
            dif=I.numerator*val-u*mass*I.denominator
            assert dif<=0 or dif**2<=2*(v*mass*I.denominator)**2
            stats['transitions']+=1
            stats['irrational']+=v>0
        M*=q;before=after

if __name__=='__main__':
    assert __debug__
    stats=Counter()
    for panel in ((7,11,31,43,71,211),(31,43,211),(7,223)):
        for c,z in product(fk.CLASSES,(0,1)):
            for lam,I,eta in [(F(3,2),F(3,2),F(1,6)),(F(2),F(2),F(1,8)),(F(12),F(2),F(1,256))]:
                test(panel,c,z,lam,I,eta,stats)
    print(stats)

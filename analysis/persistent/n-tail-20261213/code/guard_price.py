#!/usr/bin/env python3
"""Here: python3 -I -B -S code/guard_price.py"""
from collections import Counter
from itertools import product
from math import gcd,lcm
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fee,inflation,multiplier
from batch import histories

def raw(x,y,w,z):
    a,b=gcd(x.m,y.m),gcd(x.n,y.n)
    P=max(x.h//a,x.g//b);Q=max(y.h//a,y.g//b)
    return min(a*b*w*z,w/Q,z/P)

def trials():
    stats=Counter()
    for P in ((7,19,163,487),(11,31,151,251,751),(43,71,211,491,1471),
               (23,67,331,727,3631),(23,67,331,463,727,2311),(79,131,547,911,2731),(223,2591)):
        cells=[Cell(*fk.periods(p)) for p in P];q=cells[0].ell
        R=lcm(*(x.r for x in cells));G=histories(R)
        T=[]
        for i,x in enumerate(cells):
            for j,y in enumerate(cells):
                assert fee(x,y)==inflation(lcm(x.r,y.r))*multiplier(q)*raw(x,y,F(1,x.H),F(1,y.H))
                stats['pairs']+=1
        for c in product((0,1),repeat=2):
            sums=[]
            for i,(p,x) in enumerate(zip(P,cells)):
                opts=[]
                for m in (0,1):
                    z=(pow(3,c[0],p)+pow(5,c[1],p))%p if m else 0
                    pts=fk.fibre(p,c,z)
                    C=Counter((a%x.m,b%x.n) for a,b in pts)
                    w=F(len(pts),x.h*x.g)
                    assert m or w in (0,F(1,x.D))
                    w=F(1,x.D) if not m else w
                    share=F(1) if i<2 else F(1+(p+m)%5,6)
                    den=(x.h//x.m)*(x.g//x.n)
                    opts.append((w,share,{(a,b):F(C[a%x.m,b%x.n],den) for a,b in G}))
                sums.append(opts)
            # Collapse states having the same two conditional averages for all primes.
            group=Counter();seen={}
            for key,d in G.items():
                key0=tuple(a[2][key] for S in sums for a in S)
                group[seen.setdefault(key0,key)]+=d
            total=0
            for i,x in enumerate(cells):
                for j,y in enumerate(cells):
                    I=inflation(lcm(x.r,y.r))
                    upper=0
                    for u,v in product((0,1),repeat=2):
                        w,r1,C=sums[i][u];z,r2,D=sums[j][v]
                        val=I*raw(x,y,w,z)
                        a=sum(d*F(C[key]*D[key],R*R) for key,d in group.items())
                        assert a<=val,(x,y,a,val)
                        upper=max(upper,r1*r2*val)
                        stats['signs']+=1
                    total+=upper
            for modes in product((0,1),repeat=len(P)):
                a=sum(d*sum(sums[i][m][1]*sums[i][m][2][key] for i,m in enumerate(modes))**2
                      for key,d in group.items())/R**2
                assert a<=total
                stats['whole']+=1
    print(stats)
    U=2**120
    assert F(8,2**20)+F(1,U**2)+F(1,10**4)+F(1,2**20)<F(1,4000)
    assert F('.798137')+F('.044')/F('.219')+F(1,U**6)+F(1,10**6)<F('.9991')

if __name__=='__main__':trials()

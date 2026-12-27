# python3 -I -B -S code/mean_hits.py
"""Integrated contacts, ramified clusters and multiplicity cut."""
from collections import Counter
from fractions import Fraction as Q
from math import prod,gcd,lcm
from pathlib import Path
from random import Random
from decimal import Decimal as D, getcontext
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
C=Counter();R=Random(765)
def vp(x,p):
    if not x:return 10**8
    m=0
    while x%p==0:m+=1;x//=p
    return m
def mul(F,G):
    H=Counter()
    for i,a in F.items():
        for k,b in G.items():H[i+k]+=a*b
    return H
def mini(F,p,r):return min(vp(z,p)+r*k for k,z in F.items() if z)
for p in (7,11,19,31):
    for e in (1,2,3):
        for a in range(16):
            P={0:1};wt=Q(0)
            for _ in range(R.randrange(2,8)):
                # Distance pair proportional to a root of p^b X^q-p^c.
                q,b,c=R.randrange(1,11),R.randrange(0,5),R.randrange(0,7)
                P=mul(P,{0:-p**c,q:p**b})
                wt+=q*min(e,max(0,Q(c-b,q)))
                C["fractional"]+=int((c-b)%q!=0 and c>b)
            assert mini(P,p,e)-mini(P,p,0)==wt and wt.denominator==1
            C["Gauss"]+=1
def rational():
    for p in fk.primes_upto(500):
        if p<=5 or p%4!=3:continue
        d=lcm(*fk.periods(p))
        if any(q>5 for q in fac(d)):continue
        # Same fixed a/b, all twists of order dividing f*b.
        for b in range(1,6):
            for a in range(-4,6):
                if gcd(a,b)!=1:continue
                by=Counter(d//gcd(b*j-a,d) for j in range(d))
                assert all(z<=f for f,z in by.items())
                C["rational"]+=1
        # (1+x)^p=1 gives valuation exactly 1/(p-1).
        c=Q(1,p-1)
        assert 1+c==p*c<1+2*c
        C["ramified"]+=1
def pressure():
    for _ in range(130):
        d,e=R.randrange(7,100),R.randrange(1,10)
        z=[(R.randrange(d),R.randrange(1,13),Q(R.randrange(1,20),20)*e)
              for j in range(R.randrange(1,400))]
        for L in [1,2,3,5,9,15]:
            mass=sum(min(e,sum(l*y for j,l,y in z if k==j)) for k in range(d))
            B=e*sum(l>L for j,l,y in z)
            B+=sum(y for i in range(1,L+1) for j,l,y in z if l>=i)
            assert mass<=B
            C["layers"]+=1
    getcontext().prec=100
    for t in (60,100,1000):
        K=D(10)**t
        a=D("1.011")
        for target,entries in [('.809',[a*D('.8'),D('.125')+a*D('.625'),D('.761')]),
            ('.843',[a*5/6,D('.125')+a*11/16,D('.761')])]:
            for power in entries:
                assert (D(target)-power)*K>40*K.ln()+100
                C["exponents"]+=1
rational();pressure();print(dict(C))

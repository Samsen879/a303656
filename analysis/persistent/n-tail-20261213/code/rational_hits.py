# python3 -I -B -S code/rational_hits.py
"""Labels from rational powers with torsion.  Strip the p-part before counting."""
from itertools import product
from collections import Counter
from math import gcd,lcm,isqrt,prod
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac
C=Counter()
def phi(x):return prod((q-1)*q**(i-1) for q,i in fac(x).items())
for b in range(1,161):
    # All vanished Kummer characters can have index no larger than this.
    bad=sum((4*i)%b==0 and (4*j)%b==0 for i,j in product(range(b),repeat=2))
    assert bad==gcd(b,4)**2<=16
    C["characters"]+=1
for p in fk.primes_upto(2000):
    if p<=5 or p%4!=3:continue
    assert fk.is_prime(p)
    d=lcm(*fk.periods(p))
    if any(q>5 for q in fac(d)):continue
    C["p"]+=1
    theta=[tuple(pow(x,j,p) for x in (9,25)) for j in range(d)]
    assert len(set(theta))==d
    for f in divisors(d):
        w=theta[(d//f)%d];r=isqrt(f)
        x,y=next((x,y) for x,y in product(range(-r,r+1),repeat=2)
                 if (x or y) and pow(w[0],x,p)*pow(w[1],y,p)%p==1)
        for a in range(f):
            if gcd(a,f)==1:
                t=theta[(a*d//f)%d]
                assert pow(t[0],x,p)*pow(t[1],y,p)%p==1
        u,v=x*(d//f),y*(d//f)
        z=abs(9**max(u,0)*25**max(v,0)-9**max(-u,0)*25**max(-v,0))
        assert z and z%p==0
        C["orbit"]+=1
        for e in range(3):assert 2*phi(f*p**e)>=f
        for a,b in product(range(-13,14),range(1,9)):
            if gcd(a,b)!=1:continue
            S=[n for n in range(d) if d//gcd(b*n-a,d)==f]
            if S:
                assert gcd(b,d//f)==1 and len(S)<=f
                C["solvable"]+=1
            else:C["empty"]+=1
    for L in (1,2,5,9,15):
        seen=set();total=0
        for b in range(1,L+1):
            for a in range(b-L,L-b+1):
                if gcd(a,b)!=1:continue
                labels={n for n in range(d) if (abs(a)+b)**2*(d//gcd(b*n-a,d))<=L**2}
                seen|=labels;total+=len(labels)
        assert len(seen)<=total<=2*L**2*len(divisors(d))
        C["unions"]+=1
        if total>len(seen):C["overlap"]+=1
print(dict(C))

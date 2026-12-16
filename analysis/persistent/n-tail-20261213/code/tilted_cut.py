#!/usr/bin/env python3
"""Here: python3 -I -B -S code/tilted_cut.py"""
from pathlib import Path
import sys
from math import log as fln,ceil,prod,gcd,lcm
from random import Random
from collections import Counter
from itertools import product
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log
from batch import histories
from energy import fk,Cell,divisors,fac,inflation

def limits():
    b=10**8-4; z=log(b)
    A=F('1.552');a=F('1.166');l=F('.997');r=F('.17')
    assert F('1.55')*F('1.000001')<F('1.55001')
    assert F('1.55001')*F('.751')+F('.00001')<F('1.165')
    assert F('.5')*(F('.5')-2*F('.000001'))*(1-4*z/b)>F('.24999')
    assert r*(A+F(1,b))-r*r/2<F('.24999')
    assert (a+F(1,b)-l*r)**2/(4*l)<F('.24999')
    assert 5*z+log(10000)<b/2
    assert 2*a/(b-4*z)<F('.0000001')
    assert F(b,2)+log(12)<600*(F(b,1000)-2)
    assert 3*(600+12*z)/b+F(7,b)<F('.0001')
    assert (F(b,1000)+2)*log(2)+l*b/2+log(b+13)<(b-z)/2
    assert F(8,10000)*F(b,1100)>5
    assert 2**-44*6<1e-8
    assert F(1,2**22)+F(1,25000000)+4*F(1,10**8)<F(1,10**6)
    assert F('.798137')+F('.044')/F('.219')+F('.000017')+F('.089')/256+F('.00019')+F(1,2**89)<F('.99961')
    print('area upper bounds',float(r*(A+F(1,b))-r*r/2),float((a+F(1,b)-l*r)**2/(4*l)))

def shapes():
    # Atomic models: moments are in units of V, log mass of both parts near 1/4.
    rng=Random(303656)
    B=10**8-4
    st=Counter()
    for i in range(24000):
        # Atoms are (log q / V, weight, part).
        C=[]
        for j in range(2):
            if i<12000:
                if j==0:T=[(rng.uniform(.42,.57),1)]
                else:T=[(rng.uniform(1.2,1.65),1) for _ in range(50)]
            else:T=[(rng.uniform(.01,2.2),rng.random()) for _ in range(rng.randint(1,20))]
            mass=sum(x*a for x,a in T)
            C.extend((x,a*.249999/mass,j) for x,a in T)
        g=sum(a for x,a,j in C)
        if g>=1.166:
            st['direct']+=1
            continue
        H=g
        short=sum(x*a for x,a,j in C if j==0)
        hit=set()
        for x,a,j in sorted(C):
            t=int(x*B)/B
            if t+H>=1.552:hit.add('general')
            if short>.000001 and t+.997*g>=1.166:hit.add('short')
            H-=a
            if j==0:short-=x*a
        assert hit
        st[tuple(sorted(hit))]+=1
    print(st)

def tilted(R,weight):
    def t(q,k):return inflation(q)*(weight[q]/q)**k if k else F(1)
    law={}
    for d in divisors(R):
        P=F(1)
        for q,e in fac(R).items():
            a=fac(d).get(q,0)
            P*=t(q,a)-(t(q,a+1) if a<e else 0)
        assert P>=0
        law[d]=P
    assert sum(law.values())==1
    for d in divisors(R):
        assert sum(w for n,w in law.items() if n%d==0)==inflation(d)/d*prod(weight[q]**e for q,e in fac(d).items())
    return law

def toy():
    st=Counter()
    for S in (5,7,11):
        lo=lambda n:prod(q**a for q,a in fac(n).items() if q<S)
        for high in (5,7,11,13):
            if high<S:continue
            primes=[p for p in fk.inert_primes(5,650)
                    if (p-1)%(2*high)==0 and 105%lo((p-1)//2)==0]
            if not primes: continue
            R=lcm(*(lo((p-1)//2) for p in primes))
            T=histories(R)
            for mode in (1,2):
                weight={q:F(7,4) if q!=3 or mode==1 else F(1) for q in fac(R)}
                v=lambda d: prod(weight[q]**a for q,a in fac(d).items())
                law=tilted(R,weight)
                for cls in fk.CLASSES:
                    B=Counter();A=[]
                    for i,p in enumerate(primes):
                        M=(p-1)//2;r=lo(M)
                        h,g=fk.periods(p)
                        z=0 if i%5==4 else (3**cls[0]+5**cls[1])%p
                        P=fk.fibre(p,cls,z)
                        cap=0
                        for d in divisors(r):
                            a,b=gcd(d,h),gcd(d,g)
                            cnt=Counter((x%a,y%b) for x,y in P)
                            cap=max(cap,F(M*max(cnt.values(),default=0)*a*b,d*h*g)*v(d))
                        B[r]+=cap*r/(M*v(r))
                        A.append((a,b,cnt,F(a*b,h*g)))
                    obs=Counter()
                    for (i,j),weightij in T.items():
                        obs[sum(w*N[i%a,j%b] for a,b,N,w in A)]+=weightij
                    for m in (1,2,4,9):
                        lhs=sum(w*x**m for x,w in obs.items())/R**2
                        rhs=sum(w*sum(B[d] for d in divisors(n))**m for n,w in law.items())
                        assert lhs<=rhs
                        st['moments']+=1
    print(st)
if __name__=='__main__':
    assert __debug__
    limits();shapes();toy()

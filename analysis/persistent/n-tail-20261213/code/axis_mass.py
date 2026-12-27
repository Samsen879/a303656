# Replay: python3 -I -B -S code/axis_mass.py
from math import gcd,lcm,isqrt,prod
from collections import defaultdict,Counter
from fractions import Fraction
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from energy import fk
from native_check import read
from rms_window import log,G,lift

def root(p,g,y):
    m=isqrt(g-1)+1
    steps={pow(25,i,p):i for i in range(m)}
    z=pow(25,-m,p)
    for j in range(m):
        if y in steps: return (j*m+steps[y])%g
        y=y*z%p
    raise ArithmeticError

def paths(p,t):
    g=fk.order(25,p)
    h=fk.order(t,p)
    k=h//gcd(h,g)
    r=root(p,g,pow(t,k,p))
    assert 0<=r<g and h==g*k//gcd(r,g) and g*k==lcm(h,g)
    assert pow(t,k,p)==pow(25,r,p)
    return g,k,r

def small(C):
    a=defaultdict(list)
    for p in fk.inert_primes(7,500):
        g=fk.periods(p)[1]
        S={pow(25,i,p):i for i in range(g)}
        cells=defaultdict(list)
        for t in sorted({i*i%p for i in range(1,p)}):
            key=paths(p,t)
            _,k,r=key
            assert g==key[0] and k%2
            assert all(pow(t,j,p) not in S for j in range(1,k))
            assert S[pow(t,k,p)]==r
            cells[key].append(t)
            C['centres']+=1
        assert all(len(ts)<=key[1] for key,ts in cells.items())
        assert sum(9%p in x for x in cells.values())==1
        assert 9%p in cells[paths(p,9)]
        a[g].append(p)
        C['local']+=1
        C['branches']+=len(cells)
    assert all((25**g-1)%prod(P)==0 for g,P in a.items())
    for g in a:
        assert g>1
        for f in [16,17,20,24,100,500,50000,10**20]:
            # 9(ln 9)<21, 16 n^2 < e^W for n<=3W, W>=16
            assert Fraction(8,3)**min(f,1000)>144*f*f
    assert log(9)<Fraction(11,5) and log(9)>2
    for j in range(3,1001):
        assert log(Fraction(j+1,j-1))<Fraction(9,4*j)
    # Finite check with P=1 and explicitly smaller cutoffs M
    # (integral correction y M^(-1/y)).
    for y in range(2,13):
        for R in (2,3):
            H=R**y
            mass=sum(lift(1)/p for p in fk.primes_upto(H) if p%4==3)
            assert mass>log(Fraction(y,2))*4/9-Fraction(y,R)
            C['Euler']+=1

def real(C):
    a={}
    for k in [200,300]:
        b=read(here/'receipts'/('native%d.csv'%k),1000*k+1)
        assert a.keys().isdisjoint(b)
        a.update(b)
    P=defaultdict(list)
    counts=Counter()
    for p,(x,e) in a.items():
        if p%4!=3: continue
        g,k,r=paths(p,9)
        assert x.h==g*k//gcd(g,r) and x.g==g and fk.periods(p)==(x.h,x.g)
        P[g,k,r].append(p)
        C['actual']+=1
        C['k>1']+=k>1
        C['h=g']+=x.h==x.g
        counts[g*k]+=1
    print('first label',min((g*k,g,k,r,p) for (g,k,r),ps in P.items() for p in ps))
    print('actual D,labels,max load',len(counts),len(P),max(map(len,P.values())))
    X=sum(log(prod(L))*log(prod(L))/(g*k) for (g,k,r),L in P.items())
    X0=sum(log(prod(L))*log(prod(L))/(g*k) for (g,k,r),L in P.items() if k==1 and gcd(r,g)==1)
    print('X,X0 endpoints / 10^26',X.l,X.h,X0.l,X0.h)
    Z=sum(Fraction(j,d) for d,j in counts.items())
    assert X > log(min(counts))*log(min(counts))*Z
    print('mass endpoints / 10^26',int(Z*G),int(Z*G)+1)
    for T in [10**n for n in range(3,12)]:
        U=0
        W=0
        gam=0
        costs=Counter()
        for (g,k,r),pp in P.items():
            gamma=log(prod(pp))
            u=T*gamma.l//(G*g*k)
            assert u==T*gamma.h//(G*g*k)
            costs[g]+=k*u
            W+=g*k*u*u
            gam+=u*gamma
            U+=gamma*u*(u+1)/2
        if W:
            assert U < log(25)*W
            assert max(costs.values())<T*log(25)
            assert gam*gam<X*W
            assert gam>T*X-sum(log(prod(pp)) for pp in P.values())
            C['directions']+=1

if __name__=='__main__':
    C=Counter()
    small(C)
    real(C)
    print(C)

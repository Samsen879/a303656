#!/usr/bin/env python3
"""Here: python3 -I -B -S code/neighbour_mass.py  (optional --full for every norm determinant)"""
from math import gcd, lcm, prod
from collections import Counter,defaultdict
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from square_lift import mul,raised,norm,val
from hankel_box import det

def monic_div(P,Q):
    t=len(P)-len(Q)
    V=P[:]
    A=[0]*(t+1)
    for i in reversed(range(t+1)):
        a=A[i]=V[i+len(Q)-1]
        for j,b in enumerate(Q):V[i+j]-=a*b
    return A,V[:len(Q)-1]

@cache
def phi(r):
    P=[-1]+[0]*(r-1)+[1]
    for d in divisors(r):
        if d<r:
            P,R=monic_div(P,phi(d))
            assert not any(R)
    return P

@cache
def orbit(r,x,y):
    return min((x*t%r,y*t%r) for t in range(1,r+1) if gcd(t,r)==1)

def normval(P,r,x,y):
    Q=phi(r)
    f=[0]*r
    for (i,j),a in P.items():f[(i*x+j*y)%r]+=a
    M=[monic_div([0]*t+f,Q)[1] for t in range(len(Q)-1)]
    z=abs(det(M))
    assert z<=norm(P)**len(M)
    return z

def productnorm(a,K,v,r,x,y):
    def one(u,b):
        t=r//gcd(u,r)
        return abs(sum(c*b**j for j,c in enumerate(phi(t))))**((len(phi(r))-1)//(len(phi(t))-1))
    return one(y,1)**v*prod(one(x,a**k) for k in K)

def assign(L,p,D):
    a,b=pow(9,L,p),pow(25,L,p)
    r=D//gcd(D,L)
    for i in range(r):
        w=a*pow(b,i,p)%p
        # a*b^i may require avoiding one class per prime divisor of r.
        if fk.order(w,p)==r:break
    else:raise AssertionError
    log={pow(w,j,p):j for j in range(r)}
    t=orbit(r,log[a],log[b])
    assert gcd(r,*t)==1
    return (r,*t)

def cases(upper):
    cnt=Counter()
    primes=[(p,lcm(*fk.periods(p))) for p in fk.inert_primes(5,upper)]
    for L in (1,3,5,9,15,21,35,45,63,105,315):
        a,b=9**L,25**L
        R=defaultdict(list)
        for p,D in primes:
            if D//gcd(L,D)<=25:R[assign(L,p,D)].append(p)
        for K in ((1,),(1,2),(1,2,4)):
            F={(0,0):1}
            for k in K:
                F=mul(F,{(1,0):1,(0,0):-a**k})
            for v in (1,2):
                P=mul(F,raised({(0,1):1,(0,0):-1},v))
                assert all(val(P,a**k,b**k)==0 for k in K)
                t=2*K[-1]
                W=abs(val(P,a**t,b**t))
                assert W
                Z=1
                for (r,x,y),ps in R.items():
                    z=productnorm(a,K,v,r,x,y)
                    if '--full' in sys.argv or (L<=15 and r<=15):assert z==normval(P,r,x,y)
                    assert z<=norm(P)**(len(phi(r))-1)
                    assert bool(z)==bool(y)
                    m=len({k%r for k in K})
                    mass=prod(ps)
                    if z:
                        assert z%mass**m==0
                        cnt['nonzero']+=1
                        cnt['many conjugates']+=int(m>1)
                    else:
                        cnt['zero']+=1
                        Z*=mass**v
                    cnt['repeated orbit']+=int(len(ps)>1)
                assert W%Z==0
                cnt['true ledger']+=1
    print(cnt)

def mahler():
    cnt=Counter()
    for L in (1,3,5,9,15,21):
        a,b=9**L,25**L
        C={(1,0):b-1,(0,1):1-a,(0,0):a-b}
        assert val(C,a,b)==0 and val(C,a*a,b*b)!=0
        I=(1,3,5,7,9,11,15)
        for r in I:
            orbs=set()
            P=1
            for i in range(r):
                for j in range(r):
                    k=gcd(r,i,j)
                    t=r//k
                    x,y=orbit(t,i//k,j//k)
                    if (t,x,y) in orbs:continue
                    orbs.add((t,x,y))
                    z=normval(C,t,x,y)
                    assert bool(z)==(t!=1)
                    P*=z or 1
                    cnt['grid orbits']+=1
            # t_r=1, rho=1/max(2,r). The Mahler measure is b-1.
            w=max(2,r)
            assert P*w**(2*r*r)<=(b-1)**(r*r)*(w+1)**(2*r*r)*2**(2*r)*w
            cnt['grids']+=1
        for choice in range(1,2**len(I)):
            a=[(i+1)*((choice>>i)&1) for i in range(len(I))]
            assert sum(a)**2<=2*sum(u*v*gcd(r,s)**2 for r,u in zip(I,a) for s,v in zip(I,a))
            cnt['weights']+=1
    print(cnt)

def weights():
    n=0
    for r in range(1,50,2):
        orbits={orbit(r,i,j) for i in range(r) for j in range(r) if gcd(r,i,j)==1}
        v=len(phi(r))-1
        assert len(orbits)*v==sum(gcd(r,i,j)==1 for i in range(r) for j in range(r))
        for l in range(1,r+1):
            K=range(1,l+1)
            assert len({k%r for k in K if gcd(k,r)==1})==sum(gcd(k,r)==1 for k in K)
            n+=1
    print('pencils and multipliers',n)
if __name__=='__main__':
    weights()
    mahler()
    cases(200000)

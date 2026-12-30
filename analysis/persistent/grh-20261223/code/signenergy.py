"""Here: python3 -I -B -S code/signenergy.py"""
from collections import Counter
from itertools import product
from math import gcd,lcm,prod
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nearhalf import fk

ct=Counter()
@lru_cache(None)
def ds(n):return tuple(e for e in range(1,n+1,2) if n%e==0)
@lru_cache(None)
def cp(e,h,g):
    return gcd(e,h)*gcd(e,g)

def sign(a,p):
    assert a%p
    return 1 if pow(a,(p-1)//2,p)==1 else -1

def sharp(t,uniform):
    return (t*t-1 if uniform else (t-1)*(t-3))//4

def subgroups(p):
    h,g=fk.periods(p)
    for H0 in ds(h):
        H=[pow(9,j*h//H0,p) for j in range(1,H0)]
        for G0 in ds(g):
            G=[pow(25,j*g//G0,p) for j in range(1,G0)]
            T=gcd(H0,G0)
            t=set(H)&set(G)
            assert len(t)==T-1
            v=Counter()
            for a,b in product(H,G):
                if a==b:continue
                x=sign(b-1,p);y=sign(1-a,p);z=sign(a-b,p)
                v[(x*z,y*z,a in t and b in t)]+=1
                ct['shift']+=1
            for a,b in product((-1,1),repeat=2):
                assert v[a,b,True]==sharp(T,a==b==1)
                assert v[a,b,False]+v[-a,-b,False]==((H0-1)*(G0-1)-(T-1)**2)//2
                ct['pattern']+=1

def example(p):
    h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g)
    k=D//n;C=(p-1)//(2*D)
    q=fk.top_prime(p);Q=q**fk.factorize(D)[q];r=D//Q
    assert r%q and all(t<q for t in fk.factorize(r))
    assert Q*2<=p-1 and Q%2==1
    J={};phi={}
    for e in ds(D):
        J[e]=cp(e,h,g)-sum(J[d] for d in ds(e) if d!=e)
        phi[e]=e-sum(phi[d] for d in ds(e) if d!=e)
        assert J[e]==cp(e,h,g)*prod(1-F(cp(e//l,h,g),cp(e,h,g)) for l in fk.factorize(e))
    for o in product((0,1),repeat=2):
        s=sign(3**o[0],p);t=sign(5**o[1],p)
        for z in range(1,p):
            u=sign(-z,p);equal=s==t==u
            points=fk.fibre(p,o,z)
            E=len(points)
            if C==k==1:assert E==(p+(1 if equal else -3))//4
            ct['fibre']+=1;spec={}
            for e in ds(D):
                a=gcd(e,h);b=gcd(e,g)
                cell=Counter((x%a,y%b) for x,y in points)
                pairs=sum(m*(m-1) for m in cell.values())
                H=h//a;G=g//b;T=gcd(H,G)
                R=((H-1)*(G-1)-(T-1)**2)//2+sharp(T,equal)
                assert pairs<=R
                ct['boxes']+=1
                target=a*b*(E+pairs)
                spec[e]=target-sum(spec[d] for d in ds(e) if d!=e)
                val=spec[e]
                assert val>=0
                if r%e==0 and e>1 and (n%fk.top_prime(p)==0) and n*n>=24*k*p:
                    # rational test using b=max(E/n,1/2)
                    assert target*4<=e*max(n*n,4*E*E)
                    ct['cap']+=1
                if e==1:
                    assert target==E*E
                    continue
                tau=F(J[e],a*b)
                cap=min(J[e]*p,F(a*b*E)+F(h*g,2),
                    J[e]*E+F((1<<len(fk.factorize(e)))*h*g,4)*tau)
                assert val<=cap
                if C==k==1:
                    assert pairs==R
                    assert 4*target==p*e*e+D*D-(0 if equal else 4*D*e)
                    assert 4*val==p*J[e]-(0 if equal else 4*D*phi[e])
                    if r%e==0:assert target<=e*E**2
                    ct['full']+=1
                ct['spectrum']+=1
                if cap<min(a*b*p,a*b*E+h*g):ct['better']+=1

if __name__=='__main__':
    for p in fk.inert_primes(7,499):
        ct['primes']+=1
        example(p)
        if p<=299:subgroups(p)
    print(dict(ct))
    assert min(ct[k] for k in ('primes','shift','pattern','fibre','boxes','full','spectrum','better','cap'))

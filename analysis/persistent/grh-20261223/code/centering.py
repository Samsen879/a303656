"""From here: python3 -I -B -S code/centering.py"""
from fractions import Fraction as F
from math import gcd,lcm,prod
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import mu,ds,invI,fac,price,fk

@lru_cache(None)
def phi(m):
    return prod((p-1)*p**(a-1) for p,a in fac(m).items())

@lru_cache(None)
def shapes(D):
    return [(i,j,phi(D//i)*phi(D//j)) for i in ds(D) for j in ds(D) if gcd(i,j)==1]

@lru_cache(None)
def local(D):
    r=shapes(D)
    N=sum(n for i,j,n in r)
    assert F(N,D*D)==prod(1-F(1,p*p) for p in fac(D))
    z=Counter()
    for i,j,n in r:z[i*j]+=n
    for d in ds(D):
        prob=F(1)
        for l,a in fac(D).items():
            v=fac(d).get(l,0)
            if not v:prob*=F(l-1,l+1)
            elif v==a:prob*=F(2,(l+1)*l**(a-1))
            else:prob*=F(2*(l-1),(l+1)*l**v)
        assert F(z[d],N)==prob
    return N

def test():
    counts=Counter()
    for M in [*range(3,3102,2),45045,500501,3**10*5,400023,5*7*11*13*17*19]:
        p=2*M+1
        true=fk.is_prime(p)
        h,g=fk.periods(p) if true else (0,0)
        exact=0;main=0
        # Theta/(log p) at X=2M by the original power condition.
        a={x:int(true and pow(9,M//x,p)==1) for x in ds(M)}
        b={x:int(true and pow(25,M//x,p)==1) for x in ds(M)}
        if true:
            assert p%4==3 and all(a[x]==int(M//h%x==0) and b[x]==int(M//g%x==0) for x in ds(M))
        if M<=100:
            ps=[l for l in fk.inert_primes(2*M+1,4*M) if l//2%M==0]
            assert ps==([p] if true else [])
        signed=F();coeff=Counter();ref=F()
        for D in ds(M):
            C=M//D
            assert local(D)==sum(n for i,j,n in shapes(D))
            if D>1:
                q=max(fac(D));r=D//q**fac(D)[q]
                # Finite, rational, capped weights. Check exact inversion before scaling by log p.
                d=(F(4,3) if q<=31 else F(1))/invI(r)/D
                S=sum(F(price(e),q*(e+2)**2) for e in ds(r))
            else:d=S=F()
            for i,j,n in shapes(D):
                w=d*min(F(5),min(i,j)*S)
                e=0
                for x in ds(D//i):
                    if not mu(x):continue
                    for y in ds(D//j):
                        s=mu(x)*mu(y)
                        u=C*i*x;v=C*j*y
                        e+=s*a[u]*b[v]
                        if s:coeff[u,v]+=s*w
                assert e==int(true and D//i==h and D//j==g)
                signed+=w*e;ref+=w*n
                main+=n;exact+=e
                counts['shapes']+=1
        assert exact==int(true) and main==M*M
        assert sum(w*a[u]*b[v] for (u,v),w in coeff.items())==signed
        assert sum(w*F(1,u*v) for (u,v),w in coeff.items())==ref/(M*M)
        counts['M']+=1;counts['true']+=true
        counts['negative']+=sum(x<0 for x in coeff.values())
        counts['positive']+=sum(x>0 for x in coeff.values())
    print(dict(counts))
if __name__=='__main__':test()

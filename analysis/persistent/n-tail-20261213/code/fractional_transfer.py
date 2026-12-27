# python3 -I -B -S code/fractional_transfer.py
"""Power estimates and log-size checks for shrinking rank windows."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,lcm,isqrt,log,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac
from skew import basis,dirs,dot
from angular_rank import tot
C=Counter()

def small():
    # Include even parents. First-coordinate chart. Ordinary parts are exact.
    by_parent=defaultdict(lambda:defaultdict(list))
    cyclo={}
    for n in range(1,361):
        a=9**n-1
        for f,z in cyclo.items():
            if n%f==0:
                assert a%z==0
                a//=z
        cyclo[n]=a
        for b in range(n):
            q=gcd(a,pow(9,b,a)-25)
            if q==1:continue
            ordinary=q
            while (h:=gcd(ordinary,n))!=1:ordinary//=h
            assert q//ordinary==gcd(q,n)
            for p,k in fac(n).items():
                if p==2 or k>1:continue
                d=n//p
                for z in basis(1,b%d,d):
                    assert dot(z,(1,b))%d==0
                    assert (pow(9,p*z[0],ordinary)*pow(25,p*z[1],ordinary)-1)%ordinary==0
                    C['parent vectors']+=1
                by_parent[d,b%d][p].append((q,ordinary))
    for (d,b),hits in by_parent.items():
        L=2+log(360)
        for H in (1,10,100,1000):
            y=d/(8*L*H)
            for j in range(14):
                N=0;Q=0;threshold=y*2**j
                for p,v in hits.items():
                    q,s=max(v)
                    if log(s)/p<threshold:continue
                    N+=p;Q+=log(s)
                if N:
                    assert threshold*N<=Q+1e-10 and N<=360**2
                    ell=(16*N-1).bit_length()
                    assert ell<=5*L
                    assert Q<=1e5*(d*N)**.5*(1+ell**.5*(N/d)**.25)
                    C['active thresholds']+=1
                    C['even parents']+=int(d%2==0)
            lhs=rhs=0.
            for p,v in hits.items():
                q,s=max(v)
                x=log(s)/p
                lhs+=log(p)*max(0,log(q)/(tot(d)*(p-1))-3/H)
                rhs+=log(p)*(log(d*p)/(tot(d)*(p-1))+4*L/d*x*(x>=y))
            assert lhs<=rhs+1e-10
            C['full splits']+=1;C['positive']+=int(lhs>0)

def analytical():
    for H in (10**6,10**20,10**100,10**200):
        L=12040*H.bit_length()+4
        for d in (1,isqrt(H),H,3*H,H**2,H**3):
            T=10**19*L**5*H*(1+F(H,d))
            l=max(10**5*L,ceil(T/isqrt(d)))
            assert d*l*l>=T*T
            # First implication times H. Take a signed integer bound by squaring.
            assert (2*10**16*L**5*H*(d+H)*100)**2 < d**3*l*l
            assert 25344*H**2*L**4*100<d*l*l
            for g in (1,2,H,2*H):
                k=H**500;s=3*l//4
                # relative binomial error at a positive mass >= 1/H
                assert s>=50000*L and s<=k//(1000*H)
                assert 54*s*H*2<2**(s.bit_length()+H.bit_length()+8)
                assert (s.bit_length()+H.bit_length()+8)*100<=s
                u=F(k*g,2*H*s)
                assert (s+F(s,100))*u<F(k*g,H)
                assert s-L>=s*F(99,100)
                C['rank tests']+=1
    assert 8*10**26*32<10**30

if __name__=='__main__':
    small();analytical();print(C)

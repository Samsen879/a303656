# python3 -I -B -S code/rank_profile.py
from collections import Counter
from math import comb,lcm,gcd
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_weights import piv
from energy import fk
cnt=Counter()

def jets(x,y,r,I,p):
    for a in range(r):
        for b in range(r-a):
            yield [comb(i,a)*comb(j,b)*pow(x,i-a,p)*pow(y,j-b,p)%p for i,j in I]

def tests():
    p=1009
    for d in (3,7,9):
        g=next(i for i in range(1,p) if fk.order(i,p)==d)
        for k in (2,3,4):
            roots=[(1,1),(1,g),(g,g*g%p),(g,pow(g,3,p)),(pow(g,2,p),g)]
            assert len(set(roots))==len(roots)
            assert all(x!=9 and y!=25 for x,y in roots)
            for a in (0,1):
                r=[1+(i+a)%3 for i in range(5)]
                n=k+sum(r)
                I=list(product(range(2,2+n),repeat=2))
                E=list(jets(9,25,k,I,p))
                W=[list(jets(x,y,h,I,p)) for (x,y),h in zip(roots,r)]
                assert len(piv(E+sum(W,[]),p))==k*(k+1)//2+sum(h*(h+1)//2 for h in r)
                # Restrict to a slice of the spectrum by exact rank subtraction.
                V=E+sum(W[::2],[])
                Z=W[1]+W[2]+W[3]
                b=len(piv(V,p))+len(piv(Z,p))-len(piv(V+Z,p))
                assert b==r[2]*(r[2]+1)//2
                cnt['slices']+=1
                def apply(v,a):
                    return [sum((comb(a,h)*comb(k-a,l)*(-9)**(a-h)*(-25)**(k-a-l)
                             *v[(i+h)*n+j+l]) for h in range(a+1) for l in range(k-a+1))%p
                             for i,j in product(range(n-k),repeat=2)]
                for a in range(k+1):
                    assert all(not any(apply(v,a)) for v in E)
                    assert len(piv((apply(v,a) for v in sum(W,[])),p))==sum(map(len,W))
                    cnt['rank after difference']+=1

def cutoff():
    # Exact tests for the finite difference/Hasse bounds near their small edges.
    for k in (3,10,17,21,65):
        n=k**4
        for j in range(1,k):
            assert comb(2*n,j)*j**j<=(6*n)**j
            cnt['binom']+=1
    for H in (10**6,10**8,10**20):
        L=12040*H.bit_length()+4
        ell=10**4*H**2*L**3
        assert 10**4*H**2*L**3==ell
        assert (3*L)*13*H<ell
        assert 4*(6*ell).bit_length()*H<ell
        assert ell*1000*H<H**500
        assert (300*H**3010).bit_length()*13*H<ell
        cnt['large edges']+=1

def occupancy():
    for K in (1,2,3,4,5,6,7):
        pk=[p for p in fk.inert_primes(7,100000)
            if 3**K<=lcm(*fk.periods(p))<3**(2*K)]
        for p in pk:
            d=lcm(*fk.periods(p))
            if any(q not in (3,5) for q in fk.factorize(d)):continue
            # Exact rank normalizations for the arithmetic implication.
            assert p>d and p>3**K
            D=3**(2*K)
            k=D*D
            m=(k+20*d-1)//(20*d)
            assert 400*d*d*m*(m+1)>=k*k
            assert k*D*(D-1)//2<=(k*k-1)//2
            cnt['actual labels']+=1
    for d in range(2,125):
        for e in range(1,d+1):
            for count in range(1,10):
                k=125**2
                m=F(k*count,20*e)
                assert 800*e*m**2>=k*k*F(count,d)
                cnt['cross and normalization']+=1
if __name__=='__main__':
    tests();cutoff();occupancy();print(cnt)

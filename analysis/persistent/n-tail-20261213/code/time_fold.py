# OPENBLAS_NUM_THREADS=1 python3 -I -B code/time_fold.py
"""Cyclic moments, extrapolation, dual integrals and failures of squaring."""
from pathlib import Path
from fractions import Fraction as Fr
from collections import Counter,defaultdict
from math import comb,gcd,lcm,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from sympy import Matrix
C=Counter()

def binom(t,l):
    return comb(t,l) if t>=0 else (-1)**l*comb(l-t-1,l)
def moments(z,powers,M,L):
    classes=[]
    for p,e in powers:
        r=defaultdict(list)
        for i,a in enumerate(z):r[a%(p**e)].append(i)
        classes+=list(r.values())
    rows=[]
    for cl in classes:
        for t in range(M):
            rows.append([a**t*binom(t,k) if i in cl else 0
                         for i,a in enumerate(z) for k in range(L+1)])
    Z=Matrix(rows)
    V=Z.nullspace()
    assert V
    C['systems']+=1
    for v in V[:4]:
        g=lcm(*(int(t.q) for t in v))
        b=[int(t*g) for t in v]
        c=[b[i*(L+1):(i+1)*(L+1)] for i in range(len(z))]
        def P(i,t):
            return sum(a*binom(t,l) for l,a in enumerate(c[i]))
        G=prod(p**e for p,e in powers)
        m=M-L
        for t in range(-4,M+6):
            vals=[P(i,t)*Fr(z[i])**t for i in range(len(z))]
            assert sum(vals).numerator%G**m==0
            C['true values']+=1
            if t==M:C['sharp']+=int(gcd(G**(m+1),sum(vals).numerator)==G**m)
            for (p,e) in powers:
                for r in set(a%p**e for a in z):
                    w=sum(val for val,a in zip(vals,z) if a%p**e==r)
                    assert w.numerator%p**(e*m)==0
                    if 0<=t<M:assert w==0
                    C['folded values']+=1
                    C['nonzero folded']+=int(w!=0)
        # Alternate binomial transform for the reciprocal endpoints.
        F=[[(-1)**t*comb(M-1,t)*P(i,t)*z[i]**t for t in range(M)]
           for i in range(len(z))]
        for cl in classes:
            assert all(sum(F[i][t] for i in cl)==0 for t in range(M))
        # P(t) is a polynomial of degree <=L.
        # F_i has a zero of order m-1 at T=1/z_i, not at z_i.
        for i,a in enumerate(z):
            for l in range(m-1):
                assert sum(Fr(u*binom(t,l),a**t) for t,u in enumerate(F[i]))==0
                C['root orders']+=1
        den=lcm(*range(1,M+5))
        for k in range(5):
            r=sum(u*Fr(den,(t+k+1)*a**(t+k+1)) for a,f in zip(z,F)
                  for t,u in enumerate(f))
            assert r.numerator%G**m==0
            # Exact signed bridge to negative integer time.
            kk=k+1
            v0=sum(P(i,-kk)*Fr(a)**(-kk) for i,a in enumerate(z))
            assert r*(kk*comb(M+kk-1,kk))==den*v0
            C['integrals']+=1
        # A square need not retain the modulus.
        s=0
        for a,f in zip(z,F):
            for b,g in zip(z,F):
                y=max(a,b)
                s+=sum(Fr(u*v,y**(i+j+1)*(i+j+1)) for i,u in enumerate(f) if u
                      for j,v in enumerate(g) if v)
        assert s>0
        C['positive squares']+=1
        if (s*lcm(*range(1,2*M))).numerator%G**m:
            C['false square']+=1

def ex():
    z=[9**i*25**j for i in range(5) for j in range(4)]
    for p in (7,11):
        h,g=fk.order(9,p),fk.order(25,p)
        assert lcm(h,g)==(p-1)//2
        # Exact common roots for powers, and test p^e by raising both bases.
        for m,l in [(3,1),(4,1),(5,2),(8,4)]:
            moments(z,[(p,1)],m,l)
    for p,e in [(7,2),(11,2)]:
        z0=[pow(9,p*i)*pow(25,p*j) for i in range(4) for j in range(3)]
        moments(z0,[(p,e)],3,1)
    moments(z,[(7,1),(11,1)],4,2)
    moments([9**i for i in range(7)],[(2,3)],5,2)
    moments([1,9,729,6561],[(7,1)],2,1)
    # A combination of two different folded classes rather than single kernel columns.
    z=[1,9,729,6561]
    F=[[1,-730,729],[1,-6570,59049]]
    F.extend([[-u for u in f] for f in F])
    for a,f in zip(z,F):
        assert sum(Fr(u,a**i) for i,u in enumerate(f))==0
        assert all(sum(g[i] for b,g in zip(z,F) if (a-b)%7==0)==0
                   for i in range(len(f)))
    v=sum(Fr(u,a**(i+1)*(i+1)) for a,f in zip(z,F) for i,u in enumerate(f))
    assert v and (v*6).numerator%49==0
    s=sum(Fr(u*v,(i+j+1)*max(a,b)**(i+j+1))
          for a,h in zip(z,F) for b,g in zip(z,F)
          for i,u in enumerate(h) for j,v in enumerate(g))
    assert s==Fr(214863460794368,10460353203) and (s*60).numerator%7!=0
    for a,f in zip(z,F):
        vals=[Fr(2*6561**2*u,(-a)**i*comb(2,i)) for i,u in enumerate(f)]
        assert all(v.denominator==1 for v in vals)
        assert vals[2]+vals[0]==2*vals[1]
    C['two-class counterexample']+=1
    for U in [10**100,10**105]:
        for l in (3,5):
            assert 2*l*U**200<U**201
            assert 4*l*10<U**(100000-8000-200-90000)
            assert 10*2<U
            C['scaled checks']+=1
    print(C)
if __name__=='__main__':ex()

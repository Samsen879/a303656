"""Here: python3 -I -B -S code/lowpolar.py | cmp - code/receipts/lowpolar.txt"""
from pathlib import Path
from math import ceil,isqrt,prod,gcd
from fractions import Fraction as F
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lowdiagonal import params,fk
U=1<<88
@lru_cache(None)
def I(p):
    return F(4,3) if p<=31 else F(2)

def menu(q):
    # Combine the geometric and integer measures at coinciding parameters.
    A=1
    while A*A<q*q.bit_length()**2:A+=1
    M=0
    d={}
    while params(M)[0]<A:
        x,h=params(M)
        d[x]=h
        M+=1
    d[A]=F(63,64)*F(32,M+32)+F(1,64*A)
    for j in range(1,A):d[j]=d.get(j,0)+F(1,64*j*(j+1))
    assert sum(d.values())==1
    return d

@lru_cache(None)
def local(p,i,A):
    h=isqrt(U*U//p)
    z=A/(p*p.bit_length())
    lo=min(F(h,U),z)
    hi=min(F(h+1,U),z)
    assert 0<lo<=hi<1
    if not i:return 1+I(p)*lo/(1-lo)
    return 1/(1-lo)+sum((p*hi)**(-k) for k in range(1,i+1))

def inverse(q,P,r):
    # Lower bound all local rows; reciprocals give upper bounds throughout.
    if not P:
        assert q==3 and r==1
        return F(1)
    d=fk.factorize(r) if r>1 else {}
    return F(sum(ceil(U*t/prod(local(p,d.get(p,0),A) for p in P))
                 for A,t in menu(q).items()),U)

def main():
    cnt=ns=0
    for q in (3,5,7,11,13,17,23,37,61,97):
        P=fk.primes_upto(q-1)[1:]
        R=[r for r in range(1,186,2) if r==1 or max(fk.factorize(r))<q]
        divisors={r:[d for d in R if not r%d] for r in R}
        C={r:prod((I(p) for p in P if not r%p),start=F(1))/r for r in R}
        j={}
        for r in R:
            j[r]=1/C[r]-sum(j[d] for d in divisors[r] if d<r)
            assert j[r]>0
        W={r:inverse(q,P,r) for r in R}
        assert all(0<w<=1 for w in W.values())
        for k in range(25):
            t={d:F(((k+53*d)*(k+d**2))%107-53,53) for d in R}
            lhs=sum(C[r]*W[r]*sum(t[d] for d in divisors[r])**2 for r in R)
            rhs=sum(t[d]**2/j[d] for d in R)
            assert lhs<=rhs
            cnt+=1
        # Equality of the divisor expansion and the gcd kernel.
        for r in R:
            for s in R:
                l=r*s//gcd(r,s)
                assert C[r]*C[s]*sum(j[d] for d in divisors[r] if not s%d)==prod(
                    (I(p) for p in P if not l%p),start=F(1))/l
                ns+=1
        print(q,len(R),len(menu(q)),ceil(U*W[1]),ceil(U*min(W.values())))
        local.cache_clear()
    print('polar rows and ordered pairs',cnt,ns)
    print('PASS')
if __name__=='__main__':
    main()

"""Here: python3 -I -B -S code/resolution.py"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, isqrt, prod
from hashlib import sha256
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds
from split import root,loglo
from energy import fk,fac,divisors

def constants():
    for a,beta,B in ((F(4,3),F(4),F(9,2)),(F(9,8),F(13,2),F(32,5))):
        x=root(2*a)[1];lo,hi=root(1/a)
        w=4*(x-1)*(1-lo)/loglo(a)
        d=(x+1)*(1+hi)/loglo(a)
        assert (d+(beta**2-F(1,4))*w)/(2*beta)<B-F(1,100)
    assert (6+F(63,4)*3)/8<7
    V=10**18;L0,L1=logbounds(V)
    assert 40<L0<L1<42
    assert V>10**13*L1*L1 and V>10**6*L1
    assert F(79,1000)*V>logbounds(102400)[1]+4*L1
    assert F(19,1000)*V>logbounds(1200)[1]+3*L1
    assert (16*L0+2)/(100*L0)<F(17,100)
    assert (15*V//16)>100*L1
    assert F(48,105)**2>F(1,5)
    assert V**2/(400000000*L1**2)>3000*(V+1)
    assert F(4,3)*F(7,27)*F(13,25)*F(37,49)**2>F(1,10)
    print('strict constants and large endpoints PASS')

def sieve():
    # A toy roughness sieve.  Check both truncation signs without using GRH.
    den=1
    ps=(3,5,7,11,13,17,19,23,29)
    for p in ps:den*=p if p in (3,5,7) else p-1
    assert 48==sum(gcd(i,105)==1 for i in range(105))
    for n in range(1,101,2):
        for b in range(115):
            both=[sum((-1)**r*comb(b,r) for r in range(k+1)) for k in (n,n+1)]
            assert both[0]<=int(b==0)<=both[1]
    def phi(x):return prod((p-1)*p**(e-1) for p,e in fac(x).items())
    def mob(x):return (-1)**len(fac(x))
    nt=0
    for D in (105,315):
        sums=[0]*(len(ps)+1)
        for k in range(len(ps)+1):
            for s in combinations(ps,k):
                d=prod(s)
                t=sum(F(mob(u)*mob(v),u*v*phi(D*d)) for u in divisors(105) for v in divisors(105))
                assert t==F(48,105)**2/phi(D)/prod(p if p in (3,5,7) else p-1 for p in s)
                sums[k]+=(-1)**k*t
                nt+=1
        for k in range(1,len(ps),2):
            assert sum(sums[:k+1])<=sum(sums)<=sum(sums[:k+2])
    print('Bonferroni brackets 5750, local main terms',nt,'PASS')

def actual():
    # Small scale analogue of (24),(26), without the (25) or size assertions.
    X=2**40
    primes=fk.primes_upto(isqrt(X//105)+1)
    used=set();rows=[];hsh=sha256()
    for sigma,D in ((1,105),(2,315)):
        k=X//(2*D)|1
        for t in range(1,D):
            if t%3!=sigma or gcd(t,D)>1: continue
            while True:
                k+=2
                M=D*k;p=2*M+1
                assert X<p<=2*X
                if k in used or not fk.is_prime(p) or not fk.is_prime(k): continue
                if not all(pow(a,M,p)==1 and all(gcd(pow(a,M//l,p)-1,p)==1 for l in (3,5,7,k)) for a in (9,25)):continue
                assert all(k%l for l in primes if l*l<=k)
                assert fk.is_inert(p) and fk.periods(p)==(M,M)
                break
            used.add(k)
            gamma=pow(9,k,p)
            u=(-pow(gamma,(D+1)//2,p))%p;v=pow(gamma,t*((D+1)//2),p)
            assert pow(3,M+(D+1)*k,p)==u
            assert pow(v,M,p)==1
            for z in (u*u%p,v*v%p):
                assert pow(z,D,p)==1 and all(pow(z,D//l,p)!=1 for l in fac(D))
            rows.append((p,D,k,t,u,v))
            hsh.update(f'{p},{D},{k},{t},{u},{v}\n'.encode())
    assert len(rows)==len(used)==96
    seen=set();hits=set();tests=0
    for p,D,k,t,u,v in rows:
        changes={(1,k),(k,1),(k,k)}
        assert not(changes&seen);seen.update(changes)
        rhs={pow(v,2*b,p):b for b in range(D)}
        assert len(rhs)==D
        for a in range(D):
            b=rhs[-pow(u,2*a+1,p)%p]
            assert (2*a+1-2*t*b)%D==0
            tests+=1
            for aa in range(a,315,D):
                for bb in range(b,315,D):
                    hits.add((aa,bb))
    qs=zero=full=0
    for a in range(45):
        for b in range(45):
            count=sum((aa,bb) in hits for aa in range(a,315,45) for bb in range(b,315,45))
            qs+=count*count
            if gcd((2*a+1)*b,15)==1:
                assert count==37;full+=1
            if not count:zero+=1
    assert full==45**2*F(4,9)*F(16,25)
    B=F(4*qs,3*45**2*49**2)
    assert B>F(1,10)
    print('small projected labels',len(rows),'changed half-index pairs',len(seen),'fibre points',tests)
    print('low cells with unit property',full,'empty cells',zero,'Haar second price',B)
    print('sha256 of p,D,k,t,u,v rows',hsh.hexdigest())

if __name__=='__main__':
    constants();sieve();actual()

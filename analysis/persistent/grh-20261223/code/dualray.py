# Replay: python3 -I -B code/dualray.py | cmp - code/receipts/dualray.txt  (mpmath 1.3.0)
"""DUALRAY. Rational margins, independent finite checks, plus complex diagnostics."""
from collections import Counter
from fractions import Fraction as F
from math import lcm, isqrt, gcd, factorial, comb
from pathlib import Path
import sys
import mpmath as mp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk, divisors
from complement import loglo,loghi,ehi
from raygauss import nm, power


def constants():
    assert 900 < 2**10 and 3**4 <= 2**7 and 5**4 <= 2**19
    assert F(1,2) < loglo(2) < loghi(2) < 1
    assert 2**16+97+32*97 < 2**17 and 1+32*97*F(1,2**16) < 2
    assert 6+96*(F(5,32)-3*loglo(2)) < -170
    assert ehi(F(3,16)+F(1,4)) < 2
    assert 2*loghi(7) < 4
    assert 128 > 179*loghi(2)
    assert 72*2**152*16 < 2**358
    tests = 0
    for d in (2,4,6,10,12,22,30):
        for k in (2,3,4,7,12):
            for t in (0,1,11,374):
                s = F(1,2)-k
                q = F(1)
                for j in range(2*k):
                    q *= (s+j)**2+t*t
                v = F(1)
                for j in range(k):
                    v *= (F(1,2)+j)**2+t*t
                assert v*v == q and v**(d//2) <= (k+t)**(d*k)
                tests += 1
    print("margins and exact gamma products",tests,"PASS")


def laguerre(b,x):
    return factorial(b)*sum(comb(b,j)*(-x)**j/factorial(j) for j in range(b+1))


def theta():
    # Q=3r^2. psi((alpha)) = chi(alpha), trivial on Eisenstein units.
    # Independent of the orbit code. Use a genuinely complex root number.
    mp.mp.dps=78
    num=nonreal=mutation=0
    for r in (5,7,11,13):
        R=[(a,b) for a in range(r) for b in range(r) if nm((a,b))%r]
        if r%3==2:
            g=next(a for a in R if all(power(a,(r*r-1)//t,r)!=(1,0) for t in fk.factorize(r*r-1)))
            h=(r*r-1)//6
            E={power(g,j,r):j%h for j in range(r*r-1)}
        else:
            h=r-1
            g=next(x for x in range(2,r) if len({pow(x,j,r) for j in range(h)})==h)
            ind={pow(g,j,r):j for j in range(h)}
            E={x:ind[nm(x)%r] for x in R}
        assert E[(1,0)] == E[(0,1)] == E[(r-1,0)] == 0
        vals=[mp.expjpi(mp.mpf(2*i)/h) for i in range(h)]
        eps=mp.fsum(vals[E[x]]*mp.expjpi(mp.mpf(2*x[1])/r) for x in R)/r
        assert abs(abs(eps)-1)<mp.mpf('1e-68')
        nonreal += abs(eps.imag)>mp.mpf('1e-4')
        count=Counter()
        maxN=1100
        q=isqrt(2*maxN)+1
        for a in range(-q,q+1):
            for b in range(-q,q+1):
                n=nm((a,b))
                if n<=maxN and n%r:
                    count[n,E[(a%r,b%r)]]+=1
        assert all(n%6==0 for n in count.values())
        coef=Counter()
        for (n,e),v in count.items():
            coef[n] += vals[e]*(v//6)
        c=2*mp.pi/(mp.sqrt(3)*r)
        for u,w in ((1,0),(8,1),(13,-2)):
            z=mp.mpc(u,w)/(1 if u==1 else 10)
            for b in (0,1,2,4):
                left=mp.fsum(v*(c*n)**b*mp.exp(-z*c*n) for n,v in coef.items())
                base=mp.fsum(mp.conj(v)*laguerre(b,c*n/z)*mp.exp(-c*n/z)
                             for n,v in coef.items())/z**(b+1)
                assert abs(left-eps*base)<mp.mpf('1e-62')
                mutation += abs(left-mp.conj(eps)*base)>mp.mpf('1e-8')
                num += 1
    assert nonreal and mutation
    print("theta transforms, error below 1e-62 in diagnostic",num,
          "nonreal roots",nonreal,"conjugation detected",mutation)


def orbits(p,l):
    a,b=[pow(u,(p-1)//l,p) for u in (3,5)]
    if a==1:
        return l+1 if b==1 else l
    return next(j for j in range(l) if pow(a,j,p)==b)


def prime_checks():
    total=passing=actual=alone=0
    tab={3:[0]*5,5:[0]*7}
    for p in fk.primes_upto(180000):
        if p<=5 or p%4!=3:
            continue
        M=(p-1)//2
        D=lcm(*fk.periods(p))
        Z={}
        for l in (3,5):
            if M%l==0:
                i=orbits(p,l)
                tab[l][i]+=1
                Z[l]=i==l+1
                assert Z[l]==(M//D%l==0)
        for d in divisors(M):
            hit=all(z==(M//d%l==0) for l,z in Z.items())
            simple=3 not in Z or Z[3]==(M//d%3==0)
            assert not hit or simple
            if d==D:
                assert hit
                actual+=1
            total+=1
            passing+=hit
            alone+=simple
    assert all(min(a)>0 for a in tab.values())
    print("orbit counts",tab)
    print("candidate orders, cubic alone, two tests, exact",total,alone,passing,actual)


if __name__=='__main__':
    constants()
    prime_checks()
    theta()

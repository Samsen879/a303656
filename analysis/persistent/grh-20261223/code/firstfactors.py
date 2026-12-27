"""Here: python3 -I -B -S code/firstfactors.py | cmp - code/receipts/firstfactors.txt"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import lcm,gcd,prod,factorial
from itertools import product
from functools import lru_cache
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import params,fk,fac
def test_constants():
    # Work only with rationals: a>=10^20, 1/x^(1/3) < 1/a^10, b<.7.
    a=10**20
    assert a**10>3**20*factorial(20) and 2**10000>10**20
    assert 1+F(7,10)+F(7,10)**2/2+F(7,10)**3/6>2
    assert (1+F(10,a))*(1-F(7,10)/a)**2>1+F(2,a)
    assert F(10**12)*20<sum(F(40**j,factorial(j)) for j in range(90))
    # e<2.72, 2 e^24 / 10^12 <.06.
    assert sum(F(1,factorial(j)) for j in range(10))+F(2,factorial(10))<F('2.72')
    assert 2*F('2.72')**24<F('0.06')*10**12
    # Local coefficients at maximal exponent j for a tuple of length four.
    # Sum ((j+1)^4-j^4) z^(j-1) with the rational generating function for j^4.
    z=F(1,2)
    S4=z*(1+11*z+11*z*z+z**3)/(1-z)**5
    assert ((1/z-1)*S4-1)/z==298
    for j in range(1,10):
        assert sum(max(xs)==j for xs in product(range(j+1),repeat=4))==(j+1)**4-j**4
    assert F(4*2,64)+F(800,4096)<1
    assert (1+F(2,a-F('.7')))/(1-F('.7')/a)<1+F(4,a)
    assert 12+F('.7')*(160+1)<130
    print('support line, local multiplicities, prime weights, exponent gaps PASS')
def true_tests():
    atoms=checks=strict=mixed=0
    @lru_cache(None)
    def one(p,c,k):
        _,q,h,g,n,D,m,l,r=params(p)
        L=D//r
        z=0 if k==0 else (pow(3,c//2,p)+pow(5,c%2,p))%p
        a=[pow(3,2*i+c//2,p) for i in range(D)]
        b=[pow(5,2*i+c%2,p) for i in range(D)]
        t=[0]*(r*r)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                if (x+y-z)%p==0:t[(i%r)*r+j%r]+=1
        w=F(1) if not z else F(D,max(h,g))
        return r,L,w,t
    @lru_cache(None)
    def pair(p,c,k,t,h):
        r,L,v,x=one(p,c,k)
        s,Q,u,y=one(t,c,h)
        R=lcm(r,s)
        z=[x[(i%r)*r+j%r]*y[(i%s)*s+j%s] for i in range(R) for j in range(R)]
        den=(L*Q*R)**2
        assert F(sum(z),den)<=v*u/(L*Q*R)
        return R,v*u/(L*Q),z,den
    @lru_cache(None)
    def marginal(key,g):
        R,_,t,_=pair(*key)
        v=[0]*(g*g)
        for i,x in enumerate(t):v[(i//R%g)*g+i%g]+=x
        return v
    for q,c in product((5,7,11,13),range(4)):
        ps=[p for p in fk.inert_primes(7,501) if params(p)[1]==q]
        keys=[(p,c,k,t,h) for p in ps for t in ps for k,h in product((0,1),repeat=2)]
        atoms+=len(keys)
        # Independent Haar future for the two pairs. The overlap uses only the
        # gcd of the two retained past moduli, even when the four labels repeat.
        for l in fk.primes_upto(q):
            if l==2:continue
            data={}
            for key in keys:
                R,v,t,den=pair(*key)
                P=prod(p**k for p,k in fac(R).items() if p<l)
                data[key]=(P,R//P,v,den)
            for ix,y in enumerate(keys):
                p,b,v,e=data[y]
                for z in keys[:ix+1]:
                    r,d,w,f=data[z];g=gcd(r,p)
                    num=g*g*sum(j*k for j,k in zip(marginal(y,g),marginal(z,g)))
                    rhs=v*w;lhs=num*lcm(r,p)*b*d*rhs.denominator
                    assert lhs<=rhs.numerator*e*f
                    strict+=int(lhs<rhs.numerator*e*f)
                    checks+=1;mixed+=int(g>1 and b*d>1)
    print('ordered pair averages, pairs of averages, strict, shared past + nonempty future',atoms,checks,strict,mixed)
def local():
    # Exact test of the two-copy majorization on squarefree low parts; the
    # rational tilt per prime may be arbitrary because the check is algebraic.
    primes=(3,5,7,11,13)
    small={3};U={5,7};V={11,13};k0=2;k=2;v=F(1,5)
    words=[frozenset(p for p,t in zip(primes,bits) if t) for bits in product((0,1),repeat=len(primes))]
    L={p:F(p+1,p) for p in primes}
    A={p:((1+L[p])**2-1)/p for p in primes}
    J={p:((1+L[p])**4-1)/p for p in primes}
    S=defaultdict(F)
    for a,b in product(words,repeat=2):
        flags=(a|b)-small
        if len(flags&U)>=k0:continue
        S[1+(len(flags)>k),a|b]+=prod((L[p] for x in (a,b) for p in x),start=F(1))
    trials=total=0;kinds=set()
    for which,l in product((1,2),sorted(U|V)):
        b={};h=k0 if l in U else k
        for (w,R),x in S.items():
            if w!=which:continue
            T=set(sorted(R-small)[:k])
            if l not in T:continue
            R0=frozenset(p for p in R if p<l)
            assert len(R0-small)<=h
            y=x*prod((F(1 if p in T else 2,p) for p in R if p>=l),start=F(1))
            b[R0]=b.get(R0,F())+y
        if not b:continue
        z=F()
        for R0,x in b.items():
            for S0,y in b.items():
                z+=x*y*prod((F(2,p) for p in R0|S0),start=F(1))
                total+=1
        rhs=A[l]**2/v**(2*h)
        for p in primes:
            if p in small:rhs*=1+2*J[p]
            elif p<l:rhs*=1+4*v*A[p]+2*v*v*J[p]
            elif p>l:rhs*=(1+2*A[p])**2
        assert z<=rhs;trials+=1;kinds.add(which)
    assert kinds=={1,2}
    print('two-copy products, nonempty factor tests',total,trials,'PASS')
if __name__=='__main__':
    test_constants();local();true_tests()

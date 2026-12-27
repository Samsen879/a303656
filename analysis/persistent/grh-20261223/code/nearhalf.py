"""From this directory: python3 -I -B -S code/nearhalf.py >.work/nearhalf.csv"""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
import fibrekit as fk

def unite(rs,vs):
    n=prod(rs)
    return sum(v*(n//r)*pow(n//r,-1,r) for r,v in zip(rs,vs,strict=True))%n

def prime_check(p):
    # Elementary converse to Fermat. Use the prime factors of p-1 only.
    d=fk.factorize(p-1)
    assert prod(q**w for q,w in d.items())==p-1
    for q in d:
        assert q>=2 and all(q%i for i in range(2,1+isqrt(q)))
        assert any(pow(b,p-1,p)==1 and gcd(pow(b,(p-1)//q,p)-1,p)==1
                   for b in range(2,1000))

used=set()
def positions(j,rs,sets):
    X=1<<j
    D=prod(rs)
    primes=tuple(fk.factorize(D))
    C=(X//(2*D)+1)|1
    for vs in product(*sets):
        t=unite(rs,vs)
        while True:
            assert D*C<X
            M=D*C
            p=2*M+1
            if C not in used and gcd(C,D)==1 and fk.is_inert(p):
                if pow(25,M//15,p)==pow(9,2*(M//15),p):
                    if all(pow(b,M//r,p)!=1 for b in (9,25) for r in primes):
                        h,g=fk.periods(p)
                        if min(h,g)>D:
                            break
            C+=2
        prime_check(p)
        used.add(C)
        assert X<p<=2*X and h%D==0 and g%D==0
        assert gcd(t,D)==1 and all(t%r==v for r,v in zip(rs,vs,strict=True))
        b=pow(3,C*pow(C,-1,2*D),p)
        c=pow(b,t+D*(t%2),p)
        assert pow(b,M,p)==pow(3,M,p)==p-1
        assert pow(c,M,p)==pow(5,M,p)==1
        assert pow(b,(p-1)//15,p)==pow(3,(p-1)//15,p)
        assert pow(c,(p-1)//15,p)==pow(5,(p-1)//15,p)
        assert fk.order(b*b%p,p)==fk.order(c*c%p,p)==D
        assert pow(b,2*t,p)==c*c%p
        for y in (0,1,D-1):
            x=(2*t*y-1)*pow(2,-1,D)%D
            for u in (x,(x+1)%D):
                assert ((pow(b,2*u+1,p)+pow(c,2*y,p))%p==0)==(u==x)
        print(j,p,C,D,t,b,c,h,g,sep=',')
        C+=2

def local(r,S):
    return {(v*Z%r,Z) for v in S for Z in range(r)}

def test():
    # Boundary checks for the inequalities used with s=2^a (no X-sized integers).
    a=2**20
    assert 2**39<15**10<2**40 and 3**25<2**40<3**26 and 3**20<2**35
    assert 10**8*a*a<1<<a and 7000*a<=1<<a
    assert 69**2002*(1<<(2*a))>2*100**2002
    assert 99991**3500<1<<60000
    es=(7,11)
    qs=(13,17,19,23,29,31,37)
    early=[range(1,(r+1)//2) for r in es]
    later=[range((r+1)//2,r) for r in es]
    print("j,p,C,D,t,b,c,h,g")
    base=F(len(local(15,[2])),15**2)
    assert base==F(1,15)
    G=H=reference=base
    first=last=0
    for r,A,B in zip(es,early,later,strict=True):
        positions(27,[15,r],[[2],A])
        bad=local(r,A)
        good=local(r,B)-bad
        alpha=F(len(bad),r*r)
        assert alpha==F(2+(r-1)**2,2*r*r)<F(1,2)
        assert F(len(good),r*r-len(bad))==F(r-1,r+3)
        d=F(1,4)
        assert d<alpha
        first+=base*alpha**2/(4*d*(1-d))
        reference*=F(len(good),r*r-len(bad))
        rho=(alpha-d)/(alpha*(1-d))
        def density(x):
            return rho if x in bad else 1/(1-d)
        L=local(r,B)
        assert (L&bad)=={(0,0)}
        assert sum(density((u,v)) for u in range(r) for v in range(r))==r*r
        G*=sum(map(density,good))/(r*r)
        H*=sum(map(density,L))/(r*r)
    for q in qs:
        S=range(1,q)
        positions(37,[15,*es,q],[[2],*later,S])
        alpha=F(len(local(q,S)),q*q)
        assert alpha==F(1+(q-1)**2,q*q)
        d=F(1,4) if q<=31 else F(1,2)
        last+=H*alpha**2/(4*d*(1-d))
    assert len(used)==sum(map(len,early))+prod(map(len,later))*sum(q-1 for q in qs)
    assert reference==F(1,35) and G<H<reference and last>F(1,25)
    print("locations",len(used),"G",G,"H",H,"first",first,"last",last,float(last),"total",first+last,
          "decimal",float(first+last),file=sys.stderr)

if __name__=='__main__':
    test()

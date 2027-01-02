"""Here: python3 -I -B -S code/shiftweights.py | cmp - code/receipts/shiftweights.txt"""
from pathlib import Path
from math import prod,lcm,gcd
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import fk,divisors,fac,phi,diff
from moments import logbounds
def compare():
    b=42
    n=2**b
    assert F(3,2)*(1+F(b,2)*logbounds(2)[1])<b
    assert (1+F(1,b))**3<2
    assert (2*b+1)*5*(1<<18)*b*b*2<n
    assert (1<<23)*b**3<n
    assert 8*2**14<2**18-2
    assert 15*2**18<2**22
    assert 90*2**18<2**25
    assert F(5,4)**8<8 and 5*65<512
    assert (1<<16)*b*2<n and 2**12<n
    assert 6**2<n and 5*6<n
    assert 3*2**18<2**22
    print('bounds PASS')
def layers():
    mcount=0;rect=0;cnt=0
    for m in range(3,801,2):
        f=fac(m);D=divisors(m)
        Psi=F(m,phi(m))
        sm=0;zsum=F(0)
        for a in D:
            for b in D:
                z=gcd(a,b)
                g=sum(u*v for u,i in diff(a) for v,j in diff(b))
                assert F(g,phi(lcm(a,b)))==phi(z)*prod(F(p+1,p-1) for x in (a,b) for p in fac(x))
                sm+=z;zsum+=F(g,phi(lcm(a,b)))
                rect+=1
        assert sm==prod(sum((2*j+1)*p**(e-j) for j in range(e+1)) for p,e in f.items())
        assert sm<=m*Psi**3 and zsum<=m*Psi**7
        assert phi(m)*zsum<=m*m*Psi**6
        mcount+=1
        cnt+=len(D)**2
    assert cnt==rect
    print("moduli rectangles",mcount,rect)
def split():
    rows=0;kept=0;true=0;tp=0;sq=0
    primes=set(fk.primes_upto(3000))
    for n in range(7,3002,4):
        if gcd(*fac(n).values())!=1:continue
        m=n//2
        a={};d=divisors(m)
        for u in d:
            for v in d:
                a[u,v]=int(n in primes and pow(9,(n-1)//u,n)==pow(25,(n-1)//v,n)==1)
                rows+=1
                if n in primes:
                    tp+=1
                    sq+=int(pow(9,(n*n-1)//u,n)==pow(25,(n*n-1)//v,n)==1)
                    assert a[u,v]==int(pow(9,(n*n-1)//u,n)==pow(25,(n*n-1)//v,n)==1)
        val={(x,y):sum(k*l*a[m//ix,m//iy] for ix,k in diff(m//x) for iy,l in diff(m//y)) for x in d for y in d}
        assert min(val.values())>=0 and sum(val.values())==int(n in primes)
        if n in primes:
            h,g=fk.periods(n)
            assert val[m//h,m//g]==1
            true+=1
        kept+=1
    assert sq==sum(int(pow(9,(p-1)//u,p)==pow(25,(p-1)//v,p)==1)
         for p in primes if p>=7 and p%4==3 for u in divisors(p//2) for v in divisors(p//2))
    print('candidates primes cells prime-cells active squares',kept,true,rows,tp,sq)
if __name__=='__main__':
    compare();layers();split()
    print("PASS")

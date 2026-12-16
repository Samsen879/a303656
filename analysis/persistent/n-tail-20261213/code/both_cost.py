#!/usr/bin/env python3
"""Here: python3 -I -B -S code/both_cost.py"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,prod
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac,inflation
from rms_window import log

def dyadic(x):
    j=x.numerator.bit_length()-x.denominator.bit_length()
    return F(2)**(j-1) if F(2)**j>x else F(2)**j

def identities():
    st=Counter()
    for p in fk.inert_primes(5,250):
        h,g=fk.periods(p);H=max(h,g);f=min(h,g)
        u=gcd(h,g);D=lcm(h,g)
        M=(p-1)//2;m=2*M//H;r=2*M//f
        Q=2*M//D;J=M//u
        assert Q==gcd(m,r) and 2*J==lcm(m,r)
        assert inflation(J)<=inflation(M)
        assert 2*J*H*f==D*(2*M)
        for c in fk.CLASSES:
            freq=Counter((3**c[0]*pow(9,x,p)+5**c[1]*pow(25,y,p))%p for x in range(h) for y in range(g))
            for z,E in freq.items():
                if not z:continue
                W=F(M*E,H*f);rho=dyadic(F(E,f))
                R=F(Q*E**4,4*M*M)
                assert 2*J*R==F(E**4,H*f)
                assert R==16*Q*W**4*F((H*f)**4,(p-1)**6)
                X,Y,L=dyadic(F(H)),dyadic(F(f)),dyadic(F(m))
                assert rho*m>=W and L*rho/2<=W<2*L*rho
                assert 2*J*R<256*Y**3*rho**4/X
                st['nonzero targets']+=1
                st['u>1 and J>1']+=u>1 and J>1
    print(st)
    for z in range(1,2049,2):
        pairs=[(m,r) for m in divisors(z) for r in divisors(z) if lcm(m,r)==z]
        seen={(gcd(m,r),m//gcd(m,r),r//gcd(m,r)) for m,r in pairs}
        assert len(seen)==len(pairs)<=prod((a+2)*(a+1)//2 for a in fac(z).values())
        assert all(a*b*c==z for a,b,c in seen)
    print('lcm groups',1024)
def constants():
    b=10**8-4
    assert log(256*10**30)<76
    assert 4*log(10)+5*b<6*b
    assert 15*F(1,b)<F('.000001')
    assert F(b,2)*log(2)+log(6*(b+13))<(b-log(b))/2
    assert F(99,100)*F('.00009')>F('.00008')
    assert 4*F(99,100)>3
    assert (b+2)-34*log(b+3)>log(10**9)
if __name__=='__main__':
    assert __debug__
    constants();identities()

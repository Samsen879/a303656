"""Here: python3 -I -B -S code/sphere.py | cmp - code/receipts/sphere.txt"""
from fractions import Fraction as F
from math import comb,factorial as fact,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors,fac,logbounds,expbounds

def constants():
    assert F(2,3)+F(4,5*42)<F('.69')
    assert expbounds(F('.69'))[1]+F(2,2**82)<2
    assert (4*5*191)**2<2**21*8
    assert prod(fk.primes_upto(37)[1:])==3710369067405>2**41
    assert 12*5**3 < 48**2
    assert 2*(32*5)**2<=(26*9)**2
    assert 52*42**3+2<42**9
    assert F(1,4)+F(1,84)==F(11,42)
    assert (1-F(11,42)**2)*(1+F(43,4)**2)>F(52,5)**2
    assert F(4*69,100)*F(104,15)/(1-expbounds(-F(10))[1])<20
    assert expbounds(F(44,210))[1]*F(20,43)**4<F('.06')
    assert F(104,15)-F(2,3)==F(94,15) and expbounds(F(94,15))[0]>512
    assert max(fact(j)*F(8,3*j)**j for j in range(1,33))<16
    assert F(33,32)**32>F(8,3)
    assert 5*121*2**28<2**38
    assert 2**38*42**12*2**128 < 2**231
    assert F(43,42)**24<8
    print('SPHERE local constants, T=11b, b>=42 PASS')

def moments():
    # expansion of a zonal spherical moment by independent angular integration
    checks=0
    for i in range(33):
        for j in range(33):
            z=F(1,2*j+1)
            for a in range(1,i+1):
                z*=F(2*a,2*a+2*j+1)
            ang=F(comb(2*i,i),4**i)
            assert z*ang*fact(2*i+2*j+1)==comb(i+j,i)*fact(2*i)*fact(2*j)
            checks+=1
    print('sphere moments',checks,'PASS')
    # Reconstruct the minimizing polynomials and test every power integral
    checks=0
    for r in (0,2):
        for k in range(65):
            c=F((-1)**k,comb(k+r+1,k))
            coeff=[c*F((-1)**(k-j)*fact(j+r+k+1),fact(j+r+1)*fact(j)*fact(k-j))
                   for j in range(k+1)]
            assert coeff[0]==1
            for i in range(k+1):
                v=sum(a/(r+j+i+1) for j,a in enumerate(coeff))
                assert v==(F(1,r+1)/comb(k+r+1,k)**2 if i==0 else 0)
                checks+=1
    print('orthogonality and minimum',checks,'PASS')

def root_examples():
    # Reverse enumeration.  Force a prime power in the support at test size.
    cases=set()
    for p in fk.primes_upto(67)[1:]:
        t=p
        while t<=2**44:
            if t>2**40:
                for H in divisors(t-1):
                    if not H%2:continue
                    M=p*H
                    while (N:=2*M+1)<=2**44 and N<2*t:
                        if 2**41<N and t<2*N:
                            cases.add((N,t))
                        M*=p
            t*=p
    found=set()
    mx=0
    for N in sorted({n for n,_ in cases}):
        b=N.bit_length()
        M=N//2
        roots={N+M}
        for p,e in fac(M).items():
            A=p**e
            u=p
            while u<2*N:
                if 2*u>N and (u-1)%(M//A)==0:
                    assert N!=u and F(abs(u-N),max(u,N))*F('4.01')*A>1
                    roots.add(u)
                    found.add((N,u))
                u*=p
        mx=max(mx,len(roots))
        assert 3*(2*len(roots)+2)<=2*b
        H=F(1)
        for r in roots:
            l,u=logbounds(F(r,N),12)
            assert l>0 or u<0
            H*=1+1/min(abs(l),abs(u))
        assert H**2<2**21*N**3
    assert cases<=found and cases
    w,n,t=min((F(abs(t-n),n),n,t) for n,t in cases)
    print('root pairs, distinct candidates, max degree, closest N k',len(cases),
          len(set(n for n,_ in cases)),mx,n,t,w)
    print('PASS')
if __name__=='__main__':
    constants()
    moments()
    root_examples()

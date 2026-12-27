#!/usr/bin/env python3
"""Here: python3 -I -B -S code/reciprocal_check.py .work/reciprocal code/receipts/reciprocal.txt"""
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil
from pathlib import Path
from struct import pack
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,Cell,divisors
from direct import cut


def phi(D):return prod((p-1)*p**(e-1) for p,e in fac(D).items())


def geometric():
    for k in (1,2,7,16,32,54):
        n=sum(6*k<=2*i+3*j<=18*k for i in range(6*k+1) for j in range(4*k+1))
        assert n==18*k*k+6*k+1
    for h in range(1,81):
        for x in range(h+1):
            for y in range(h+1):
                area=x*y-max(x+y-h,0)**2
                assert area>=0 and 3*area<=h*h
    print('area, lattice passed')


def signed():
    ct=0
    for p in fk.inert_primes(7,320):
        c=Cell(*fk.periods(p));D=c.D
        sig=tuple(1 if pow(a,(p-1)//2,p)==1 else -1 for a in (3,5))
        w=next(u for u in range(1,p) if pow(u,D,p)==1 and all(pow(u,D//l,p)!=1 for l in fac(D)))
        J=[next(j for j in range(D) if pow(w,j,p)==s*a%p) for s,a in zip(sig,(3,5))]
        assert gcd(D,*J)==1
        for a in (-7,-3,-1,1,3,7):
            assert tuple(s*pow(w,a*j,p)%p for s,j in zip(sig,J))==(pow(3,a,p),pow(5,a,p))
        for m in range(1,6):
            assert pow(w,D,p**m)==1
            w=pow(w,p,p**(m+1))
        # For the lifted root, Ramanujan sums over the primitive exponents.
        for j in range(D):
            c=sum(e*(-1)**len(fac(D//e)) for e in divisors(gcd(j,D)) if all(v==1 for v in fac(D//e).values()))
            assert abs(c)<=phi(D)
            u=sum(pow(w,j*k,p**4) for k in range(D) if gcd(D,k)==1)
            assert (u-c)%p**4==0
            ct+=1
    print('Ramanujan checks',ct)


def sample(exe):
    for x in (2000000000,3000000000,3999960000):
        rows=[]
        for p in range(x+3,x+40000,4):
            if not fk.is_prime(p):continue
            c=Cell(*fk.periods(p))
            if c.D>300001 and p>cut(c.ell,fac(c.D)[c.ell]):
                full=max(l**e for l,e in fac(p-1).items())
                rows.append((p,c.ell,c.h,c.g,c.D,phi(c.D),full))
        with TemporaryDirectory(dir='.work') as wd:
            f=Path(wd)/'recs.bin'
            f.write_bytes(b''.join(pack('<IIII',*r[:4]) for r in rows))
            tab=check_output([exe,str(f),'16344','26682910'],text=True).splitlines()
        assert len(tab)==56
        for j,line in enumerate(tab):
            w,i=divmod(j,14);s=7500000000+i*500000000
            r=[((p.bit_length()-1),D if w==0 else t) for p,q,h,g,D,t,L in rows
               if (w<2 or L<=16344) and (w<3 or max(h,g)>26682910)]
            vals=[(a,b,s*a//b) for a,b in r]
            assert vals
            E=[b*m*(m+1)//2 for a,b,m in vals]
            expect=[w,s,len(vals),min(v[2] for v in vals),max(v[2] for v in vals),sum(a for a,b in r),
                    sum((a*a<<64)//b for a,b in r),sum(m*a for a,b,m in vals),sum(E),
                    sum(e*(110+36*v[2]) for e,v in zip(E,vals))]
            assert list(map(int,line.split()))==expect
        print('sample',x,len(rows),'ok')


def summary(path):
    W=3*10**11
    k=W//48;assert k*48==W
    N=18*k*k+6*k+1
    assert N<2**72 and 10*k<2**36 and 3**5<2**8 and 5**5<2**12
    B=10**9
    h=3*W//10+B+72+36*200
    assert h<=91000100000
    got=[]
    for line in Path(path).read_text().splitlines():
        j,s,n,m,M,L,S,A,E,J=map(int,line.split())
        if s!=[12000000000,9500000000,10500000000,10500000000][j]:continue
        assert n==[10927673,10927673,9185292,9179499][j]
        f=F(B*(N-E)-J,(B+2)*N)
        u=ceil(F(A-91000100000,L))
        print(j,n,s,'ratio',float(f),'order',u,'min',m,'energy',S/2**64)
        assert u<=min(m,200) and (u-1)*L+91000100000<A
        assert f>F([32,104,63,82][j],1000)
        got.append(u)
    assert got==[66,123,121,112]


if __name__=='__main__':
    geometric();signed();sample(sys.argv[1]);summary(sys.argv[2])

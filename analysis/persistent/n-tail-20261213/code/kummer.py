#!/usr/bin/env python3
"""Replay: python3 -I -B -S code/kummer.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod,isqrt
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
from decimal import Decimal,localcontext
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac
from field_checks import determinant,rank
from zerosets import period

def phi(v):
    return prod((q-1)*q**(a-1) for q,a in fac(v).items())

def mu(v):
    w=fac(v)
    return 0 if any(t>1 for t in w.values()) else (-1)**len(w)

def endpoints():
    assert F(4,15)*F(8,15)*F(15,8)==F(4,15)
    assert F(4,15)*(F(99,100))>F(1,5)
    # The geometric estimates use logarithms, with log d <= d and d! <= d^d.
    for d in (100,120,360,10**4,10**8):
        assert 4*d*d<d**4
        assert (d**5+2)*(d*d+2)<d**8
        assert d**8+12*d<d**9 and d*(d**9+d)<d**11
        assert 4*d*d+d*(d**5+2*d)<d**8
        assert d**8+d*d<d**9
        assert 2*d*d**9+4*d*d<d**12
        assert d**12+d**11+d**8+100*d*d<d**15
        for m in range(2,12):
            mat=[[1]+[2*int(i==j)-2*int(i==m-1) for j in range(m-1)] for i in range(m)]
            assert abs(determinant(mat))==m*2**(m-1)
    for Q in (10000,11011,90000):
        assert 90*Q>=9*Q
        assert 31*Q+6*(Q+1)-90*(Q+1)<-10*Q
    for k in (10**4,10**5,10**6):
        Q=k**4
        assert 5+2*k+(1000*k+1)*24*k<Q
        # Avoid huge integers: powers below refer to k, never to Q.
        assert (8*Q**27*128*(1+24*k)**8).bit_length()<9*k
        assert F(4*k**104,k**120)<F(1,k**6)
        assert 2*k**52*(F(10,k**120)+F(1,k**1000))<F(1,k**3)
    print("geometric and analytic endpoints OK")

def theta_check():
    # Diagnostic only. The two-dimensional lattice and its 3-sublattice
    # model the two periodic Gaussian Fourier sums for Z[i], excluding 3.
    with localcontext() as ctx:
        ctx.prec=60
        pi=Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
        def g(a):
            q=(-pi*a).exp()
            return 1+2*sum(q**(j*j) for j in range(1,241))
        def grid(t,u):return g(t*u)*g(t/u)
        num=0
        for h in (1,2,3,7,11):
            for t in (Decimal(1)/16,Decimal(1)/3,Decimal(1),Decimal(3)):
                x=grid(t,h)-grid(t*9,h)
                z=(grid(1/t,h)-grid(1/(9*t),h)/9)/t
                assert abs(x-z)<Decimal("1e-48")
                num+=1
        print("Gaussian comparisons (diagnostic)",num)

def frobenius():
    # Monomials in zeta_30 and t^15=gamma and v^b=3.
    cycl=(1,1,0,-1,-1,-1,0,1)
    z=[[1]+[0]*7]
    for _ in range(30):
        x=z[-1];z.append([t-x[-1]*a for t,a in zip([0]+x[:-1],cycl)])
    assert z[30]==z[0] and all(z[j]!=z[0] for j in range(1,30))
    tot=0
    for a in (1,2,7):
        D=15;w=5*3**(D-a)
        for b,p,e in product((1,3),(7,19,31,61,151,181),(1,2,5,15)):
            f=period(p,lcm(30,15*fk.order(w%p,p),b*fk.order(3,p)))
            n=8*15*b;v=p**e
            assert n%f==0
            mat=[]
            for i,j,l in product(range(b),range(15),range(8)):
                c=pow(3,i*v//b,p)*pow(w,j*v//15,p)%p
                x=(i*v%b*15+j*v%15)*8
                row=[0]*n
                row[x:x+8]=[h*c%p for h in z[l*v%30]]
                row[len(mat)]-=1
                mat.append(row)
            assert n-rank(mat,p)==n*gcd(e,f)//f
            tot+=1
    print("actual Kummer Frobenius matrices",tot)

def sieve():
    cases=correct=split=0
    for D in (15,45,75,135):
        for t in (1,7,13,7*11):
            lhs=sum(F(mu(b)*mu(c),b*D*phi(2*D*t*c)) for b in divisors(15) for c in divisors(30))
            assert lhs==F(4,15*D*D*phi(t))
        for m in range(1,1000):
            p=1+2*D*m
            if not fk.is_prime(p):continue
            for a in range(1,D):
                if gcd(a,D)!=1:continue
                w=5*3**(D-a)
                if pow(w,(p-1)//D,p)!=1:continue
                cases+=1
                assert pow(25,m,p)==pow(9,m*a,p)
                result=0
                for b in divisors(15):
                    for j in divisors(30*7*11*13):
                        M=2*D*j
                        if (p-1)%M:continue
                        if pow(3,(p-1)//b,p)!=1:continue
                        result+=mu(b)*mu(j)
                        split+=1
                want=int(gcd(m,30*7*11*13)==1 and fk.order(pow(9,m,p),p)==D)
                assert want==result
                if result:
                    assert p%4==3 and fk.order(pow(25,m,p),p)==D
                    correct+=1
    print('sieve',cases,split,correct)
    assert correct>0

def assigned():
    used=set();verified=0
    for D in (135,225,375,405):
        n=isqrt(D)
        w=max(1,int(D**.1))
        cand=[i for i in range(1,10*n+1) if gcd(D,i)==1 and
             not any((u or v) and (u+i*v)%D==0 for u,v in product(range(-w,w+1),repeat=2))]
        need=set(cand[:n]);assert len(need)==n
        for m in range(10001,4000000,2):
            if m in used or not fk.is_prime(m):continue
            p=2*D*m+1
            if p<=10**7 or not fk.is_prime(p):continue
            x=pow(9,m,p);y=pow(25,m,p)
            if any(pow(x,D//l,p)==1 for l in fac(D)):continue
            a=next((a for a in need if pow(x,a,p)==y),None)
            if a is None:continue
            h,g=fk.periods(p)
            if h!=g or g!=m*D:continue
            assert h*h>p and all(pow(t,h,p)==1 and
                  all(gcd(pow(t,h//l,p)-1,p)==1 for l in fac(h)) for t in (9,25))
            assert all(m%d for d in range(2,isqrt(m)+1))
            assert pow(5*3**(D-a),(p-1)//D,p)==1
            assert all(pow(3,(p-1)//t,p)!=1 for t in (3,5))
            for e in divisors(D):
                assert pow(9,a*m*(D//e),p)==pow(25,m*(D//e),p)
                verified+=1
            need.remove(a);used.add(m)
            if not need:break
        assert not need
        print("assigned",D,n,"largest search m",m)
    print("directions",len(used),verified)
if __name__=='__main__':
    assert __debug__
    setrlimit(RLIMIT_AS,(160<<20,160<<20))
    endpoints()
    theta_check()
    frobenius()
    sieve()
    assigned()

"""Here after bash code/profile.sh 128: python3 -I -B -S code/price.py"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import csv
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,fk,divisors,tau,logbounds
from long import ehi
from energy import inflation,multiplier,strip

@lru_cache(None)
def J(d):return prod(F(p,p-1) for p in fac(d))

@lru_cache(None)
def coef(d):
    return prod((F(p)-inflation(p) if e==1 else (p-1)*p**(e-1))/inflation(p)
                for p,e in fac(d).items())

def bt():
    assert logbounds(8)[1]+F(1,2)<sum(F(1,i) for i in range(1,8))
    assert 7*(ehi(-2)+ehi(-4)/4+ehi(-6)/2)<1
    assert 4*ehi(1)*23<6*42
    assert logbounds(2)[1]<F(7,10)
    assert logbounds(2)[0]*35>24
    cnt=0
    primes=set(fk.primes_upto(2200000))
    for a in range(1,54,2):
        first=second=0
        for n in range(1,20000,2):
            if 2*a*n+1 in primes:
                first+=1;second+=inflation(n)
                assert first*(10+7*n.bit_length())<=40*J(a)*n
                assert second<=6*J(a)*n
                cnt+=1
    print('BT and weighted BT',cnt)
    for d in range(1,20001,2):
        assert sum(coef(t) for t in divisors(d))==F(d)/inflation(d)
        assert 0<=coef(d)*inflation(d)*J(d)<=d
    print('local coefficients 10000 PASS')

def test():
    tab=defaultdict(list);num=0;examples=0
    with open('.work/endpoints.csv') as f:
        for row in csv.reader(f):
            p,q,h,g=map(int,row)
            M=p//2
            if M<(1<<35):continue
            D=lcm(h,g);r=strip(D,q)
            assert M%(q*r)==0
            tab[q].append((M,r));num+=1
    off=0
    for q,rows in tab.items():
        for m,r in rows:
            # L_q <= 0.7 max(35, bit length of q). Here Y=2^35.
            L=F(7,10)*max(35,q.bit_length())
            x=sum(inflation(t)*gcd(r,t)/inflation(gcd(r,t))/(n*24**2) for n,t in rows)
            assert 4*(q-1)*L*x<=25*tau(r)
            off+=len(rows)-1
    assert off>0
    print('Schur rows',num,'off diagonal terms',off)
    # The row proof uses fractions rather than a hard partition of labels.
    for a in range(1,31):
        for b in range(1,31):
            r=F(a,b);s=min(1,1/r)
            price=2*(1-s)+s*s*r
            assert price==(r if r<=1 else 2-1/r)
            for j in range(41):
                h=F(j,40)
                assert 2*(1-h)+h*h*r>=price
                examples+=1
    print('fractional prices',examples)

def haar():
    # Conditional projection averages computed by listing actual solutions.
    count=0
    for p in fk.inert_primes(7,180):
        h,g=fk.periods(p);M=p//2;C=M//lcm(h,g)
        A,B=sorted((M//h,M//g))
        q=fk.top_prime(p);r=strip(lcm(h,g),q)
        for c,b in product(range(2),repeat=2):
            S=[pow(3,2*i+c,p) for i in range(h)]
            T=[pow(5,2*i+b,p) for i in range(g)]
            for d in divisors(r):
                a=gcd(h,d);l=gcd(g,d);x=h//a;y=g//l
                N=defaultdict(int);tot=[0]*p
                for i,s in enumerate(S):
                    for j,t in enumerate(T):
                        z=(s+t)%p
                        tot[z]+=1;N[i%a,j%l,z]+=1
                for (i,j,z),val in N.items():
                    w=F(tot[z]*M,h*g);u=F(val*M,x*y*d)
                    if z==0:assert w<=C and u<=C
                    else:
                        assert w<=A and u<=A
                        assert (w-2)**3<=F(18**3*(A*B)**2,M)
                        assert (u-2)**3<=18**3*A*B*C
                    count+=1
    print('nonempty projections all parities',count)
if __name__=='__main__':bt();test();haar()

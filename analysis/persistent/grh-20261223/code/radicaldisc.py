"""In grh-20261223: python3 -I -B -S code/radicaldisc.py | cmp - code/receipts/radicaldisc.txt"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
from fibrekit import primes_upto


def determinant(rows):
    # Bareiss, signed determinant not needed.
    A=[v[:] for v in rows]
    n=len(A)
    d=1
    for k in range(n-1):
        j=next(j for j in range(k,n) if A[j][k])
        A[k],A[j]=A[j],A[k]
        for i in range(k+1,n):
            for h in range(k+1,n):
                u=A[i][h]*A[k][k]-A[i][k]*A[k][h]
                A[i][h],r=divmod(u,d)
                assert r==0
        d=A[k][k]
    return abs(A[-1][-1])


def cyclo():
    cases=0
    for l in primes_upto(101)[1:]:
        n=l
        while n<=130:
            d=n-n//l
            def tr(u):
                return (n if u%n==0 else 0)-(n//l if u%(n//l)==0 else 0)
            gram=[[tr(i+j) for i in range(d)] for j in range(d)]
            assert determinant(gram)*l**(n//l)==n**d
            n*=l
            cases+=1
    print("cyclotomic integral trace determinants",cases)


def euler():
    # Number of roots in F_(p^k), using the cyclic group.
    count=unbalanced=zero=toy=0
    for p in primes_upto(1024)[1:]:
        for l in (3,5,7,11,13):
            for g in (3,5):
                if p in (l,g):
                    continue
                for k in range(1,13):
                    Q=p**k
                    def roots(n):
                        d=gcd(Q-1,n)
                        r=d if pow(g,(Q-1)//d,p)==1 else 0
                        if Q==p and p<=113:
                            assert r==sum(pow(t,n,p)==g%p for t in range(1,p))
                        return r
                    for j in range(1,5):
                        n=l**j
                        d=n-n//l
                        a=2*(Q%4==1)
                        x,y=roots(n//l),roots(n)
                        if Q==p and p<=113:
                            toy+=2
                        if Q%n!=1:
                            assert x==y
                        ej=a*y*d*(Q%n==1)
                        bj=a*x*d*(Q%n==1)
                        assert ej+d*a*x==bj+d*a*y
                        count+=1
                        unbalanced+=ej!=bj
                        zero+=ej==0
    print("good Euler coefficients total unequal-full zero-full and prime-field counts",count,unbalanced,zero,toy)


def projections():
    pairs=coeff=0
    for l,A in ((7,1),(11,1),(13,1),(17,1),(7,2)):
        n=l**A
        # Each coefficient of z_{0}z_i in Q(zeta_n)[Y]/(Y^n-1),
        # scaled by n^2. Reduce the zeta part by Phi_n.
        for i in range(n):
            for h in range(n):
                w=[0]*n
                for v in range(n):
                    u=(h-v)%n
                    assert (u+v)%n==h
                    w[-i*v%n]+=1
                w[0]-=n*(i==0)
                assert w[:n-n//l]==w[n//l:]
                coeff+=1
        for b in range(1,A+1):
            N=l**b
            blocks=[{(j-k*(n//N))%n for j in range(n//N)} for k in range(N)]
            assert set.union(*blocks)==set(range(n))
            for i,j in product(range(N),repeat=2):
                # Trace of the two translates, with y_i*y_j reduced first.
                tr=[0]*n
                for k in range(N):
                    for t in blocks[(i+k)%N]&blocks[(j+k)%N]:
                        tr[t]+=1
                assert all(v==(i==j) for v in tr)
                pairs+=1
    print('idempotent coefficients and grouped trace pairs',coeff,pairs)


def exponents():
    count=0
    for l in primes_upto(257)[1:]:
        D=l-1
        f=F()
        for t in range(1,25):
            f=(f+1-F(t==1,D))/l
            assert f==F(l**t-2,l**t*D)
            assert f+F(1,D)==F(2,D)*(1-F(1,l**t))
            for a,b in product(range(t+1),repeat=2):
                u=(2-F(1,l**a)-F(1,l**b) if l<7 else 1-F(1,l**max(a,b)))
                v=F(2*u-1,D)
                assert 2*u/D<=a+b
                if a==b and a:
                    assert v<=F(a,6)+(F(3,2) if l==3 else F(3,4) if l==5 else 0)
                count+=1
    print("one- and two-radical exponent triples",count)
    for l in (3,5,7,11,97):
        for t in (1,2,8):
            u=1-F(1,l**t)
            print(l,t,'t+a+b',3*t,'bound',t+F(2*u*(1+(l<7))-1,l-1))


if __name__=='__main__':
    cyclo()
    euler()
    projections()
    exponents()

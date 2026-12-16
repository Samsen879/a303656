# python3 -I -B code/weighted_contacts.py
"""Confluent determinants, local Sylvester orders, and weighted fraction tests."""
from itertools import combinations, product
from math import gcd,comb,prod,isqrt
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import sys
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fractional_packets import det,fac,tot,fk
X,Y=s.symbols('X Y')
C=Counter()

def confluent():
    for a in range(1,6):
        roots=[-2,0,-1,5,2][:a]
        for e in product(range(1,4),repeat=a):
            n=sum(e)
            V=[[comb(h,k)*r**(h-k) if h>=k else 0 for h in range(n)]
                for r,j in zip(roots,e) for k in range(j)]
            D=det(V)
            assert D==prod((roots[j]-roots[i])**(e[i]*e[j]) for i,j in combinations(range(a),2))
            assert D**2<=n**sum(x*x for x in e)*prod(max(1,abs(r))**(2*n*j) for r,j in zip(roots,e))
            C['determinants']+=1
            C['mixed multiplicities']+=int(len(set(e))>1)

def order(Q,x):
    z=s.Poly(Q.subs(Y,Y+x),Y)
    assert not z.is_zero
    return min(i for (i,),a in z.terms() if a)

def local():
    for k in (1,2,3,4):
        G=prod(X-i for i in range(k))
        for u,v in product((1,2,3), repeat=2):
            for c in (0,1):
                Q=G**u+Y**(u+1)*(X**(k*u+2) if c else 1)
                R=G**v-2*Y**v
                z=s.resultant(Q,R,X)
                assert order(z,0)>=k*u*v
                C['local products']+=1
                C['degree drops']+=c
    for t in (1,3,5):
        for j in range(1,6):
            if gcd(t,j)>1:continue
            x=9**j;y=25**j
            line=(y*y-y)*(X**t-x)-(x*x-x)*(Y**t-y)
            forms=[line.subs({X:X**r,Y:Y**r}) for r in (1,2,4)]
            # Z for P = line^u [2]line^v, including a repeated middle factor.
            disc=[s.discriminant(A,X)*s.Poly(A,X).LC()**2 for A in forms]
            R={(i,l):s.resultant(forms[i],forms[l],X) for i,l in combinations(range(3),2)}
            def value(A):
                B=s.Poly(A,Y)
                assert not B.is_zero and all(i%t==0 for (i,),a in B.terms())
                Z=sum(a*Y**(i//t) for (i,),a in B.terms())
                return order(Z,y)
            z=[value(v) for v in disc]
            w={i:value(v) for i,v in R.items()}
            for u,v in product(range(1,5),repeat=2):
                e=[u,u+v,v]
                V=sum(a*b*b for a,b in zip(z,e))+2*sum(w[i,l]*e[i]*e[l] for i,l in w)
                assert V>=2*t*u*u
                C['weighted contacts']+=1
                C['fractions']+=int(t>1)

def norm_derivatives():
    for p in fk.inert_primes(7,61):
        a,b=fk.periods(p)
        for t in (1,3,5,7,11):
            if gcd(a*b,t)>1:continue
            for j in (1,2,3):
                if gcd(j,t)>1:continue
                # P=((9^(aj)-1)(Y^(bt)-1)-(25^(bj)-1)(X^(at)-1))^l
                #        * (X^a-1)^r. It has order >= r+l at all prescribed roots.
                # Use both X and Y order-l Hasse derivatives on the t^2 conjugates.
                for r,l in product(range(1,5),range(1,4)):
                    for base,d,h in ((9,a,25**(b*j)-1),(25,b,9**(a*j)-1)):
                        num=pow(d*t*h,t*t*l)*pow(base,j*t*l*(d*t-1))*pow(9**(a*j)-1,r*t)
                        assert num and num%p**r==0
                        C['derivative norms']+=1
                        C['ramified norms']+=int(t%p==0)
    for i in (1,2,3,8,64,512):
        for j in (1,3,4,9):
            x=prod(range(1,j+1))
            assert comb(i+j,j)*x<= (i+j)**j
            C['derivative bound']+=1

def sieve():
    for d in (1,3,15,77,23*13*17*3):
        for M in (256,3**8,2**16,2**22,2**40):
            U=isqrt(isqrt(M));w=[(n,i+1,n+2) for i,n in enumerate((1,3,5,7,9,15,21,1001,11*13*17))]
            W=sum(m*q for n,m,q in w);W0=sum(q for n,m,q in w)
            total=kept=F()
            for t in range(1,U+1):
                if gcd(t,2*d)>1:continue
                wt=sum(m*q for n,m,q in w if gcd(t,n)==1)
                z=F(wt,W);v=z**4*tot(t)/t**2
                total+=v
                if M*z*z<16:continue
                kept+=v;J=M*z/t
                a=int(-(-J/2//1));b=int(J);s0=(b-a+1)//t
                assert s0>=J/(4*t)
                a0=F(wt,2*W0)
                assert sum(max(0,m-a0)*q for n,m,q in w if gcd(t,n)==1)>=wt/2
                if b-a<=2000:
                    assert sum(j*t*a0*a0 for j in range(a,b+1) if gcd(j,t)==1)>=M*M*v*F(W,W0)**2/32
                    C['weighted intervals']+=1
                C['retained t']+=1
            R=max(prod(F(p+1,p) for p in fac(2*d*prod(i[0] for i in table)))
                  for table in combinations(w,4))
            assert kept>=total/2 and total*2*R>=sum(F(1,t) for t in range(1,U+1))
            C['weighted sieves']+=1

if __name__=='__main__':
    confluent();local();norm_derivatives();sieve();print(C)

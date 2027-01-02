"""Here: python3 -I -B -S code/balance.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors,logbounds
from long import ehi

def constants():
    V=10**15
    lo,hi=logbounds(V+1)
    assert 34<lo<hi<35 and 10**7*hi<F(V,10**6) and 6600268+120*hi<V//80
    assert 84*logbounds(2)[1]+8250307+130*hi<10**7*lo/12
    assert F(8,3)*(ehi(-20)+54*ehi(-28))<F(1,10**7)
    assert F(13,4)-F(100,12)<-5
    # T>=10^12 P^12. Check after division by Q^-3/2, P,V>=1.
    assert 80*F(1,10**12)+80*F(2+90,10**12)<1
    # Decimal exponents expressed as multiples of 10^-6, t at its upper limit.
    for t in (0,1):
        for a in (200000-3*t,205000):
            assert 500000-2*a-t>=89000>2*t
            assert 7*89000>F(10**6+a,2)+t
            assert t+5*(F(a,2)+12*t)<F(10**6+a,2)-t
            assert 12*99000<10**6+a-4*t
            assert 5*a-10**6+10*t<6*5000
            assert 500000-2*a-25*t>89000
            assert 5000+F(a,2)+12*t<a<3*89000
            assert 5000+a+24*t<500000-a-t
            assert 2*(a-99000)+12*t<213000<3*89000
            assert 2*99000+89000>a+3*t and 99000+2*89000>a+3*t
            assert 2*99000+3*89000>2*(a+3*t)
            assert 213000-a-2*99000<-10*t
    print('Powers, endpoints and costs PASS')

def prime(k):
    # For each prime divisor, the witness has order divisible by 2^40.
    if not k%2:k+=1
    while True:
        l=k*(1<<40)+1
        assert l<2**80
        if pow(3,(l-1)//2,l)==l-1:return l
        k+=2

def test():
    Q=F(4001,4000)
    base=1<<21
    t=prime(base);l=prime(base+257)
    g=Counter();panel=0
    for i in range(1,13):
        for inA in (False,True):
            q=prime(base+115000+40000*i)
            assert t<l<q and q>=t*Q**200
            a=q if inA else prime(base+800+i*100)
            A=3*a*l; B=t**6
            X=B**2//A
            if not A**200<=X**41:continue
            assert X>2**400 and A**5*Q**15>X and q*q<A*Q**24 and B*B<Q*Q*A*X
            n=q if not inA else 1
            while n*3*A*B<X:n*=3
            if 2*n*A*B<=X:n*=F(5,3)
            n=int(n)
            M=n*A*B
            assert X//2<M<X and gcd(A,B)==1
            panel+=1
            for i0 in (1,3):
                for i1 in (1,a):
                    for i2 in (1,l):
                        for j in range(7):
                            aa=i0*i1*i2;bb=t**j;e=aa*bb
                            assert e<A*Q or (e*A*Q)**2>X
                            if e%q==0:continue
                            v=n if inA else n//q
                            d=v*e
                            assert M%(d*q)==0 and d%q and gcd(n,d)==v and (A*B)%e==0
                            if A*A*Q**12<=e*q*q:
                                g['trivial']+=1
                                continue
                            b=e*(q if inA else 1)
                            z=1; k=0
                            while q*q*b*b*e<A*A*Q**6:
                                z*=t;b*=t;k+=1
                                assert k<=(1 if inA else 2)
                            assert (A*B)%b==0 and (d*A*z*Q**3)**2<=X*e and (v*z*Q**5)**2*e<=n*n*A
                            g[inA,k]+=1
    assert len(g)==6
    print('formal panels',panel,'rows',sum(g.values()),g)

def actual():
    num=labels=0
    for p in fk.inert_primes(7,2**17):
        h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g);M=p//2
        A=M//max(h,g);B=M//min(h,g);C=gcd(A,B)
        q=fk.top_prime(p);r=D;labels+=1
        while r%q==0:r//=q
        assert n*A*B==M*C and D*C==M
        for d in divisors(r):
            v=gcd(n,d);e=d//v
            assert (A*B//(C*C))%e==0 and M%(q*d)==0
            if A*B%q:assert n%(q*v)==0
            num+=1
    print('native labels',labels,'d rows',num)
if __name__=='__main__':constants();test();actual()

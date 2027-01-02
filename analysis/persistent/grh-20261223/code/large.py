"""Here: python3 -I -B -S code/large.py"""
from collections import Counter
from fractions import Fraction as F
from math import lcm,gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,fk,tau,divisors,logbounds,expbounds
from long import ehi,loghi

def constants():
    assert 3+F(5,16)+F(1,4)+F(1,24)<4
    assert 1+6*F(101,100)+31*(ehi(3)+ehi(16))<expbounds(F(20))[0]
    V=expbounds(F(10))[0]
    s=loghi(2)/(10-3*loghi(10))
    assert V>22000 and s<F(225,1000)
    d=(42+12*(10+1/V))/V+2*s*(14+1/V)/1000
    assert d<F(14,1000)
    assert F(14,1000)/(1-2*F(225,1000))<F(26,1000)
    assert (F(775,2000)-F(14,1000))/F(1775,1000)>F(21,100)
    assert 32*ehi(-22)/(V-1)**5<F(1,10**26)
    assert loghi(25)/V<F(1,1000)
    for a in (F(115,1000),F(31,100)):
        assert max(0,(2*a+F(76,100)-1)/3)+F(1,1000)<F(775,1000)*min(a,F(1,2)-a)-F(14,1000)
    print('All endpoint estimates PASS')

def geometry():
    cnt=Counter()
    # Check geometric implications in logarithmic coordinates.
    for b in range(1,46):
        s=F(b,200)
        d=F(14,1000);m=d/(1-2*s);M=((1-s)/2-d)/(2-s)
        for c in (m,(m+M)/2,M):
            assert (1-s)*min(2*c,F(1,2)-c)-d>=c
            cnt['common']+=1
        for i in range(100):
            c=m*i/100
            z=(c+d)/(1-s)
            assert z<=2*m and 2*z+c<F(1,2)
            assert 2*c+2*z-F(1,2)+F(1,1000)<=-d
            cnt['jump']+=1
            for a in (m,z):
                if m<=a<=z:
                    assert (1-s)*(a+c)-d>=c
                    cnt['small']+=1
    for k in range(1,1000):
        t=prod(F(2*a+1) for a in fac(k).values())
        assert sum(1 for b in divisors(k) for c in divisors(k) if lcm(b,c)==k)==t
    for r in range(1,32):
        for j in range(1,100):
            assert (j+1)**r <= (j+2**r-1)*j**(r-1)
    print(cnt,'LCM multiplicities 999 and moment powers PASS')

def R(n):
    return prod(F(p**(k-1),k**4) for p,k in fac(n).items())

def native():
    labels=terms=high=over=0
    for j in range(6,19,2):
        X=1<<j;root=1<<(j//2)
        count=Counter();S=0;H=0
        small=Counter()
        for p in fk.inert_primes(X+1,2*X):
            labels+=1
            h,g=fk.periods(p);M=p//2
            A,B=sorted((M//h,M//g));C=gcd(A,B);f=min(h,g)
            W=0
            for u in divisors(A):
                for v in divisors(B):
                    m=lcm(u,v)
                    assert M%m==0
                    count[u,v]+=1;terms+=1;over+=int(M%(u*v)!=0)
                    W+=(1+R(m))*min(u*v,F(root,m))
            S+=W;H+=F(B*B,X);small[f]+=1
            assert W>=min(C**2,F(root,C))
            assert W>=min(A*C,F(root,A))
            if C**3>=root:
                assert W>=F(root,C)*R(C)
                high+=1
        assert H<=sum(F(X*c,t*t) for t,c in small.items())
        assert S==sum(k*(1+R(lcm(u,v)))*min(u*v,F(root,lcm(u,v))) for (u,v),k in count.items())
    print('native',labels,'split pairs',terms,'shared product not divisor',over,'high C',high)
if __name__=='__main__':constants();geometry();native()

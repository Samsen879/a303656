"""Here: python3 -I -B -S code/join.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod,comb,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,expbounds,einbounds,fac,divisors,fk
from long import loghi,ehi
from energy import inflation

def limits():
    alpha=F(39,20);d=1-alpha**2/4
    assert d==F(79,1600)
    assert 3**7*2**8>5**8
    assert 2**3<3**3 and 16<3**3
    assert 2*F(2)*F(71,100)+F(16,9)*F(1,3)*F(8,13)<4
    assert 2**13>3**8 # 2^(-13/8)<1/3
    assert einbounds(2)[1]<F(3684,1000)
    assert einbounds(4)[1]<F(17668,1000)
    assert 28+F(8,5)*(2*(F(1,4)+F(17668,1000))+4*(F(1,8)+F(3684,1000)))<110
    assert loghi(4)+6*loghi(17)+110-192+4*alpha**2<-48
    assert loghi(4*720/d**7)-78+d<-48
    assert 2*ehi(-48)<F(1,10**20)
    assert F(4,3)**4<2**3 and F(71,100)**2>F(1,2)
    t=21000
    z=81+9*loghi(t)
    assert z+loghi(1+z/2)<alpha*isqrt(t)-96
    V=22000
    assert F(1,100)*V>loghi(2)+80+9*loghi(V+1)
    assert 1+F(100,99)*t<F(11,10)*t and 9*loghi(F(11,10))<1
    l,r=logbounds(2)
    assert 31777*r<expbounds(10)[0] and 31778*l>ehi(10)
    assert 22000<expbounds(10)[0]
    s=F(225,1000);u=F(14,1000)
    assert ((1-s)*(F(1,2)-F(1,V))-(2+s)*u)/3>F(1187,10000)
    assert u/(1-2*s)<F(26,1000)
    assert 6*loghi(V+1)<F(3*V,1000)
    assert F(16,3)*ehi(-110)**2/(1-ehi(-l/100))<F(1,10**80)
    assert F(16,1000)*V>2*loghi(V+1)
    beta=F(9,4)
    rho=beta/4-3*r/4
    assert rho>0 and V>=64*ehi(beta)/5
    arg=8+loghi(4*(1+1/rho))+beta+F(16,5)*(1+einbounds(beta)[1])
    assert arg+loghi(F(101,100))<33 and 2**8<expbounds(24)[0]/100
    assert arg>24
    assert 2*(V+1)<expbounds(1)[0]*V
    assert F(32,3)*ehi(-40)/(V-1)<F(1,10**20)
    assert all(2*(2*a+1)<=comb(a+5,5) for a in range(1,1000))
    print('Euler exponents, entry window, joint weights and squared budgets PASS')

def local():
    n=0
    for p in fk.primes_upto(150)[1:]:
        for shift in (F(1),F(11,10),F(6,5)):
            if shift**8>p: continue
            I=inflation(p)
            b=shift/p;a=b*shift
            full=1+I*((1+b)/(1-b)/(1-a)-1)
            assert full<=((1+b)/(1-b)/(1-a))**2
            # Geometric sums over the common exponent, then the excess.
            for k in (0,1,5,11):
                z=sum((I if i+j else 1)*shift**(i+j)/p**max(i,j) for i in range(k+1) for j in range(k+1))
                calc=1-I+I*sum(a**i*(1+2*sum(b**j for j in range(1,k+1-i))) for i in range(k+1))
                assert z==calc<=full;n+=1
    print('Euler factors with finite corners',n)

def tags():
    c=Counter(); byD=Counter(); maximum=Counter();present=set()
    for j in range(6,20):
        X=2**j
        for p in fk.inert_primes(X+1,2*X):
            M=p//2;h,g=fk.periods(p);D=lcm(h,g)
            q=max(fac(D));A,B=sorted((M//h,M//g));C=gcd(A,B)
            assert (D,C) not in present and M==D*C and C<=A
            present.add((D,C))
            byD[D]+=D//max(h,g);maximum[D]=max(maximum[D],A)
            v=C
            P=[l for l,k in fac(B//C).items() for _ in range(k)]
            assert prod(P)*v==B
            for l in P:
                if v>=A:break
                v*=l
            assert A<=v<=A*q and M%lcm(A,v)==0
            c['middle selection']+=1
            if A**6>X:continue
            v=C
            for l in P:
                if v>=A or (A*v)**4*q**2>=X:break
                v*=l
            m=lcm(A,v)
            assert M%m==0 and B%v==0
            w4=min(A**8,F(X,q*q))
            assert min((A*v)**4,F(X*X,m**4))>=w4
            c['initial' if v==C else 'multiplied']+=1
    for D,amt in byD.items():
        z=maximum[D]
        assert amt<=z*sum(F(1,i) for i in range(1,z+1,2))
    print('common orders',len(byD),c)
if __name__=='__main__':limits();local();tags()

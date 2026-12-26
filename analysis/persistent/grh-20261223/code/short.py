"""Here: python3 -I -B -S code/short.py"""
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,fk,divisors,tau,logbounds
from long import ehi,loghi

def constants():
    for V,eta,xi,nu,cc,bb,ss,q0,y0 in (
        (360000,F(3,20),900,20,250,F(5,2),F(3,10),2750,1240),
        (2000000,F(1,10),6120,33,1000,F(9,4),F(1,6),15050,6700)):
        P=V+1
        assert 28+xi+(nu+4)*loghi(P)<y0<eta*V/4
        assert 37+(4+4/eta)*loghi(2)+F(9,4)*xi+(7+9*F(nu,4))*loghi(P)<q0<F(V,120)
        assert cc-ss*xi==-20 and 2*bb-1-ss*nu==-2
        assert F(1,5)-3*F(1,120)==F(7,40)
        assert 2*ehi(1)*P/V<6
        assert F(8,3)*(ehi(-20)+54*ehi(-28))<F(6,10**9)
        assert 2*ehi(2)*P/V+F(30,P**2)<50
        assert 2*ehi(4)*P/V+F(30,P)<150
        assert 6*P<7*V
        assert 2*41**3<(20*3)**3
        assert F(8,3)*(210*ehi(-30)/P+42*ehi(-20)/P**2)<F(1,10**9)
        assert 5*F(1,10**14)<F(25,10**8)**2
        assert 32*ehi(-30)*F(5,10**6)**2<F(5,10**8)**2
    # Endpoints in P216 are affine. Check 0<t<=1/120 at a=1/5-3t.
    for t in (F(0),F(1,120)):
        a=F(1,5)-3*t
        h=F(1,2)-2*a-t
        assert h>2*t and 2*h>=a+4*t
        assert 1-2*a-2*t>=(1+a)/2+t+3*t
        assert 3*a+5*t<=(1+a)/2-t+t-F(3,2)*t
    print('2 parameter sets, factor endpoints and norm constants PASS')

def real():
    hit=over=shared=n=0
    for p in fk.inert_primes(7,2**18):
        X=1<<(p.bit_length()-1)
        M=p//2;h,g=fk.periods(p);f=min(h,g);H=max(h,g)
        A=M//H;B=M//f;C=gcd(A,B);n+=1
        assert H**3*A*M==B**2*(h*g)**2
        assert H*gcd(h,g)*A==h*g*C
        for a in divisors(A):
            for b in divisors(B):
                d=lcm(a,b)
                assert M%d==0
                assert pow(9 if h==H else 25,M//a,p)==1
                assert pow(25 if h==H else 9,M//b,p)==1
                hit+=1;over+=M%(a*b)!=0;shared+=gcd(a,b)>1
        Q=F(101,100)
        if B*B>=Q*Q*A*X:assert A*f*f*Q*Q<=X
        if B*B*Q*Q<=A*X:assert B*B*Q*Q<=2*A*M
    print('actual labels',n,'divisor pairs',hit,'not product-divisible',over,'shared factors',shared)
    assert over and shared

def formal():
    rng=Random(20261223)
    n=both=common=0
    # Scaled tests with log_X Q=1/120. All prime factors constructed explicitly.
    for j in (240,360,480,600):
        X=2**j;Q=2**(j//120)
        for i in range(2000):
            A=rng.choice([3,3,3,5,7]) if j>240 else 3
            C=A if rng.randrange(2) else 1
            while A**200<=X**23:
                A*=rng.choice([3,5,7,11])
            if A**5*Q**15>X:continue
            B=C
            ps=rng.sample([13,17,19,23,29,31,37,41,43,47,53,59,61,67],3)
            z=[]
            while B*B*Q*Q<=A*X:
                l=rng.choice(ps);B*=l;z.append(l)
            if B*B>=Q*Q*A*X:continue
            r=1
            while lcm(A,B)*r<=X//2:r*=3
            M=lcm(A,B)*r
            if M>=X:continue
            q=max(set(fac(A))|set(z)|{3})
            assert gcd(A,B)==C<Q and q<A*Q
            found=False
            for a in (A,1):
                b=1
                for l in z:
                    b*=l
                    if a*b>=A*Q and (a*b*A*Q)**2<=X:
                        found=True;both+=a!=1;break
                if found:break
            assert found
            n+=1;common+=C>1
    assert n>=2000 and common>=500
    print('formal critical panels',n,'joint',both,'common',common)

if __name__=='__main__':
    constants();real();formal()

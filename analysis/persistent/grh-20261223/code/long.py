"""Here: python3 -I -B -S code/long.py"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from math import gcd,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds, expbounds, einbounds, fac, fk, divisors
from energy import Cell,inflation
from weighted import divisor,E

def loghi(x):return logbounds(x)[1]
def ehi(x):return expbounds(x,200)[1]

def long_constants():
    J=2**19;l2=logbounds(2)[0];r=600;V=r*r;P=V+1;u=F(39,25)*r
    assert J*l2>V
    assert loghi(P)<u/4 and 2*4/r<F(39,25)
    assert 228+16*loghi(P)<V/16 and 16/P<F(1,16)
    assert F(29,20)+F(1,100)<2 and 9*(3*V+loghi(60))<30*V
    assert F(16,3)*(2*ehi(4)*P/V+F(30,P*P))<800
    assert 450+7+20*loghi(2)+loghi(800)<478
    assert 478+32*loghi(P)-u < -48 and F(64,r)-F(39,25)<-F(7,5)
    assert einbounds(F(11,2))[1]<57
    assert 2*ehi(1)*P/V<6
    assert loghi(6)+200+12*loghi(P)+loghi(1+u)+F(11,2)+8+F(8,5)*58-F(11,8)*V/u < -56
    assert F(25,r)-F(11,8)*r/u<-F(4,5)
    assert 3**12>2**19
    assert ehi(100-F(1400,12))+54*ehi(-28)<F(1,10**7)
    c=F(7,10)
    assert 1+2*(r/c+1/c**2)/l2<2600
    assert 1/((J-1)*l2*l2)<F(5,10**6)
    t=F(2,10**6)-2600*ehi(-24)
    assert t>0 and t*t>F(8,3)*(2600*ehi(-56)+F(5,10**13))
    print('large q, small q, exception and infinite norm constants PASS')

def check_rows():
    n=pairs=extracted=0
    for j in range(6,18):
        X=2**j;Plo=1+j*logbounds(2)[0]
        byq=defaultdict(list)
        for p in fk.inert_primes(X+1,2*X):
            x=Cell(*fk.periods(p));M=p//2;q=x.ell;A=M//x.H;B=M//min(x.g,x.h)
            byq[q].append((x,A));n+=1
            b=divisor(A,B,q)
            assert M%lcm(A,b)==0
            for Y in (5,17,37,101):
                if q>=Y:
                    assert F(A**2,q)<=min(F(A**2,Y),F(A**3,b))
                else:
                    e=x.D//gcd(x.D,A)
                    assert M%(e*A)==0 and 2*e*A*A>=X
                    if e**4<=X:continue
                    d=1
                    for l in [l for l,k in sorted(fac(e).items()) for _ in range(k)]:
                        if (d*l)**4>X:break
                        d*=l
                    assert d**4<=X<(Y*d)**4 and M%(A*d)==0
                    extracted+=1
        tot=F();schur=F()
        for q,v in byq.items():
            for x,A in v:
                s=F()
                for y,_ in v:
                    d=gcd(x.r,y.r)
                    tot+=E(x,y);pairs+=1
                    s+=F(d)*inflation(y.r)/inflation(d)
                assert q*s<=X*Plo*len(divisors(x.r))
                schur+=F(A*A*len(divisors(x.r)),q)*inflation(x.r)
        assert tot<=F(16,3)*Plo*schur/X
    print('labels',n,'ordered comparisons',pairs,'smooth factors',extracted)

if __name__=='__main__':
    long_constants();check_rows()

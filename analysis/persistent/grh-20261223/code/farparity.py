"""Here: python3 -I -B -S code/farparity.py | cmp - code/receipts/farparity.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm, prod, ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from q31range import fk


def inflated(l):
    return F(4,3) if l<=31 else F(2)


def constants():
    # K <= 9 D^(2/15), using the missing top when it is >=37.
    odd=fk.primes_upto(181)[1:]
    assert odd[-1]==181 and 181**2<2**15<182**2
    def hh(l):
        return max(F(1),inflated(l)**15/l**2)
    large=prod(hh(l) for l in odd)
    small=prod(hh(l) for l in odd if l<=31)
    assert large<18**15 and small<9**15
    assert 7**9<6**10 and F(3,2)*F(5,4)<3
    b=F(2,15)
    s=2+b+F(9,10)
    assert s==F(91,30)
    assert F(1,2**42)+1/(s-1)<1
    assert b-(s-1)/6==-F(37,180) and b+(1-b)/4-F(1,2)==-F(3,20)
    assert 1+F(10,2**64)<F('1.001')
    assert F('.1001')**13 < (F('.079')*2*(1-b))**15
    assert F(5)*F('.515')*2*(1+F(1,2**256))<F('5.16')
    assert 256*F('.69')>175
    assert 180<1000 and F(1,2**257)+F('.353948')<F('.355')
    assert F('5.16')*9*F('.355')*3/175 < F('.29')
    assert F('5.16')*9*F('2.243')*F(3,4)*F('.079')<F('6.172')
    assert 1<F('.88')**180*2**37 and 1<F('.902')**20*2**3
    assert 1<F(2,10**16)**180*2**(37*256) and 1<F(276,10**14)**20*2**(3*256)
    main=F('.29')*F(2,10**16)/(1-F('.88'))
    error=F('6.172')*F(276,10**14)/(1-F('.902'))
    assert main+error<F(175,10**12)
    print('primes',len(odd),'K products (15th power) ceilings',ceil(large),ceil(small))
    print('two bills x1e18',ceil(main*10**18),ceil(error*10**18))
    data=Path("code/receipts/newbands.txt").read_text().splitlines()
    assert data[-1]=='bill, ceiling x1e9 369633' and data[-2]=='sums x1e12 121213991 32075136'
    units=216343000+sum(map(int,data[-2].split()[-2:]))
    assert units==369632127 and 369633000-units-175==698
    print('initial x1e12',units,'additional',175,'free',698)


def sample():
    active=[0]*4
    checked=rare=hits=budget=0
    for p in fk.inert_primes(7,2**17):
        M=(p-1)//2
        h,g=fk.periods(p)
        D=lcm(h,g)
        C=M//D
        q=fk.top_prime(p)
        K=(F(4,3) if q<=31 else F(1))*prod(
            (inflated(l) for l in fk.factorize(D) if l!=q),start=F(1))
        assert K**15<=9**15*D*D
        for c in range(4):
            a,b=3**(c//2),5**(c%2)
            on=pow(a*b,M,p)==p-1
            assert on==(pow((-a*pow(b,-1,p))%p,D,p)==1)
            active[c]+=int(on)
            if p<=912:
                x={a*pow(9,i,p)%p for i in range(h)}
                y={(-b*pow(25,j,p))%p for j in range(g)}
                assert len(x & y)==(gcd(h,g) if on else 0)
                hits+=int(on)
                budget+=1
        checked+=1
        P=(M//h)*(M//g)
        if 10000*P*P<=M:
            n=gcd(h,g)
            assert n*P==M*C and 10000*C**4<=M
            assert 40000*p*P**2<=9*M*M
            rare+=1
    print('labels',checked,'small P',rare,'active',*active)
    print('enumerated zero targets',budget,'nonempty',hits)


if __name__=='__main__':
    constants()
    sample()
    print('PASS')

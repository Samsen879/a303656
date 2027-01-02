"""Here: python3 -I -B -S code/loose.py
All analytic comparisons use directed rationals. The final table is a
separate finite test of the new coefficient and its sharpness example.
"""
from pathlib import Path
import sys
from fractions import Fraction as F
from math import ceil,isqrt,prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import expbounds,logbounds,einbounds,fk
from marginal import I
lo=lambda x:logbounds(x)[0]
hi=lambda x:logbounds(x)[1]
ex=lambda x:expbounds(F(ceil(x*10**16),10**16))[1]
ln,ln1=lo(2),hi(2)
def head():
    def factor(t,a):
        b=F(4,3)
        return (1+a*(b-1)/(t-1))**2*(1+a*a*b*(t+1-b)/(t-1)**2)
    r,s,w,z=F(1),F(1),F(),F()
    a=F('1.1')
    for t in fk.primes_upto(31)[1:]:
        w+=r*a*a/(t-1)**2;z+=s/(t-1)**2
        r*=factor(t,a);s*=factor(t,1)
    assert max(w/z,r/s)<F('1.47')
    print('head ratios x1e9',ceil(w/z*10**9),ceil(r/s*10**9))
    # Beyond Q, x^4*(3.11+x log x)*exp(-x/2) decreases.
    x=40*ln1
    assert 27<40*ln<=x<28 and 6<40*ln/2 and hi(x)<F('3.4')
    assert F('3.11')*F('1.5')+F('.001')<F('4.67')
    assert (1+x)/2**40<F('.001')
    assert (F(2**40,2**40-1)**2)/2<F('.501')
    tail=F('.501')*F('1.47')*F('.117')*(F('1.19')*x)**4*ex(F('4.67'))*(F('3.11')+x*hi(x))/2**40
    total=F('1.47')*F('.995')+tail
    assert total<F('1.47')
    print('tail and total x1e9',ceil(tail*10**9),ceil(total*10**9))
def mathcheck():
    # Cutoffs. For L>=128 all large-L comparisons are monotone after
    # dividing by the powers stated in the text.
    assert hi(28)<F('3.34')
    assert F(9,11)*(F(3,4)*61*ln-1)>25
    assert F('.15')*25>hi(28)
    assert hi(32)<F('.15')*F(9,11)*(F(3,4)*127*ln-1)
    assert F(1,128)<F('.15')*F(9,11)*F(3,4)*ln
    assert F(2**61,4096*28**2)>2**38
    assert F(2**127,4096*32**2)>2**38
    assert F(9,11)*2**61/2**36>1000*28**2
    assert F(9,11)*F(2**127*28**2,2**36*32**2)>1000*32**2
    assert 4*F(1,128)<ln
    assert F(9,2)*hi(32)/lo(28)<64 and F(9,2*128)/lo(28)<F(1,2)
    # Euler increments: 3^(-.85)<.4 and 3^(-.7)<.47.
    assert 3**17*F('.4')**20>1 and 3**7*F('.47')**10>1
    assert 101**17*F('.021')**20>1 and 101**7*F('.04')**10>1
    for t,a,b,cap in [(3,'.4','.47',20),(101,'.021','.04',5)]:
        x=1-F(1,t)
        assert 2/(x*(1-F(a)))+2/(x**3*(1-F(b)))<cap
    assert hi(101)<F('4.62') and 101**3<4**10 and hi(50)<4
    assert F(2,3)*F('.6')>F(1,3)
    assert F('1.21')*20*3*4<291
    B=28
    assert (2*hi(B)+291)/B**2+5*(1+F('.61')/25)<F('5.6')
    assert F(5*11,9*4096)<F('.0015')
    assert 3*((1+F('0.61')/25)+F(1,10)*F(hi(31)+F('.61'))/25)<4
    assert F(3*11,9*4096*B)<F('.0001')
    s=hi(B)/2**36
    assert 20*F('1.21')*3*(hi(101)+F('.61'))<400
    assert 400*s+(5*B**2*F('.61'))/2**36<F('.001')
    assert F(5)+2*hi(B)/B**2<F('5.05')
    assert F('5.05')*B**2/2**36<F(1,2)
    assert F('10.1')*11/(9*4096)<F('.0031')
    assert 3**99*F('.34')**100>1
    assert (1-F('.34'))**2*(1+5*F('.34'))>1
    assert 3**2<11 and hi(31)<4
    assert F('3.11')*B/2**36+50*s+2*s<F('.001')
    assert 1/(1-F(1,2**40))/(1-F(1,2**39))<F('1.001')
    assert F('1.001')*11/(9*4096*28)<F('.0001')
    # Overall geometric series
    assert F('1.22')**2>F('1.47')
    assert (3+6*F('1.22'))*ex(F('.002'))<11
    assert ln1-F(2,9)*lo(28)<-F('.047')
    assert (4*F(1,28)+F('2.8'))/1000+F('.00085')+F('.04')<F('.047')
    assert 11*28/(1-ex(-F('.04')))<2**14 and F('.04')*1000*28**2>14*ln1
    xi=2*ex(F('.002')-F(2,9)*lo(28))
    assert xi<F('.956')
    e=einbounds(F('3.34'))[1]
    E=einbounds(F(ceil(hi(28)*10**14),10**14))[1]
    assert E<F('10.65')<e
    C=11*(2**20+ex(E)*28*xi**20/(1-xi))+1
    assert C<2**27
    assert 1/(1-xi)<23
    assert hi(23*32)+32<64*ln and F(1,128)+F(1,4)<ln/2
    total=F(35,6)*(F(2**27,2**62-1)+F(46,2**64-1))
    assert total+F(1,2**300)<F('.00000000017')
    assert 41**9>28**10
    print('xi x1e10, E x1e10, K up, global x1e20',ceil(xi*10**10),ceil(E*10**10),ceil(C),ceil(total*10**20))
def direct():
    # H=2^62 log 2, epsilon=1. Test values on both sides of the switch.
    Q=2**40
    primes=fk.primes_upto(2**21)
    P=[]
    for t in range(Q+1,Q+4096,2):
        if all(t%u for u in primes if u<=isqrt(t)):
            P.append(t)
            if len(P)==5:break
    assert len(P)==5
    # beta>=3 follows from log t>27 and 1+2/log(log t)<2.
    assert (27-2)>2*3*(3+1)
    assert F(2**61,28*4096*28**2)>2**32 and 2**16>3*(1+16*ln1)
    R=[3,5,7,37,41,43]+P
    B=[F('1.1') if p<=31 else (3 if p>Q else 1) for p in R]
    # Independent squarefree selection with P(t|N)=b_t/(t-1).
    prob=[F(b,p-1) for p,b in zip(R,B)]
    m=len(R)
    div={};tails={};mass=F();main=F();exact=F()
    for mask in range(1<<m):
        wt=prod(a if mask>>i&1 else 1-a for i,a in enumerate(prob))
        mass+=wt
        pre=F(1);sub=[0]
        for i,t in enumerate(R):
            if not mask>>i&1:continue
            for d in sub:tails[i,d]=tails.get((i,d),F())+pre*wt
            pre*=I(t)
            sub+= [d|(1<<i) for d in sub]
        for d in sub:div[d]=div.get(d,F())+wt
    assert mass==1 and len(div)==1<<m
    for d,v in div.items():
        assert v==prod(x for i,x in enumerate(prob) if d>>i&1)
    # Never need to factor the huge synthetic products.
    for (i,d),v in tails.items():
        main+=prod((F(t,1)/I(t)-1) for k,t in enumerate(R) if d>>k&1)*v*v
    Z=F(1)
    for t,p in zip(R,prob):
        exact+=Z*p*p
        Z*=(1+(I(t)-1)*p)**2+(t/I(t)-1)*(p*I(t))**2
    assert exact==main<F('1.47')
    print('prime test',P,'tables',len(div),len(tails),'A up x1e12',ceil(main*10**12))
if __name__=='__main__':
    head()
    mathcheck()
    direct()

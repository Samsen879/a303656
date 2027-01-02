"""Here: python3 -I -B -S code/smallk.py"""
from fractions import Fraction as F
from math import factorial,ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spent import fk

def E(t):
    # Upper bound through term 60 and a geometric majorant.
    v=sum(t**i/(i*factorial(i)) for i in range(1,61))
    return v+t**61/(61*factorial(61))/(1-t/62)

def constants():
    A,C=F('8.01'),F('8.05')
    lo,hi=F('.693'),F('.694')
    assert C*hi<F('5.6')
    assert (C/A-1)*lo>F(1,300)
    assert F(9,19)/A-F(1,20)>F(1,128)
    for t,k in [(F(1,300),1<<36),(F(1,128),1)]:
        assert (1<<126)*t/k>(1<<60)
        assert (1<<126)*t/k/2>(57*(1<<20)+12)*hi
        assert 4*k/t<1<<48
    assert (1<<10)*302<1<<19
    assert F('5.6')/(1<<36)<F(1,10**10)
    # 3**(-.99)<.34 using 3<exp(11/10) and exp(.011)<=1/.989
    assert sum(F('1.1')**i/factorial(i) for i in range(12))>3
    assert 1/(3*F('.989'))<F('.34') and 2/F('.66')**2<5
    for n,x,j in ((1,F('5.6'),60810),(128,F('5.6')/128,45),(128,F('11.2')/128,90)):
        y=E(x)+F('3.11')*512*n/(1<<36)
        assert y<F(j,1000)
        print('log Euler increment',x,'upper x1e9',ceil(y*10**9))
    assert F('60.81')+F('.045')+F(100,10**10)<61
    assert F(27)*F('.09')<3
    assert 61<89*lo
    assert 4*(1<<7)*factorial(7)<1<<22
    assert (124*(1<<20)+90)*hi<1<<28
    assert 4*27*(1<<22)+1<1<<30
    assert 3+6*(1<<15)<1<<18
    assert ((1<<19)*(1<<107)+1)<1<<128
    print('small and large rounds, dyadic caps PASS')

def local():
    trials=deriv=0
    for k in range(3,513,2):
        assert 1+F(4*k*k,(k-1)**3)<=F(k,k-1)**5
        for m in (0,1,9,100,1000,10000):
            # t^(2s-1) in [1/t,1/2]. Check the excess over the s=0 factor.
            a=F(1,k)
            t=a+(F(1,2)-a)*m/10000
            assert 4/(1-a)**2*(t/(1-t)-a/(1-a))<=27*(t-a)
            trials+=1
    for x in range(1,10001):
        a,b=F(x,30000),F(1,3)
        assert 1/((1-a)*(1-b))-1<=5*b
        deriv+=1
    print('Euler factors',trials,deriv,'PASS')

def stopping():
    # Compressed model H=(801/100)log R, U=R. Check first prefix,
    # overflow extension, repeated small factors and R_b<=2^b.
    ns=delayed=proper=top=0
    for R in [3,5,9,19,36,57]:
        hi=min(6001,R**8)
        for N in range(3,hi,2):
            fac=fk.factorize(N)
            b=10
            def prefix(t):
                return prod(k**v for k,v in fac.items() if k**(100*t)<=R**801)
            while prefix(b)>R:b+=1
            e=w=prefix(b)
            assert N%e==0 and sum(k**(100*b)>R**801 for k in fac)<b
            if b>10:
                assert prefix(b-1)>R
                delayed+=1
                for k,v in sorted(fac.items()):
                    if k**(100*(b-1))<=R**801<k**(100*b):
                        for _ in range(v):
                            if w*k>R:break
                            w*=k
                        if w*k>R and w%k**v:break
                assert w**(100*(b-1))*R**801>R**(100*(b-1))
                proper+=w!=e
            assert N%w==0 and w<=R and w%e==0
            ns+=1;top=max(top,b)
    print('selection tested, delayed, extended, latest',ns,delayed,proper,top,'PASS')
    assert delayed and proper
if __name__=='__main__':
    constants()
    local()
    stopping()

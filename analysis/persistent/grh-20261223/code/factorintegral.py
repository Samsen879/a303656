"""Here: python3 -I -B -S code/factorintegral.py | cmp - code/receipts/factorintegral.txt"""
import sys
from pathlib import Path
from math import factorial,ceil,prod
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,logbounds
from roughdivisor import weights

def kernels():
    assert F('.18')*4096*F('.693')>510 and F('.24')*4096*F('.693')>681
    assert logbounds(2)[0]>F('.693') and logbounds(15)[1]<F('2.71')
    assert 2+F(2,2**4096)<F('2.00001')
    assert F('1.36')*(F(1,510)+F(1,2))<F('.72')
    # Exact autocorrelation of the two raised ends.
    for x in (F(39,20),F(5),F(11,2),F(50,9)):
        a=6-x+2*min(F(1,2),6-x)+max(F(0),min(x-5,6-x))
        b=7-x if x<=5 else 2 if x*2<=11 else 4*(6-x)
        assert a==b and a*x/9>=F('1.094')
    assert F('2.71')+3+F(4,3*510)+F(8,3)*F('.96')<F('8.3')
    tail=F('4.00002')/sum(F(51,4)**i/factorial(i) for i in range(48))
    assert tail<F('.000012')
    c0=F('2.00001')*(3+F('8.3')/510)/(2*F('1.094'))+tail
    assert c0<F('2.758')
    # Autocorrelation of a half-sine. Use pi^2 < 10.
    ab=[4*sum(sum((-1)**k*F(1,(2*k+1)*t**(2*k+1)) for k in range(m)) for t in (2,3)) for m in (2,3)]
    assert ab[0]>3 and ab[1]**2<10
    assert F(5,12)*(4+F(1,6))<2
    assert F('2.71')+3+F(8,3*681)+3*F('.96')<F('8.6')
    c1=F('2.00001')*(3+F('8.6')/681)/4
    assert c1<F('1.507')
    print('kernel ceilings x1e12',ceil(c0*10**12),ceil(c1*10**12))

def integral():
    T=128*F('.693')
    assert F('.45')*(6+4/T)/T/2**32<F(1,10**9)
    assert logbounds(8)[1]+F(1,10**9)<F('2.1')
    err=sum(k*F('2.1')**(k-1)*F(1,10**9)/factorial(k) for k in range(1,4))
    assert err<F(6,10**9)
    assert F(2+2*512,2**128-1)<F(1,10**30)
    err+=F(1,10**30)
    left,right=logbounds(2)
    # Upper integral bound by the series through order 32.
    upper=right*right
    for i in range(1,33):
        left,right=F(1,i)-right,F(1,i)-left
        assert left>0
        upper-=left/(i*2**i)
    shape=1+logbounds(3)[1]+upper/2
    allmass=logbounds(2)[1]*shape+err
    short=logbounds(F(25,24))[1]*shape+err
    assert upper<F('.294441354')
    print('log integral, shape, all, short x1e12',*(ceil(v*10**12)for v in (upper,shape,allmass,short)))
    assert allmass<F('1.556693') and short<F('.0917')
    # Dyadic tail, using reciprocal upper rounding to 1e-16.
    r=12;unit=10**16
    scale=F(16,27)+sum(F(ceil(unit*(weights(b)-F(16,3*b*(b-1)))),unit)for b in range(10,1<<r))
    scale+=(logbounds(2)[1]+F(1,1<<r))/r
    assert scale<F('.8079')
    print('sum pi from 10 x1e12',ceil(scale*10**12))
    assert logbounds(2)[1]/2+F(1,512*2**512)<F('.347')
    assert F(56,100)*logbounds(2)[1]/2+F(1,512*2**512)<F('.195')
    cost=F(5,180000)*(F('2.758')/16*(F('.8079')*F('.347')+weights(9)*F('.195'))
                      +F('1.507')*(F('.8079')*F('1.556693')+weights(9)*F('.0917')))
    print('Z x1e15 up, gain down',ceil(cost*10**15),81250000000-ceil(cost*10**15))
    assert cost<F('.0000544')

def small():
    # Check the integral domain, mixed strict boundaries and repeated factors.
    count=inside=repeat=0
    for b in (3,4,5):
        Y=1<<b
        for d in range(Y,Y*Y):
            count+=1
            prime=fac(d)
            if min(prime)**4<=d:continue
            inside+=1
            assert sum(prime.values())<=3
            if max(prime.values())>1:
                repeat+=1
                continue
            for t in prime:
                assert t**4>Y and t<Y**2 and t**3>prod(v for v in prime if v!=t)
    print('integer slices, inside, repeated',count,inside,repeat)

if __name__=='__main__':
    kernels()
    integral()
    small()
    print('PASS')

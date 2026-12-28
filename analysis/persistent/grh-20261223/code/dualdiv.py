"""Here: python3 -I -B -S code/dualdiv.py | cmp - code/receipts/dualdiv.txt"""
from fractions import Fraction as F
from math import isqrt,ceil,gcd,prod
from functools import cache
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import root,I,J,divisors,fk
from moments import logbounds,fac

def up(x,bits=72):return F(ceil(x*(1<<bits)),1<<bits)
def both(t):
    # Upper bounds for D_t^11 and b_t. Product and local rounding are directed.
    w=I(t)-1
    z=root(F(1,t),8,68)[1]
    A=up(((1+w*z**5)**2+I(t)*z**2/(1-z**2))**11)
    T=I(t)*(t-I(t))
    assert T==J(t)*I(t)**2
    b=min(T,A-1)
    return up(A/(1+b)),b,up(1+b*b/T)

def euler():
    prodR=prodT=F(1);cnt=0
    maximum=0;last=0
    for t in fk.primes_upto(65536)[1:]:
        r,b,v=both(t)
        prodR=up(prodR*r);prodT=up(prodT*v)
        if r>1:last=t
        assert 0<b and b**4*t<2048**4
        maximum=max(maximum,b*root(F(t),4)[1])
        cnt+=1
    assert prodR<1<<252 and prodT<1<<987
    print('primes, max b p^1/4 up, last R>1',cnt,ceil(maximum),last)
    print('R and T up in units of 2^240 and 2^975',ceil(prodR/(1<<240)),ceil(prodT/(1<<975)))
    c=F('2.17')
    assert 2*F(1,64)+F(1,16**4)+F(32,15)<c
    assert 16*((1+c/16)**11-1)<50
    assert 2*(65537-2)>F('1.9')*65537 and F(50,16)<65537
    tail=F(2500)*2/256/F('1.9')
    assert tail<16*F('.693')
    assert 987+16==1003
    print('tail log up x1e6',ceil(tail*10**6),'T total <2^1003')
def price():
    d=F(21,22)
    assert F(1,2**257)+F('.35056')<F('.351')
    assert F('2.221')*(F(3,4)+F(7,177))+F('.351')<F('2.11')
    assert F(1,24)+F(1,177*(1<<42))<F('.042')
    assert F('2.11')*F('.042')*F('.694')<F(1,16)
    assert 1+F('.694')*256<256 and 3*(2048**2)*(1<<1003)<1<<1028
    assert F(5,8)+F(1,4*22)==F(2,3)*d
    assert F(4,3)-F(1,42)==F(55,42)
    assert F(2)+(252+514)*F(1,22)<37
    assert 11+F(1003,2)<514
    assert logbounds(255)[0]>F('5.5')
    K=F(1<<256,(1<<256)-1)
    assert (K*F(42,13))**42<2**42*F('5.5')**13
    assert 87*2//3+4-1==61
    A=F(1,1<<61)
    x=F('0.00000034')
    y=F('.00942')
    assert x+y<F('.01')
    assert (x-F(4,3)*A)**22>(1<<37)**22*A**21*(x+y)
    bound=F(4,3)*A+(1<<37)*root(A**21*(x+y),22,200)[1]
    assert bound<x
    print('x at .00000034 RHS up x1e15',ceil(bound*10**15))
    known=sum(map(F,['.09205','.002143575000001','.000124385348127','.000015535243533']))
    assert (F('.09205')+F('.002143575000001'))/10<y
    assert known+10*x<F('.094337679105')
    print('budget x1e15',ceil((known+10*x)*10**15))
    assert 88+6*8<144 and 6*(1+F(3,2)*8/144)<8
    print('j loss in bits up, beta x1e6 lo')
    for j in [256,1024,1280,1536,2048,4096,8192,16384,32768,65536,1048576]:
        L=(j-1).bit_length()
        loss=((1<<87)*j**3*L**3*33+19)//20
        h=loss.bit_length()
        print(j,h,int((F(3,4)-F(h,j))*10**6))
if __name__=='__main__':
    euler();price()

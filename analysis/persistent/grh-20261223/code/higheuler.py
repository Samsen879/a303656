"""Here: python3 -I -B -S code/higheuler.py"""
from fractions import Fraction as F
from math import ceil,factorial,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds,einbounds,expbounds
def up(a,b):return (a+b-1)//b
def bits(x):
    n=x.numerator.bit_length()-x.denominator.bit_length()
    assert n>=0
    return n+int(x>2**n)
def round14(x):return F(ceil(x*10**14),10**14)
def euler():
    Q=2**18;P=fk.primes_upto(Q)[1:]
    G=2**128
    W=G
    for p in P:W=up((p-1)*W,p)
    assert logbounds(Q)[1]<13
    print('odd primes',len(P))
    for r,B in [(2,23),(3,101),(4,457),(5,2100)]:
        D=2*(2**r-1)+2**(2*r-1)
        Z=G;S=0
        for p in P:
            a,b=(4,3) if p<=31 else (2,1)
            S+=up(Z,(p-1)**2)
            zn=(b**r*(p-1)+a**r-b**r)**2
            zd=(b**r*(p-1))**2
            gd=b**(2*r)*(p-1)**2
            gn=gd+a**(2*r-1)*((p+1)*b-a)
            assert zn*gn*(p-1)**D<=zd*gd*p**D
            Z=up(Z*zn*gn,zd*gd)
        integ=sum(factorial(D)//factorial(i)*13**i for i in range(D+1))
        tail=4*F(Z,G)*F(W*119,G*100)**D*integ/Q
        top=F(S,G)+tail
        z=F(isqrt(G**2*top.numerator//top.denominator)+1,G)
        assert z**2>=top
        T=1+2*(2**r-1)*z
        n=10**9
        l,h=0,n
        while h-l>1:
            m=(l+h)//2
            if m**11*B**5>=(2**r*n)**11:h=m
            else:l=m
        x=F(h,n)
        assert (2**r/x)**11<=B**5<=2**(11*(r+1)) and x<=F('.99')
        E=round14(einbounds(round14(logbounds(B)[1]))[1])
        # exp(E) upper from a sixteenth power of a rounded rational interval.
        V=round14(expbounds(E/16)[1])**16
        K=T*(2**(4*r)+2**(r+1)*B*V*x**4/(1-x)+1)
        k=bits(K)
        print('R B D S T log2-up, xi (1e9), E (1e14), k',r,B,D,bits(top),bits(T),h,int(10**14*E),k)
def constants():
    assert 11*F(3,4)/16-F(11,16*250)/F('.69')>F(1,2)
    assert 1/(1-F('.44'))**2<4 and (1-F('.44'))**2*(1+7*F('.44'))>1
    assert F('.44')**4*27>1
    assert F(3,2)**3/(1-F('.58'))<F(81,10)
    assert F(3,2)**3/(1-F('.578'))<8 and F('.578')**2*3>1
    assert logbounds(2)[1]<F('.70')
    # H>=2^250, r <= (lg H-64)/20, log z >= H^.59 (early), log ell <= H^.39.
    assert 250*F('.7')/2**25<F('.000006')
    assert 3*F('.000006')*50<F('.001')
    assert F(11,5)*2-F(64*32,100)<-16
    assert F(40,2**16)+F(1,1024)<F(1,4)
    assert 20*F(1,2**16)<F('.001')
    assert F(11,16)/200>F('.003')
    assert 200*expbounds(F(-10))[1]<1
    for a in (F('.202'),F('.302')):
        assert F('.4044')+a/F('3.2')<F('.499') and a/4<F('.097')
    assert F(3,2)*F('.203')/F('.097')<4 and 3*4+4*16<128
    assert 35*F('.70')*(1+F(128,2*F('.69')*1024))/262<F(1,8)
    print('constants PASS')
if __name__=='__main__':constants();euler()

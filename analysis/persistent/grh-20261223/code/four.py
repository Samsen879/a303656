"""Here: python3 -I -B -S code/four.py"""
import sys
from fractions import Fraction as F
from pathlib import Path
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,tau,divisors
from complement import loglo,loghi,ehi,check

def constants():
    c=F(1588,1000);a=F(1587,1000)
    assert a**3<4<c**3
    r0=2*a+F(7,3);r1=2*c+F(7,3)
    assert F(5507,1000)<r0<r1<F(5510,1000)
    assert F(5445,10000)<3/r1<3/r0<F(5448,10000)
    L=200
    assert (F(544,1000)-F(1,5))*L>50+2*loghi(L)
    assert F(1,5)*L>loghi(2*10**12)+loghi(L)
    assert F(455,1000)*L>loghi(10**6)
    assert F(455,1000)*L>loghi(4000*10**8)+loghi(L)
    delta=F(1,10**6);t=delta/10**5
    assert F(2,9)+delta<F(225,1000)-t
    assert F(1,18)-2*t>F(1,19)>2*delta
    assert F(1,6)+12*t<F(17,100)
    assert 6*t<delta and 8*t<delta
    assert F(1,1000)+F(17,100)*F(28,100)<F(49,1000)
    assert 2*(F(2,9)+delta)+F(49,1000)<F(494,1000)
    assert 4*(L+1)<F(6,1000)*10**15
    assert 2*19*(3+F(311,100)/10)<250 and loghi(250)<6
    assert 3**2>=8 and (F(4,3)*7)**3*2**11<160**3
    assert (2**10*ehi(F(3,10))+460)*F(17,100)<400
    assert 1+2*(4+loghi(2))+(c-1)*(4+loghi(3))<16
    assert loghi(400)+16<25
    assert 3+3*(4+loghi(2))+c*(4+loghi(3))<30
    assert loghi(2**17)+30+24+25<100
    assert loghi(6)+(2*c-2)*(4+loghi(3))<20
    assert loghi(192)+20+24<50
    assert loghi(160)+F(250,3)+4*loghi(2*10**7)-50*r0<-100
    assert 4-2*r0<-7 and 100>40*loghi(10)
    assert 4*(L-1)>50*loghi(10)
    print('range, tilt and budgets PASS, rho',float(3/r1),float(3/r0))

def real():
    def weight(n,g):
        z=e=0;s=1
        for p in fac(n):
            if p<=7:
                if not g:s*=3
            elif p<=47:
                e+=1
                if g:s*=2
            else:s*=2
        return s,e
    num=0
    for p in fk.inert_primes(7,2**18):
        h,g=fk.periods(p);M=p//2;f=min(h,g);B=M//f
        if any(7<l<=47 for l in fac(B)):continue
        u=2**len(fac(M))
        a,e=weight(M,False);b,i=weight(f,True)
        # c^3=4. Only missing B-primes >47 enter the factor 2^t.
        t=sum(l>47 for l in fac(B))
        assert t<=11 and u**9<=(2**t*a*a*b)**3*4**(2*e+i)
        num+=1
    b=F(3176,1000)
    for m in range(1,9000,2):
        G=prod(1 if p<=7 else b if p<=47 else 2 for p in fac(m))
        rhs=sum((b-2)**len(fac(d))*tau(m//d) for d in divisors(m)
                if all(p<=47 and v==1 for p,v in fac(d).items()))
        assert G<=rhs
    print('actual interpolation',num,'convolution 4500')
def rough():
    ps=fk.primes_upto(2000)[1:]
    cnt=[0]*3
    for lo in (0,3,10,20,40,80):
        for i in range(1,90):
            L=ps[lo:lo+i]
            j=prod(L).bit_length()
            check(L,j,28,9,19,cnt)
    print('rough components',cnt)
    assert min(cnt)
if __name__=='__main__':constants();real();rough()

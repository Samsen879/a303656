"""Here: python3 -I -B -S code/capcheck.py | cmp - code/receipts/capcheck.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import log,exp,log2,sqrt,isqrt,factorial,gcd,lcm
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from caprange import fk,slopes,JLIST,tab,infinite_lines,cost,beyond,S,K,D
def constants():
    # log 2 and the exponential at the test point.
    a=F(693,1000)
    e=sum(a**j/factorial(j) for j in range(20))
    assert e+a**19/factorial(19)/10<2
    assert sum(F(5**j,factorial(j)) for j in range(13))>F(2048,15)
    assert sum(F(4**j,factorial(j)*j) for j in range(1,31))+F(4**31*2,31*factorial(31))<F(14,10)*sum(F(4**j,factorial(j)) for j in range(31))/4
    # e^(s log 2) <= 1.003 for s<=1/256; 1/(1-w) <= 1.001.
    assert F(1003,1000)**256>=2
    assert F(1001,1000)*(1-F(1,2**15))>=1
    assert 2*F(1001,1000)**2*F(1003,1000)*(1+F(162,1600))/a<F(325,100)
    poly=32+F(325,100)*(15+F(14,10)*256/(8*a)*(1+F(2,3)))
    assert poly<F(216,1000)*2048
    assert F(11,16)*2049<F(689,1000)*2048
    assert F(19,200)*2048>194
    assert F(31,32)**200*2**19>1 and 194-5>178
    assert F(2*722+3060,10**3)/8<1
    assert (2*11+2)**2<4*22*(11-3)**2
    assert (26+2)**2*1024**2 < 4*(1<<26)*26
    print('large k constants PASS')
def compare():
    # Independent binary64 diagnostic. Same exponents, exact exp in place of
    # the rational upper series. Log domain, so no underflow from q near 2^2048.
    prime=fk.primes_upto(65536)[1:]
    print('prime product: angle, checked bins, entries within 0.0005 bit')
    for angle in [0,1]:
        t,b=tab(angle)
        v=0
        for idx,j in enumerate(slopes):
            s=j/D
            c=0.;lo=[0.]*16
            for p in prime:
                k=p.bit_length()-1
                lo[k]+=(4/3 if p<=31 else 1)*2**c/(p**(1-s/2)-1)**2
                y=p**(s-1);x=p**((.5+angle/4)*s-1)
                c+=log2(1+(4/3 if p<=31 else 2)*((1+x)/(1-x)/(1-y)-1))
            for k in range(1,16):
                assert abs(log2(t[k][idx]/S)-log2(lo[k])-k)<2e-9
                v+=1
            for k in range(16,K+1):
                if j*(k+1)>12*D:break
                u=2**(s*(k+1));R=2**(-k)
                y=u*R;x=u**(.5+angle/4)*R
                big=(u+2*u**(.5+angle/4)/(1-x))/(1-y)
                c+=2*big*(1+1.62*2**(-(k//4)))/(k*log(2))
                target=c+log2(u*(.722+1.53*2**(-(k//4)))/k/(1-sqrt(u)*R)**2)
                z=log2(t[k][idx])-128
                # At extreme slopes and top sizes the positive error of
                # exp rounding is more visible. Check it separately.
                assert -.00000001<z-target<.0005,(angle,j,k,z,target)
                v+=1
        assert sum(map(len,t))==v
        print(angle,len(t)-1,v)
def factors():
    # Verify the order-level square/collision identity on primitive directions.
    n=0
    for r in [3,5,9,15,21,25,27,35,45]:
        dirs=[(1,i) for i in range(0,r,2)]+[(i,1) for i in range(0,r,3)]
        for d in range(1,r+1):
            if r%d:continue
            z=sum(gcd(d,a*v-b*u) for a,b in dirs for u,v in dirs)
            counts=[sum((a*x+b*y)%d==0 for a,b in dirs) for x,y in product(range(d),repeat=2)]
            assert sum(u*u for u in counts)==z
            n+=1
    print('direction divisors',n)
if __name__=='__main__':
    constants();factors();compare()

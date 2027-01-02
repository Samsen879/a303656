"""Here: python3 -I -B -S code/quarter.py"""
from fractions import Fraction as F
from math import ceil,gcd,lcm,prod,isqrt
from pathlib import Path
from collections import Counter
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import expbounds,fk,fac,divisors
from complement import loghi,loglo
from compare import sqhi
from unionbands import high
# J, 10000 beta, R, 1000 sigma, 100 A
table=[(768,1920,7,137,7572),(896,1960,7,125,8148),(1024,2000,7,116,8643),
(1280,2030,7,101,9620),(1536,2060,7,90,10489),(1792,2090,7,81,11326),
(2048,2110,8,114,16299),(2560,2140,8,99,18216),(3072,2165,8,88,19938),
(4096,2195,8,73,22884),(8192,2250,9,72,43089),(16384,2290,10,71,81071),
(32768,2318,10,43,115895),(65536,2339,11,43,220063),
(131072,2355,12,43,421630),(262144,2368,13,43,816391),
(524288,2379,13,25,1161600),(1048576,2388,14,25,2285319)]
ln=loglo(2)
def E(x):
    if x< -80:
        assert expbounds(-80,110)[1]<F(1,10**34)
        return F(1,10**34)
    assert x<40
    return high(expbounds(x,110)[1],10**35)
@lru_cache(None)
def power(l,w):
    t=10**14
    lo=expbounds(-F(w,1000)*loghi(l),38)[0]/l
    hi=expbounds(-F(w,1000)*loglo(l),38)[1]/l
    return F(int(t*lo),t),F(ceil(t*hi),t)

def euler(R,w):
    b=2**R-1
    s=b*loghi(1+F(500,w))
    for l in fk.primes_upto(1000)[1:]:
        x,y=power(l,w)
        z=F(4,3) if l<=31 else F(2)
        s+=b*loghi(1-x)+loghi(1+(z**R-1)*y)
    return s

def beta(R):
    b=(16*R).bit_length()
    return 3*R*(2**R*b+64*R),F(1,4)-F(1,8*(R-2))

def constants():
    assert 768*ln>532 and F('1.36')*(F(1,532)+F(1,8))<F('.18')
    assert F('.726')*F('.18')+F('4.5')*(F('.75')+loghi(60)/532)<4
    assert 768*F('.18')>10
    assert (1+F(2,1024))**2/(2*F('1.8'))<F('.30')
    assert 2**12>=8*12**2 and (13**2)<2*12**2
    assert 300*12**2*F(2,2**90)<F(1,10**21)
    total=F()
    print("J beta-1e4 R sigma-1e3 A-1e2 Euler-1e6 price-1e12")
    for j,B,R,w,U in table:
        z=F(B,10**4);r=F(w,1000);a=F(U,100)
        h=euler(R,w)
        assert h<=a,(R,w,h,a)
        d=2-(1+r)/R
        nu=F(1,2)-2*z-(F(1,2)-z+(1-z)*r)/R
        assert 0<nu<1 and F('1.8')<=d<=2
        x=12*E(a/R-nu*j*ln)/(1-E(-nu*ln))
        total+=x
        print(j,B,R,w,U,ceil(h*10**6),ceil(x*10**12))
    print('finite 1e-12',ceil(total*10**12))
    for R in range(12,2001):
        j,z=beta(R)
        r=F(1,32*R)
        n=F(1,2)-2*z-(F(1,2)-z+(1-z)*r)/R
        assert 0<n<1 and n>F(11,32*R**2)
        assert n*j>2**R*(16*R).bit_length()/F(R)+2*R+66
    for R in [12,15,20,32,64,127,211,252,512]:
        j,z=beta(R)
        print('R,ceil-log-J,beta-1e9 down',R,(j-1).bit_length(),int(z*10**9))
    assert beta(211)[0]<=2**224 and beta(211)[1]>F('.2494')
    return total


def direct():
    assert F(4,3)**10<18
    V=38*loglo(2)
    assert V>26 and F('.693')<ln and loghi(2)<F('.694')
    assert expbounds(-80,110)[1]<F(1,10**34)
    assert F('.725')+F(1,2**39)<1
    assert F('4.5')*(3+loghi(60)/V)<15
    assert F('1.36')*(F(1,26)+F(1,2))*F('.694')<F('.693')
    assert F(16,38)+16*F('.347')<6
    assert 48*(1/V+F(1,2))<32 and 6*(1/V+1)<7
    assert F(25,2)*F('.694')**2/(37*ln)<F('.24')
    assert F(6*39,38)<8 and F(32*39,38)<64
    a=F(50,38*2**18)
    b=sqhi(F('1.2')/(38*2**32))
    print('first, quadratic 1e-12',ceil(a*10**12),ceil(b*10**12))
    assert a+b<F('.00000775')
    assert F(4,3)**6*64<4*3*5*7
    assert F(3,2)**2<3 and 16<=37
    print('thresholds J; z*10^3; c*10^3')
    for j,z,c in [(768,900,320),(1024,900,326),(4096,900,343),
                  (768,1000,346),(1024,1000,352),(4096,1000,368),
                  (768,670,253),(2048,670,273)]:
        h=(3*F(z,1000)-1)/2
        v=F(1,2)+h-(3+h)*F(c,1000)
        assert v>0 and (v*j-38)*ln>=5*loghi(j)
        assert (38+5*loglo(j)/loghi(2))>5/ln
        print(j,z,c)
    j=2048
    for e,d,u in [(F('.50')-2*F('.231'),21,5),(F('.32')-F('.282'),21,5),
                   (F('.49')-F('.441'),22,7),(F('.18'),21,5)]:
        assert (e*j-d)*ln>=u*loghi(j)
        assert (d+u*loglo(j)/loghi(2))>u/ln
    return a+b

def mindivisor(p,h,g,D):
    u=isqrt(D)
    powers={pow(9,i,p):abs(i) for i in range(-u,u+1)}
    if min(h,g)<=2*u:
        return min([min(h,g)]+[max(abs(i),abs(j)) for i in range(-u,u+1) for j in range(-u,u+1)
                              if (i or j) and pow(9,i,p)==pow(25,j,p)])
    return min(max(powers[pow(25,j,p)],j) for j in range(1,u+1) if pow(25,j,p) in powers)

def repeat_check():
    count=0
    for T in range(1,5):
        r=15**T
        v=0
        while (v+1)**5<=r*r:v+=1
        nums=0
        for b in range(1,v+1):
            g=gcd(r,b)
            nums+=2*g*(2*(v//g)+1)
        assert nums<=9*v*v*F(15,8)
        count+=2*v*(2*v+1)
    # first V, L upper 139
    assert 160000*139**3<F('0.000135')*10**60
    assert 135*10**60>10**6*2000*139**2
    assert F(27,10**120)+F(1,10**120)<F(1,10**108)
    assert F(1,5)+F(1,16)+F(1,7)<1
    print('short relation tests',count)

def check_local():
    # Finite arithmetic only. These are scaled-down samples with j<38.
    counts=Counter();tot=Counter();small=0
    for p in fk.inert_primes(512,2**16):
        j=p.bit_length()-1;X=1<<j;M=p//2
        h,g=fk.periods(p);D=lcm(h,g);C=M//D
        q=max(fac(D));r=D
        while r%q==0:r//=q
        I=prod(F(4,3) if l<=31 else F(2) for l in fac(r))
        assert (I*len(divisors(r)))**2<=4*r
        U,V=M//h,M//g
        assert gcd(U,V)==C
        L=1+F('.347')*j
        def w(a,b):
            m=lcm(a,b)
            phi=prod((l-1)*l**(z-1) for l,z in fac(m).items())
            return 1/(1/(F('.693')*j*phi*a*b)+F(15,isqrt(X)))
        P=F(0);Q=F(0);A=F(0)
        for u in divisors(C):
            z=w(u,u)
            P+=z/(L*u)
            Q+=z/(L*prod(l*k*(k+1) for l,k in fac(u).items()))
        for a in divisors(U):
            for b in divisors(V):
                m=lcm(a,b)
                A+=w(a,b)/(L*m*prod(2*k+1 for k in fac(m).values()))
        if p<2**12:
            d=mindivisor(p,h,g,D);small+=1
            assert 1<=d<=isqrt(D)
            tot[j,'R']+=F(X,32*d**3)
        for k,x in [('P',P),('Q',Q),('A',A),('B',F(max(U,V)**2,7*X))]:
            tot[j,k]+=x
        counts[j]+=1
    assert all(0<a<=1<<j for (j,k),a in tot.items())
    for m in range(1,8192,2):
        d=divisors(m)
        assert sum(lcm(u,v)==m for u in d for v in d)==prod(2*k+1 for k in fac(m).values())
    print('price samples, shortest lengths, cells, lcm tests',sum(counts.values()),small,len(tot),4096)

if __name__=='__main__':
    a=constants()
    b=direct()
    assert a+F(1,10**21)<F('.00000589') and a+b+F(1,10**21)<F('.00001364')
    assert F('.199972581437655')+F('.00001364')<F('.2')
    repeat_check()
    check_local()

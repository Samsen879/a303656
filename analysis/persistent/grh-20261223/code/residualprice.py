"""Here: python3 -I -B -S code/residualprice.py | cmp - code/receipts/residualprice.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,gcd,isqrt,lcm,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,fac,fk,divisors

def price():
    l,h=logbounds(2)
    assert F(693,1000)<l<h<F(694,1000)
    assert 2*(1+F(1,2**256))*(F(35056,100000)+F(1,2**257))/l<F(1014,1000)
    assert logbounds(960)[1]<F(4,100)*256*l
    assert 2*F(2221,1000)*(1+F(1,2**256))<F(445,100)
    assert F(445,100)*F(79,100)<F(3516,1000)
    assert F(445,100)*F(304,100)<F(1353,100)
    assert 256*l>6*29 and F(256,24)>10
    assert logbounds(F(3,2))[1]+F(45,100*1024*29)*(2+4*(1+F(1,29)))<F(406,1000)
    assert F(1014,1000)*F(136,100)*(F(1,256)+h/8)+F(3516,1000)<F(365,100)
    assert F(1014,1000)*F(136,100)*(F(1,256)+h/2)*F(1,2**64)+F(1353,100)<F(1354,100)
    assert 32*F(365,100)<117 and 2048*F(1354,100)<28000
    assert 25*h*h/(4*l)<F(435,100)
    a=F(174896193,10**12);s=F(95917748,10**12)
    eta=F(1,10000)
    t=(eta**2+s**2)/(2*eta)
    c=F(5,32*255)*(F(1,256)+h/8)
    d=F(5,2048*255)*(F(1,2**64)+3*h/8)
    e=F(5,4096*255)*F(45,100)*F(365,100)
    print('up x1e12 a t c d e',*(ceil(10**12*x)for x in (a,t,c,d,e)))
    av=F(94337679105,10**12)-a-t-c-d-e
    print('all up and available down x1e12',ceil((a+t+c+d+e)*10**12),int(av*10**12))
    assert av>F(94,1000)
    print('uniform factors',(117*4350),(28000*4350))
    for j in [256,288,352,512,768,1024,2048,4096,16384,65536]:
        # Big direct integer powers are avoided by a logarithm certificate.
        def val(a):
            t=F(2500)-F(5000,j)*logbounds(a)[1]/l
            z=t.numerator//t.denominator
            assert F(z+1)>2500-F(5000,j)*logbounds(a)[0]/h
            return z
        b=val(117*j**5);m=val(4096*j**4)
        line=[j,b,m]
        for u,v in [(1,2),(3,4),(9,10)]:
            # q >= D^(u/v), K*tau <= j^4, denominator floor(log2 q) >= 255 replaced by 255
            r=F(u,v)
            y=(r+F(1,2)-(logbounds(121800000*j**9)[1]/l+2-logbounds(255)[0]/h)/j)/(3+r)
            line.append(int(10000*y))
        print('j broad prime top_50_75_90 x1e4',*line)

def test():
    z=[0,0];pairs=0
    for i in range(1,51):
        for j in range(1,24):
            a=F(i,j*2000)
            s=min(1,1/(2000*a))
            out=1000*a if 2000*a<=1 else 1-1/(4000*a)
            assert 1-s+1000*a*s*s==out
            for x in range(11):
                r=F(x,10)
                assert 1-r+1000*a*r*r>=out
                pairs+=1
    for p in fk.inert_primes(11,2**17):
        h,g=fk.periods(p)
        D=lcm(h,g);q=max(fac(D))
        m=p//2;C=m//D
        a,b=sorted((m//h,m//g))
        assert gcd(a,b)==C
        ds=set(divisors(C))
        assert ds==set(divisors(a))&set(divisors(b))
        z[0]+=1;z[1]+=len(ds)
    print('tangent tests',pairs,'divisors',*z)
if __name__=='__main__':
    price()
    test()
    print('PASS')

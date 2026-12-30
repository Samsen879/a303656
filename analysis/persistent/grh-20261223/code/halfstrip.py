"""Here: python3 -I -B -S code/halfstrip.py | cmp - code/receipts/halfstrip.txt"""
from fractions import Fraction as F
from math import ceil, gcd, isqrt, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds, expbounds, fk
from tilted import divisors


def root(t):
    d=2**80
    a=F(t)*d*d
    return F(1+isqrt(a.numerator//a.denominator),d)


def power(t):
    t=F(t)
    n=t.numerator//t.denominator
    return F(2)**n*expbounds((t-n)*F('.693148'),32)[1]


def constants():
    lo,hi=logbounds(2)
    assert F('.693147')<lo<hi<F('.693148')
    assert 176<256*lo<256*hi<178 and 42*lo>29
    assert logbounds(3)[1]<2*63*lo+lo
    r=F('.495')
    assert F('.8')/176<F('.005')
    assert 1+(F('1.9')/r)**2<16 and F('1.9')<F(450,320)**2
    assert 36+(F('3.9')/r)**2<100 and 10*hi/6+1<29
    assert F('.8')*F('3.8')<F('3.14')
    assert F('.8')**2/2-F('.8')**4/24>F('.3')
    assert expbounds(F(1,2))[1]*F(22,7)<6
    assert F('.8')*(F('.8')+3)+3>6
    assert 3+logbounds(450)[1]/2<F(29,2)
    assert 1+F('6.005')**2<38
    assert 4*38*450*56*(1+root(F('3.8')**3))<2**25
    assert 256*(F('.4')-F(1,128))>100
    high=3*2**25*root(178**3)/2**100*(65**2+65*F(7,4)**5)
    assert high*2**49<1
    print('high zeros x2^72 ceil, limit',ceil(high*2**72),2**23)
    assert F('.8')/r<F('1.62') and F('.8')+F('1.62')*F('.4')<F('1.45')
    assert F('1.5')*F('1.62')==F('2.43')
    assert F('1.45')/176<F('.009') and F('2.43')/176<F('.014')
    for u in [F(1,6),F(1)]:
        a=F('.9')+F('1.5')*u
        b=F('1.514')*u-F('.091')
        assert (a+F('.456')*u-F('.064'))**2>a*a+b*b
    assert F('.7')**2<r*r+F(1,4)
    assert expbounds(F(1,2))[1]<F('1.2')*F('1.4') and 2*96*2==384
    assert expbounds(F(1))[1]<F('2.72')
    assert (42+F(7,6))*hi<30
    a=21*384*F('2.72')*F('1.36')*F('38.5')*root(30)/176
    a*=power(F('.456')*(42+F(7,6))-F('.064')*256-42)
    assert a<F(81,10**9)
    assert power(F('-.544'))*root((1+1/(42+F(7,6)))**3)<F('.72')
    assert F(81,10**9)/F('.28')<F(29,10**8)
    beta=F(2,3)-F('.392')-F(1,40)
    assert beta>F(1,8) and F(1,29)+F('1.25')<F('1.3')
    b=56*384*F('1.36')*F('1.3')*14*F('3.4')*(21*F('1.36'))**4
    b*=power(F(1,18)-256*beta)
    assert b<F(8,10**8) and F(37,10**8)*2**21<1
    print('poles type 0,1 ceil x2^48, combined limit',ceil(a/F('.28')*2**48),ceil(b*2**48),2**27)
    u=F(1,6)
    assert 1+hi/2<176*F('.008') and F('.244')<r*r
    assert (F(1,4)-u/2)*(F('.8')+3*u)+F('.244')*(3*u-F('.008'))**2>F(1,4)
    assert F('-.4')+F('.75')-3*u+F('.244')*6*(3*u-F('.008'))>0
    assert F('.244')*9>F('1.5')
    assert F(256)*(F(1,4)-F(1,40))>57
    pp=2*56*6*80*5*2*14*F(21**6,2**57)*(1+F(7,4)**12)/29**12
    assert pp*2**56<1
    print('unsubtracted powers x2^72 ceil, limit',ceil(pp*2**72),2**16)


def interval_grid():
    samples=shifts=0
    for i in range(101):
        S=F(1,6)+F(i,120)
        for scale in (176,177,256,65536,2**40):
            x=F(scale)
            s=S*x
            w=F('.4')*x+F('1.5')*s
            r=F(1,2)-F('.8')/x
            T2=x*x+(w/r)**2
            assert (2*w)**2<T2
            assert (r*r+F(1,4))*T2 < (w+F('.436')*x+F('.456')*s)**2
            for j in range(21):
                z=x+(2*w-x)*j/20
                assert r*r*(T2-z*z)>=(w-(z-x)/2)**2
                samples+=1
            for j in (0,1,5,20,100):
                z=3*s-1-F('.693148')/2+j*x
                assert x/2+r*r*(z*z-x*x)/(2*w)>=s/2+x/4
                shifts+=1
    print('interval, powers tests',samples,shifts)


def labels():
    labels=rows=0
    taken=[0]*4
    paid=[0]*4
    saved=[0]*4
    for p in fk.primes_upto(2**17):
        if p<=5 or p%4!=3:
            continue
        M=(p-1)//2
        h,g=fk.order(9,p),fk.order(25,p)
        D=lcm(h,g)
        m=M//D
        act=[int(pow(t,M,p)==p-1) for t in (1,5,3,15)]
        labels+=1
        for d in divisors(D):
            if d*d>D or any(v>=2 for v in fk.factorize(d).values()):
                continue
            a=m*d
            assert M%a==0
            b1,b3,b5,b15=[int(M%lcm(a,t)==0) for t in (1,3,5,15)]
            mask=[0,b1-b5,b3,b1-b5+b15]
            assert all(v<=u<=1 for v,u in zip(act,mask)) and mask[2]==act[2]
            for c in range(4):
                taken[c]+=act[c]
                paid[c]+=mask[c]
                saved[c]+=1-mask[c]
            rows+=1
    assert min(saved)>0
    print('inert primes, scaled zero rows',labels,rows)
    print('truth',*taken,'mask',*paid,'removed',*saved)
    n=cases=0
    for a in range(3,150,2):
        def phi(v):
            return sum(gcd(i,v)==1 for i in range(1,v+1))
        t0,t1,t2,t3=[F(phi(a),phi(lcm(a,e))) for e in (1,3,5,15)]
        assert 0<=t0-t2<=t0-t2+t3<=1 and 0<t1<=1
        n+=1
        for p in fk.primes_upto(1999):
            if gcd(p,30*a)>1:
                continue
            for k in range(1,14):
                if pow(p,k,a)!=1 or pow(p,k,4)!=3:
                    continue
                assert k%2==1
                b1,b3,b5,b15=[int(pow(p,k,lcm(a,t))==1) for t in (1,3,5,15)]
                assert (b1,b15)==(1,b3*b5)
                assert b1-b5+b15 in (0,1)
                cases+=1
    print('pole ratios, power cases',n,cases)


if __name__=='__main__':
    constants()
    interval_grid()
    labels()
    print('PASS')

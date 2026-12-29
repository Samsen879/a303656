"""Here: python3 -I -B -S code/shifttolerance.py | cmp - code/receipts/shifttolerance.txt"""
from fractions import Fraction as F
from math import sin,pi,fsum,log,sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import fac,divisors,fk

def slopes():
    for b in [128,129,192,256,512,1024]:
        Y=1<<b
        sy=1<<(b//2)
        assert (1+F(1,b))**16<2
        assert (1<<22)*b**8<=Y*Y
        assert F(7,6)*(1+F(11,10)/((b-1)*F(69,100)))/4<F('.32')
        # Error budgets from (2357), (2631), (2633), (2634), (2636).
        assert (2*(2*b+1)*5*(1<<18)*b*b)<Y
        assert 8*(4*b+4096*b)*Y**5 < (2*Y)**40
        assert 4096*Y**3*2*Y**2*2 < (2*Y)**40
        assert 3*F(1,Y**21)<F(1,Y**20)
        assert (b-1)*F('.69')*Y**19>8
        assert Y>256*b and 64+F(64*b,Y**18)<Y
        assert F(69,240)-F(20,384)-F(4*b,Y**24)>F(1,5)
        assert F(20,384)+F(3,2)*F(132,100)*b+F(1,Y**23)<3*b
        assert F(1,640)-F(3*b**4,sy)-F(40*b**5,Y**5)-F(2*b**3,Y**24)>F(1,1024)
        assert (1<<14)*b**4<sy
        assert 81*(1<<14)+1<1<<21
        assert 16-F(3,Y**19)>10*F(3,2)
        assert (b-1)*F(69,100)>F(b,2)
    print('constants',6,'PASS')

def matrix():
    # Two equal and opposite Fourier masses at 0 and pi. For this check
    # u(0)=1,u(pi)=-1. Each mask is a single arc about the indicated point.
    tests=0
    for b in [4,7,11,17]:
        for n in [24,33,48,64]:
            R=b*(n-1)+1
            w=32/n
            assert 2*w<pi
            v=[1]
            for _ in range(b):
                x=[0]*(len(v)+n);s=0
                for j in range(len(x)-1):
                    if j<len(v):s+=v[j]
                    if j>=n:s-=v[j-n]
                    x[j]=s
                v=x[:-1]
            assert len(v)==R and sum(v)==n**b and max(v)<=n**(b-1)
            v=[x/n**(b-1) for x in v]
            lag=[fsum(x*y for x,y in zip(v,v[k:])) for k in range(R)]
            star=lag[0]
            assert n*n/R<=star<=n
            trace=star*w/(16*pi)
            assert 0<trace<2
            alpha=star/(16*R)
            for sign in [1,-1]:
                # Traces by lag sums against the Toeplitz matrix of the mask.
                t=[w/pi]+[sign**k*sin(w*k)/(pi*k) for k in range(1,R)]
                weights=[1]+[-lag[k]*t[k]/(8*(R-trace)) for k in range(1,R)]
                assert sum(a*a for a in weights[1:])<=4/(R-2)
                dots=[fsum(y*(e**k) for k,y in enumerate(weights)) for e in [1,-1]]
                # Compare to the ideal value at each center using the explicit tail (2635).
                for e,z in zip([1,-1],dots):
                    guess=(1-alpha*int(sign==e))/(1-trace/R)
                    assert abs(z-guess)<alpha*64*(1/64)**b+3e-12
                    assert 0<z<R/(R-2)
                assert sign*(dots[1]-dots[0])>alpha*.99
                tests+=2
    print('two-atom masks',tests,'PASS')

def tiny():
    count=hit=split=extra=multiple=0
    for p in range((1<<15)+3,(1<<17)+1,4):
        if not fk.is_inert(p):continue
        m=p//2
        h,g=fk.periods(p)
        d=divisors(m)
        for a in d:
            assert (pow(9,m//a,p)==1)==(m//h%a==0)
            assert (pow(25,m//a,p)==1)==(m//g%a==0)
        split+=len(d)**2
        # Check the upper envelope for prime powers which can alias the central bit.
        marked=0
        for s,e in fac(m).items():
            w=m//s**e
            k=s
            while 4*k<=3*p:k*=s
            if 3*k<4*p and (k-1)%w==0:marked+=1
            extra+=1
        value=sum(log(s)/(s-1)for s in fac(m))
        assert value<=(log(m)+log(3))/4+1e-10
        assert sqrt(4/3)*value/log(p)<.32
        hit+=marked>0;multiple+=marked>1;count+=1
    print('primes',count,'rows',split,'factors',extra,'with roots',hit,'multiple',multiple)
    # Direct divisibility tests in one finite inert window, with large moduli
    # used only for local checks and never for the numerical zero-set bounds.
    ucount=events=0
    while ucount<80:
        p0=2**31+3+4*events;events+=1
        if not fk.is_inert(p0):continue
        mm=p0//2
        h,g=fk.periods(p0)
        for t in divisors(mm):
            assert ((pow(9,mm//t,p0),pow(25,mm//t,p0))==(1,1))==(mm//h%t==mm//g%t==0)
        ucount+=1
    print('larger primes',ucount,'positions',events,'PASS')

if __name__=='__main__':
    slopes()
    matrix()
    tiny()
    print('PASS')

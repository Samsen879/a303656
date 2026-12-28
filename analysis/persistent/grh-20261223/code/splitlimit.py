"""Here: python3 -I -B -S code/splitlimit.py | cmp - code/receipts/splitlimit.txt"""
from fractions import Fraction as F
from math import ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import fk,floorroot
Z=10**14
def up(x):
    return F(ceil(x*Z),Z)
def logint(n):
    h=n.bit_length()-1
    t=F(n-(1<<h),n+(1<<h))
    assert 0<=t<F(1,3)
    return h*F(693148,10**6)+2*sum(t**(2*i+1)/(2*i+1) for i in range(15))+3*t**31
def prodtest(num,den,top):
    y=F(1)
    for q in fk.primes_upto(top)[1:]:
        d=floorroot(q**num*Z**den,den)
        assert d**den<=q**num*Z**den<(d+1)**den
        y=up(y*(1+2*(F(4,3) if q<=31 else 2)*F(q,q-1)*Z/(d-Z)))
    assert F(top,top-1)*F(top,top-1)<F(41,40)
    # exponent sigma>1, use the integral of x^(-sigma) over x>=top
    a=F(41,10)*den*Z/((num-den)*floorroot(top**(num-den)*Z**den,den))
    assert a<F(1)
    w=up(y*(1+a+a*a/2+a**3/(6*(1-a))))
    print('k Euler',num,den,'cut',top,'partial tail-log total x1e10',*(ceil(x*10**10) for x in (y,a,w)))
    return w
def main():
    primes=fk.primes_upto(31)
    a=prod(1+F(1,3*(p-1)) for p in primes[1:])
    density=prod(F(p-1,p) for p in primes)
    logs=sum(logint(p)/(p-1) for p in primes)
    assert len(primes)==11 and logs<F('3.15') and a<F('1.531') and a*density<F('.234')
    V=F('.693147')*256
    R=prod(primes)
    b=2**11*F(R,2**256)
    assert b<F('.001')
    q=a/V+a*density*F(31,30)*(1+(1+logs+b)/V)
    assert q<F('.26')
    print('d factor W small-product small J log-shift full x1e10',R,*(ceil(t*10**10) for t in (a,a*density,logs,q)))
    assert prodtest(3,2,20000)<F('5.5')
    assert prodtest(4,3,20000)<18
    assert 225**6<1<<47 and F('1.123')**6>2
    assert F('1.296')*F('1.5')<2 and F('1.296')*F('1.75')<F('2.3')
    v=F('1.123')*(F('.64804')*F('5.5')+2*F(18,225))
    assert 11**3>1024 and 2*F('2.1')**3<32
    z=11*F('2.3')*18
    m=F('.26')*F('.694')/2*(v+z/2**42)
    price=5*m*F(2**256,2**256-1)
    assert price<F('1.89') and m<F('.378')
    print('factors x1e12',*(ceil(t*10**12) for t in (v,z,m,price)))
    # Bound 2^{-256/18} and 2^{-1/18} from above.
    for r in [18,19,20]:
        step=F(1+floorroot((Z**r)//2,r),Z)
        assert 2*step**r>1
        for f in (F('1.89'),F(2)):
            total=f*step**256/(1-step)
            if r==18:assert total<F('.002771')
            print('r',r,'unit',f,'step cost x1e12',ceil(step*10**12),ceil(total*10**12))
    c0=F(2**256,2**256-1)
    a=(F(1,2**256)+F('.70112'))/F('.693147')/2**28+F('4.442')*11/54
    assert a<F('.92') and F('.92')*F('.378')+F(1,4)<F('.6')
    assert 960<3*256*2 and F(11,18)+F(1,256)<F('.616')
    a=(F(1,2**256)+F('.70112'))/F('.693147')/2**28+F('4.442')*F('.616')/3
    assert a<F('.92')
    step=F(1+floorroot((Z**18)//2,18),Z)
    upper=c0*step**256/(1-step)
    assert F(5,2)*upper<F('.003463')
    assert F(3)*upper<F('.004156')
    assert F('0.09')+F('.004156')<F('.0943')
    print('low ratio x1e10',ceil(a*10**10),'charges x1e12',
          *(ceil(upper*v*10**12) for v in (F(5,2),F(3))))
if __name__=='__main__':main()

"""Here: python3 -I -B -S code/sixteen.py"""
from math import gcd,prod
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,expbounds,einbounds
from complement import loghi,loglo
from balance import prime

def parameters():
    V=10**15;P=V+1
    b=F(21,10);eta=F(38,1000);beta=19
    s=F(1,15);assert 2**16< b**15
    r=eta*beta-(1-eta)*loghi(b)
    assert r>F(8,1000)
    assert 16*expbounds(beta)[1]<5*eta*V
    assert einbounds(19)[1]<10**7
    second=2*loghi(b)+loghi(1+1/r)+beta+F(8,5)*b*(1+10**7)
    assert 9*b+loghi(8)+max(53*loghi(b),second)<5*10**7
    assert 2*b-1-120*s<-4 and 5*10**7-8*10**8*s<-20
    assert 28+8*10**8+140*loghi(P)<eta*V/4
    assert loghi(16)+4/eta*loghi(2)+F(5,4)*8*10**8+7<F(2*10**10,12)
    assert 2*10**10+10**4*loghi(P)<F(V,40000)
    assert 10**4>12*155 and 2*10**10>10**9 and 10**4>120
    assert F(231,1000)-F(3,13)>loghi(P)/V
    assert 400*(1+2+90)<10**12
    assert F(8,3)*(expbounds(-20)[1]+54*expbounds(-28)[1])<F(1,10**7)
    assert F(8,3)*(210+42)<10**12
    assert 4*(F(1,10**7)+1)/(V-1)**3<F(1,10**36)
    assert 4/(V-1)**3<F(1,10**30)
    print('parameters, tau and geometric tails PASS')
def powers():
    q=F(49,1000)
    for t in (F(0),F(1,40000)):
        for a in (F(115,1000),F(231,1000)):
            assert a>2*t and 2*a+t<F(1,2)
            assert F(1,4)-F(13,2)*t>a
            assert F(3,4)*a-F(1,8)+12*t<q
            assert F(1,6)+F(3,2)*a+F(11,3)*t-q/3<F(1,2)-3*t
        assert (F(1,2)-q-t)/2>F(225,1000)
        for a in (F(225,1000),F(231,1000)):
            g=F(1,2)-2*a-t
            assert g-t>F(379,10000)
            assert q-g+t<g-t
            assert 5*q<F(1,2)-a-t
            lo=(1+a)/2-2*t;hi=(1+a)/2+t
            assert 5*lo/13>a+t
            assert 6*hi/14<F(1,2)-a-t
            assert 7*(g-t)>a+t
            assert 6*lo/15>a+t and 7*hi/17<F(1,2)-a-t
            assert (15*(a+t)-5*lo)/10<F(4,100)
            assert a+t-5*lo/16<F(4,100)
            assert 6*F(4,100)-g<a
            assert F(4,100)-g+t<g
    print('q, direct and added moduli, six + sixteen endpoints PASS')

def mixed():
    # Check extremes of each fixed number of factors, sufficient for all products.
    X=1<<(26*61);Q=F(11,10)
    L=[];k=(1<<21)-8000
    for _ in range(26):
        p=prime(k);L.append(p);k=(p>>40)+2
    assert L==sorted(set(L))
    count=0
    for i in range(26):
        s=L[i:]+L[:i]
        A=prod(s[:6]);B=prod(s[6:22]);q=max(L);M=prod(s)
        assert 2*M>X>M and q**1000<X**49
        assert A**13*Q**39>X**3 and A*X/Q**2<B*B<A*X*Q**2
        assert max(s[6:22])<min(s[:6])*Q
        for j in range(23):
            d=sorted(s[:22])
            small=prod(d[:j]);big=prod(d[22-j:])
            if j<=6:assert big<A*Q
            else:assert (small*A*Q)**2>X
            count+=2
    print('scaled panels',len(L),'mixed extrema',count)

def rows():
    # Actual powers of 61-bit primes. Exact W^3, no floating comparisons.
    Y=1<<610;Q=F(11,10)
    ps=[prime((1<<21)-17000+1230*i) for i in range(10)]
    q=max(ps);M=prod(ps)
    assert ps==sorted(set(ps)) and M<Y<2*M and q**1000>Y**49
    counts=Counter()
    for k in range(10):
        u=ps[k:]+ps[:k]
        A=prod(u[:2]);B=prod(u[2:8]);n=prod(u[8:])
        for mask in range(512):
            d=prod(p for i,p in enumerate(ps[:9]) if mask>>i&1)
            v=gcd(d,n);h=gcd(d,B);f=gcd(d,A);e=h*f
            assert d==e*v
            W3=A**3*min(F(1,d*f*f),max(F(1,h**3),F(n,d*h)))
            if W3*Q**18<=q**3:
                counts['direct']+=1
                continue
            assert d**6*W3**2*Q**18<=Y**3
            st=e*q if A*B%q==0 else e
            z=1;i=0
            for p in u[:8]:
                if W3*Q**9<=(q*st*z)**3:break
                if st%p:z*=p;i+=1
            assert W3*Q**9<=(q*st*z)**3 and A*B%(st*z)==0
            assert (d*z)**6*W3**2*Q**18<=Y**3
            counts[i]+=1
    print('rows',sum(counts.values()),dict(counts))
    assert len(counts)==4
if __name__=='__main__':parameters();powers();mixed();rows()

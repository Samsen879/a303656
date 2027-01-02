"""Here: python3 -I -B -S code/ratiorows.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
from balance import prime

def constants():
    for t in [F(0),F(1,10**6)]:
        al=F(1,5)-3*t;ah=F(225,1000)
        assert F(2222,10000)<F(2,9)-6*t<ah-t/10**7
        for a in (al,ah):
            g=F(1,2)-2*a-t
            assert g>2*t
            assert t+2*F(9,100)<(1+a)/2-t
            assert F(27,100)<F(1,2)-a-t
            assert F(9,100)-g+t<g-t
            assert 5*(g-t)>a+t
            bl,bu=(1+a)/2-2*t,(1+a)/2+t
            assert 4*bl/10>a+t and 5*bu/12<F(1,2)-a-t
            assert (10*(a+t)-3*bl)/7<F(6,100)
            assert a+t-3*bl/11<F(6,100)
            assert 4*F(6,100)-g<a
            assert F(6,100)-g+t<g
            assert F(3,8)*((1+a)/2-2*t)>a+t
            assert F(4,9)*((1+a)/2+t)<F(1,2)-a-t
            assert F(9,100)>6*t
            assert 3*a+12*t-F(18,100)<F(1,2)-3*t
            assert F(1,6)+F(3,2)*a+F(11,3)*t-F(3,100)<F(1,2)-3*t
    assert 82**3>2*64**3 and 1+32+82<200
    assert 400*(1+2+90)<10**12 and 24<10**12
    print('lower bound on q, d and z ranges, costs PASS')

def project():
    cnt=Counter()
    for p in fk.inert_primes(7,160):
        h,g=fk.periods(p);M=p//2
        H,f=max(h,g),min(h,g);D=lcm(h,g)
        q=fk.top_prime(p);r=D
        while r%q==0:r//=q
        for parity in fk.CLASSES:
            hits={}
            for i in range(h):
                a=pow(3,parity[0]+2*i,p)
                for j in range(g):
                    z=(a+pow(5,parity[1]+2*j,p))%p
                    if z:hits.setdefault(z,[]).append((i,j) if H==h else (j,i))
            for d in divisors(r):
                a=gcd(d,H);b=gcd(d,f);v=gcd(H,f,d)
                assert a*b==d*v
                for pts in hits.values():
                    assert len(pts)<=f
                    cells=Counter((i%a,j%b) for i,j in pts)
                    sq=sum(k*k for k in cells.values())
                    # Exact integer form of I8, then the new relaxed bound.
                    off=sq-len(pts);u=64*(f//b-1)
                    assert (off**3*a<=u**3*H*f or off*a*p<=u*H*f)
                    excess=F(v*sq,f*f)-F(v,f)
                    assert excess<=0 or excess**3<=F(64**3*H,d*f*f) or excess<=F(64*H,d*p)
                    cnt['projections']+=1
                    cnt['off']+=off>0
                    cnt['fixed']+=b==f
    print('native',dict(cnt))

def rows():
    X=1<<610;Q=F(11,10)
    axis=[prime((1<<21)-33000+2800*i) for i in range(10)]
    assert sorted(set(axis))==axis
    q=axis[-1];M=prod(axis)
    assert M<X<2*M and q**100>X**9
    cnt=Counter()
    for k in range(10):
        t=axis[k:]+axis[:k]
        A=prod(t[:2]);B=prod(t[2:8]);n=prod(t[8:])
        assert X<A**5*Q**15 and A**9*Q**108<=X**2
        assert A*X/Q**2<B**2<A*X*Q**2
        assert q**2<A*Q**24
        for mask in range(256):
            h=prod(b for i,b in enumerate(t[:8]) if mask>>i&1)
            assert h<A*Q or (h*A*Q)**2>X
        for mask in range(512):
            d=prod(b for i,b in enumerate(axis[:9]) if mask>>i&1)
            v=gcd(d,n);e=d//v
            if A**3*Q**18<=d*q**3:
                cnt['direct']+=1;continue
            assert A**6*d**4*Q**18<=X**3
            z=1;extra=0
            start=e*q if A*B%q==0 else e
            assert n%(q*v if start==e else v)==0
            for ell in t[:8]:
                if A**3*Q**9<=d*(q*start*z)**3:break
                if start%ell:z*=ell;extra+=1
            assert (A*B)%(start*z)==0
            assert A**3*Q**9<=d*(q*start*z)**3
            assert A**6*d**4*z**6*Q**18<=X**3
            cnt[extra]+=1
    assert cnt[0] and cnt[1] and cnt[2] and cnt['direct']
    print('scaled panels',len(axis),'rows',sum(cnt.values()),dict(cnt))
def shape():
    X=1<<(18*61);Q=F(11,10)
    # Four factors in A, eleven in B, plus three other factors.
    ps=[prime((1<<21)-15000+740*i) for i in range(18)]
    assert ps==sorted(set(ps))
    cnt=0
    for k in range(18):
        t=ps[k:]+ps[:k]
        A=prod(t[:4]);B=prod(t[4:15]);q=max(t);M=prod(t)
        assert M<X<2*M and q**100<X**9
        assert A**9*Q**54>X**2 and A*X/Q**2<B*B<A*X*Q**2
        assert max(t[4:15])<Q*min(t[:4])
        for mask in range(1<<15):
            h=prod(p for i,p in enumerate(t[:15]) if mask>>i&1)
            assert h<A*Q or (h*A*Q)**2>X
            cnt+=1
    print('scaled 4+11 mixed divisors',cnt)
if __name__=='__main__':constants();project();rows();shape()

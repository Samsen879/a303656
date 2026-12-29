"""Here: python3 -I -B -S code/crosscounts.py | cmp - code/receipts/crosscounts.txt"""
from fractions import Fraction as F
from math import prod,ceil,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from splitvariance import fk,logbounds
from ordscale import floorroot

def constants():
    l,u=logbounds(2)
    assert F('.693')<l<u<F('.6932')
    assert F(12,256*l)<F(5,73)
    assert 1-l/2+F(5,73)*u*u/4<F('.67')
    es=sum((F(1,prod(range(1,i+1))) for i in range(16)),F())
    e=F('2.718282')
    assert es+F(17,16*prod(range(1,17)))<e
    # product (1+(I^4-1)z)(1-z)^15 decreases on [0,1].
    primes=fk.primes_upto(4096)[1:]
    grid=1<<160;z=grid
    for p in primes:
        y=p**78<< (50*73)
        r=floorroot(y,73)
        assert r**73<=y<(r+1)**73
        q=F(1<<50,r+1)
        a=F(4,3)**4 if p<=31 else F(16)
        assert 1<a<=16
        z=ceil(z*(1+(a-1)*q)*(1-q)**15)
    C=F(z,grid)
    high=C*e**12*(F('.6932')*256/24+F('.67'))**16/16
    low=18**4*prod(F(t,t-1) for t in primes if t<=31)
    P=(high+low)*(1+128*F('.6932'))
    upper=1+isqrt(isqrt(int(P)))
    assert P<upper**4 and upper<4000
    print('Euler small primes',len(primes),'factor x1e15',ceil(C*10**15),'low,high up',ceil(low),ceil(high))
    print('combined root up',upper)
    for a,b in [(16,68),(14,50),(12,30)]:
        t=F(a,2)-F(17,4)
        assert t>1
        charge=10*upper*F(2)**((b-8*a)//2)*(1+256/(t-1))
        assert (b-8*a)%2==0 and charge<F('.0043')
        print('power,scale, series exponent, total up x1e15',a,b,t,ceil(charge*10**15))
def trials():
    from collections import Counter
    from itertools import product
    # Test both inequalities including weights depending on the actual pair.
    edges=[(c,d) for c in (1,3,5,7) for d in (5,7,9,11,13,21,33,35,41) if 25<=c*d<50]
    assert len(edges)<=15
    S=1<<80
    tests=0;strict=0
    for choices in product((0,1),repeat=len(edges)):
        t=Counter();r=Counter();b=Counter()
        for v,(c,d) in zip(choices,edges):
            if not v:continue
            t[c,d]=w=1+(c+d*d)%5
            r[c]+=w;b[d]+=w
        def L(d):return 1+d%6
        if not t:continue
        T=sum(L(d)*v for (c,d),v in t.items())
        H=sum(v*isqrt(S*S*r[c]*b[d]) for (c,d),v in t.items())
        # For aligned vectors (2012) has equality even with irrational summands.
        V=sum(z*z for z in r.values())*sum(z*z for z in b.values())
        assert H*H<=V*S*S
        if len({F(r[c],b[d]) for c,d in t})!=1:
            strict+=1;assert (H+sum(t.values()))**2<V*S*S
        else:
            assert V*S*S<=(H+sum(t.values()))**2
        assert S*S*T**4<=50*H**2*sum(F(1,c) for c in r)*sum(F(L(d)**4,d) for d in b)
        tests+=1
    print('edge checks',len(edges),tests,strict,'PASS')
def obstruction():
    a,b,q=map(F,('.455','.545','.0452'))
    assert 2*a+(3*b-a)/2==F('1.5')
    assert 2*a+(3*b-a+q)/2==F('1.5226')
    assert F('1.5226')-F('1.522')>F(1,10**6)
    print('two moments PASS')
if __name__=='__main__':constants();trials();obstruction()

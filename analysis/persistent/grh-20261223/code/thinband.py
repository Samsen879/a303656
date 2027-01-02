"""Here: python3 -I -B -S code/thinband.py | cmp - code/receipts/thinband.txt"""
from fractions import Fraction as F
from math import gcd,lcm
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,divisors,fk,logbounds

def budget():
    # The smallest V is larger than 2^1024. Scalar comparisons involving
    # a power of V use log V / V decreasing; those involving U use U>=700.
    assert 10000*1024 < F('.00001')*2**1024
    assert 2**2000>20020 and 15*2**20000 < F('.00005')*2**20020
    assert 7*2**64 < F('.001')*2**1024
    assert 2+F(2,3)<3 and 4/F('.445')<9
    assert F('.1101')+F('.4448')+F('.00001')==F('.55491')
    assert F('.445')*F('2.3')>F('1.01')
    assert F('.445')*2-F('.5')==F('.39')
    assert F('.445')+F('.113')<F('.559')
    assert F('.5')-F('.388')==F('.112')
    assert F('.43')+F('.388')-2*F('.389')==F('.04')
    assert F('.43')-F('.445')==F('-.015')
    assert F('.5')-F('.1101')==F('.3899')
    assert F('.445')-F('.388')==F('.057')
    assert F('.86')-F('.113')>F('.388')
    assert logbounds(7)[0]*10>4*F('2.3')
    assert 2*F('.445')-F('.5')-F('.388')>F('.001')
    assert F(72*4096,700**3)<F('.001')
    assert F(1,6)-F(8,1024)-F(8,10**6)-F('.001')>F('.15')>F(44,7*48)
    assert F(1,48)-F(1,1000)>F(1,60)
    assert F('.445')*F(15,16)-F('.388')>F('.029')
    assert F('.445')*F('.999')-F('.388')>F('.056')
    assert 7*2**64<2**1024//64
    assert (F(29999,30000)**20000)*2>1
    assert (F(127,128)**64)*2>1
    print('concentration exponent x1e4, lost panel x1e5, log term ratio x1e9 up',
          400,55491,(72*4096*10**9+700**3-1)//700**3)

@lru_cache(None)
def phi(n):
    return sum(1 for a in range(n) if gcd(n,a)==1)

@lru_cache(None)
def dv(n):
    return tuple(x for x in divisors(n) if x%4!=2)

@lru_cache(None)
def power(n,p):
    k=1
    while n%p==0:
        k*=p;n//=p
    return k

@lru_cache(None)
def scale(n,t):
    assert n%t==0 and t%2 and n%4!=2
    z=1
    for p in fac(n):
        q=power(n,p)
        if p==2:z*=q//4
        elif t%q==0:z*=phi(q)
        else:z*=phi(q)-phi(q//p)
    assert z>0
    assert sum(scale0(m,t) for m in dv(n) if m%t==0)==phi(n)
    return z

@lru_cache(None)
def scale0(n,t):
    return phi(n)-sum(scale0(m,t) for m in dv(n) if m<n and m%t==0)

def inversion():
    rows=terms=steps=0
    max_loss=F(0)
    for n in range(1,513):
        if n%4==2:continue
        odd=[x for x in dv(n) if x%2]
        for u,v in product(odd,repeat=2):
            t=lcm(u,v)
            D=u*v*scale(n,t)
            assert D==u*v*scale0(n,t)
            assert sum(u*v*scale(m,t) for m in dv(n) if m%t==0)==u*v*phi(n)
            total=0
            loss={p:0 for p in fac(n)}
            for a,b in product(dv(u),dv(v)):
                c=lcm(a,b)
                w=0
                for m in dv(n):
                    if m%c or lcm(t,m)!=n:continue
                    wt=phi(a)*phi(b)*scale(m,c)
                    for p in loss:
                        if m%power(n,p):loss[p]+=wt
                    terms+=1
                    w+=wt
                assert w==phi(a)*phi(b)*scale(n,t)
                total+=w
            assert total==D
            for p,z in loss.items():
                assert p*z<=D and (p!=2 or z==0)
                max_loss=max(max_loss,F(z,D))
                steps+=1
            rows+=1
    print('inversion: n,u,v; sublayers; prime checks; max loss',rows,terms,steps,max_loss)

def local():
    counts=[0]*8
    for p in fk.primes_upto(1<<17):
        if p<=5:continue
        counts[0]+=1
        def order(a):
            x=p-1
            for q in fac(x):
                while x%q==0 and pow(a,x//q,p)==1:x//=q
            return x
        h,g=order(9),order(25)
        if p%4==3:
            assert (h,g)==fk.periods(p)
            counts[1]+=1
        # Model simultaneous eligible factors and one common thinning coin.
        delta=[s for s in fac(p-1) if 7<=s<=97 and (p-1)%(s*s)]
        eligible={s for s in delta if (p-1)//h%s==0 or (p-1)//g%s==0}
        if not eligible:continue
        counts[2]+=1
        if len(eligible)>1:counts[3]+=1
        H,G=h,g
        for s in eligible:
            if (p-1)//h%s==0:H*=s
            if (p-1)//g%s==0:G*=s
        assert (p-1)%H==(p-1)%G==0 and H%h==G%g==0
        # Test every triple with modulus supported on those square-free
        # primes including uninvolved factors, and powers restoring a split.
        q=1
        for s in delta:q*=s
        for n in dv(q):
            for u,v in product(dv(n),repeat=2):
                touched=any(u%s==0 or v%s==0 for s in eligible)
                for b in [1,2,*eligible]:
                    m=p**b-1
                    before=m%(h*u)==m%(g*v)==0
                    assert before==(pow(9,m//u,p)==pow(25,m//v,p)==1)
                    after=m%(H*u)==m%(G*v)==0
                    assert not after or before
                    if b==1:
                        assert after==(before and not touched)
                        counts[4]+=1
                        if touched and before:counts[5]+=1
                        drop=before and touched
                    else:
                        counts[6]+=1
                        if drop and after:counts[7]+=1
    assert min(counts)>0
    print('primes, inert, eligible, multiple eligible, first, removed, higher, restored',*counts)

if __name__=='__main__':
    budget()
    inversion()
    local()

"""Here: python3 -I -B -S code/outsiderad.py"""
from collections import Counter,defaultdict
from functools import lru_cache
from fractions import Fraction as F
from math import prod,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors
from lowkernel import inflation
from directiongap import square
d=F

def constants():
    j=2**262;L=262
    b=L-9-L.bit_length()
    e=d(1,2**100)
    assert 2**b*512*(L+1)<=j and b==244
    assert d((L+40)*2*2**131+10000*(L+1),j)<e
    assert d(1,2**15)+e<d('.000031')
    assert 1+8/d('.69')<14
    assert 23+8*2**40/(d('.69')*j)<32
    assert 13*12<9000 and 8192+512==8704
    assert 2**13/d('.69')+19<2**14 and d('.415')+F(1,12)<d('.499')
    assert d(70*2**16,294*(j-1)**294)<F(1,2**500)
    assert d('.25')+e+(d('.25')+e+F(1,512))/(b-1)+2*e<d('.251037')
    assert d('.251037')-d('.248963')==d('.002074')
    assert 4*d('.002074')==d('.008296')
    assert d('.5')-e-d('.000031')>d('.499968')
    loss=(d('.201')+F(1,512))/(b-1)+2*e
    assert loss<d('.000836')
    assert d('.001462')-d('.000625')-e>loss
    assert d('.5')-2*d('.201')-d('.097163')-e>loss
    assert d('.1976')+d('.0043')>d('.201')+loss
    assert d('.5')-d('.101')-d('.151')>d('.201')+loss
    assert 3*d('.097163')>d('.200001') and 2*d('.097163')+d('.099')>d('.200001')
    assert d('.5')-d('.201')-e-d('.001462')>d('.297')
    assert 2*(d('.201')+d('.001462')+e)<d('.415')
    assert 2*(d('.1011')+d('.00084'))+d('.200001')<d('.415')
    cnt=0
    for i in range(1,5000):
        assert (255+i)*(1+i)<=i*(511+i)
        assert (i+1)**12<=(4095+i)*i**11
        cnt+=1
    print('constants PASS b',b,'loss scaled 1e12 up',int(loss*10**12)+1,'local ratios',cnt)

@lru_cache(maxsize=None)
def I(a):return inflation(a)
def radical(a,S=()):return prod(p for p in fac(a) if p not in S)

def budget(T=500):
    c=Counter();norms=defaultdict(F)
    for a1 in range(1,T+1,2):
        S=set(fac(5*a1+6))
        for a2 in range(1,T+1,2):
            w=I(a1)*I(a2)/(radical(a1)*radical(a2,S))
            c['box']+=1
            if a1*a2<=T:
                norms[a1*a2]+=w
                c['overlap']+=gcd(a1,a2)>1
                c['charged']+=1
                assert I(a1*a2)<=I(a1)*I(a2)
        c['all']+=sum(I(a1)*I(a2)/(radical(a1)*radical(a2,S)) for a2 in range(1,T+1,2))
    assert sum(norms.values())<c['all']
    del c['all']
    for a in range(1,T+1,2):
        for u in divisors(a):
            v=a//u
            assert norms[a]>=I(a)/(radical(u)*radical(v,set(fac(5*u+6))))
    print('priors',sorted(c.items()))

def sample(limit=100000):
    c=Counter();buckets=defaultdict(list)
    for p in fk.inert_primes(7,limit):
        M=(p-1)//2;h,g=fk.periods(p)
        A,B=M//h,M//g
        n=gcd(h,g);D=lcm(h,g);C=M//D
        q=fk.top_prime(p);Q=q**fac(D)[q];r=D//Q
        c['labels']+=1
        K=gcd(D//n,r)
        for t in divisors(K*square(r//K)):
            u=gcd(K,t);v=t//u
            a=Q*v*v
            assert M%(u*a)==0 and max(fac(a))==q and a%radical(a)==0
            assert a//radical(a)>=Q//q*v
            assert lcm(gcd(A//C,u),gcd(B//C,u))==u
            assert pow(9,(p-1)//gcd(A//C,u),p)==pow(25,(p-1)//gcd(B//C,u),p)==1
            c['mixed']+=1
        for u in divisors(A):
            for v in divisors(B):
                m=lcm(u,v);H=u*v
                assert M%(n*m)==0
                assert pow(9,(p-1)//u,p)==pow(25,(p-1)//v,p)==1
                if m<=19:
                    W={(i*(m//u),t*(m//v)) for i in range(u) for t in range(v)}
                    assert len(W)==H and all(pow(9,i*(p-1)//m,p)*pow(25,t*(p-1)//m,p)%p==1 for i,t in W)
                    c['groups']+=1
                S=set(fac(7*m+2))
                bad=prod(l**f for l,f in fac(n).items() if l in S or f>=2)
                assert bad//radical(bad,S)==n//radical(n,S)
                assert square(n)%radical(bad,S)==0
                c['bad']+=bad>1
                for a in set([1,n,bad]+[t**2 for t in divisors(square(n))]):
                    R=M//(m*a);assert R*m*a==M and I(D)<=I(m)*I(a)*I(R)
                    buckets[p.bit_length()-1,m,a,u,v].append(R)
                    c['overlap']+=gcd(a,m)>1
                    c['trials']+=1
                    c['Hsmall']+=(m*a*H)**200<=2**(83*(p.bit_length()-1))
    for (j,m,a,u,v),arr in buckets.items():
        X=1<<j
        assert len(arr)==len(set(arr)) and m*a*max(arr)<=X
        if len(arr)>1:
            c['multiple']+=1
        for R in arr:
            t=max((d for d in divisors(R) if d**12<=X),key=lambda d:len(divisors(d)))
            assert len(divisors(R))<=2**12*len(divisors(t))**12
    assert min(c['bad'],c['overlap'],c['Hsmall'])>0
    print('sample',limit,'buckets',len(buckets),sorted(c.items()))
if __name__=='__main__':
    constants()
    budget()
    sample()

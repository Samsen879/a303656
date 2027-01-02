"""Here: python3 -I -B -S code/complete.py code/receipts/complete_1_4201_3_251.csv"""
from collections import Counter
from math import gcd,lcm
from pathlib import Path
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import fk,fac

def generate(lo,hi,l,h):
    # Different recursion: choose the largest prime once, then every exponent
    # on the increasing list of all primes <=q. Lazy, no loop over the gap to hi.
    ps=fk.primes_upto(h)[1:]
    def powers(d,i,max_i):
        if i>max_i or ps[i]>hi//d:
            if d>lo:yield d
            return
        v=d
        while v<=hi:
            yield from powers(v,i+1,max_i)
            v*=ps[i]
    visited={}
    for i,q in enumerate(ps):
        if q<l:continue
        for d in powers(q,0,i):
            assert d not in visited and lo<d<=hi
            visited[d]=q
    return visited

def direct(d):
    a=(3**d+1 if d%3==0 else 9**d-1)
    b=(5**d-1 if d%5==0 else 25**d-1)
    m=gcd(a,b)
    m//=m&-m
    for l in fac(d):
        t=d//l
        if m==1:break
        f=gcd(pow(9,t,m)-1,pow(25,t,m)-1,m)
        while f>1:
            m//=f
            f=gcd(f,m)
    return m

def factors(d,m):
    # All prime divisors are 1 mod 2d, so no primality oracle is required.
    p=2*d+1
    while p*p<=m:
        assert p<1<<38
        if m%p==0:
            while m%p==0:m//=p
            yield p
        p+=2*d
    if m>1:yield m

def read(path):
    lo,hi,l,h=map(int,Path(path).stem.split('_')[1:])
    test=generate(lo,hi,l,h)
    r={}
    prev=0;real=set();out=[]
    lim=1<<38
    for row in csv.DictReader(open(path)):
        d,q,m=map(int,row.values())
        assert test[d]==q and d>prev and m>1 and m%(2*d)==1
        r[d]=m;prev=d
        for p in factors(d,m):
            assert p%(2*d)==1
            assert pow(9,d,p)==pow(25,d,p)==1
            assert all(pow(9,d//t,p)!=1 or pow(25,d//t,p)!=1 for t in fac(d))
            if p%4==3:
                assert p not in real
                assert fk.is_inert(p) and lcm(*fk.periods(p))==d
                real.add(p)
                if p>lim:out.append((p,d,q))
    print(lo,hi,l,h,'D',len(test),'sum',sum(test),'nonempty',len(r),
          'inert',len(real),'max prime',max(real,default=0),'extension',out)
    if hi<10000:
        assert test=={t:max(fac(t)) for t in range(lo+1,hi+1) if t%2 and l<=max(fac(t))<=h}
        assert all(direct(t)==r.get(t,1) for t in test)
        small={p for p in fk.inert_primes(7,100000) if lcm(*fk.periods(p)) in test}
        assert {p for p in real if p<=100000}==small
        print("enumeration <=100000",len(small))
    return test,r,out
if __name__=='__main__':
    for x in sys.argv[1:]:
        a,b,c=read(x)
        assert not c

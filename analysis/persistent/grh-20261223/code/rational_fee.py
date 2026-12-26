"""Here: python3 -I -B -S code/rational_fee.py"""
from math import prod,gcd,lcm
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
import random,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import fk,ds,price,invI,fac
from cost39 import cap
from needle import gamma16
@lru_cache(None)
def tag(d):
    q=max(fac(d));r=d//q**fac(d)[q]
    return q,r
def kappa(q):return F(4,3) if q<=31 else F(1)
def shape(p):return F(p*p-1,p*p-p-1)
def model(d,b=38):
    assert d>1 and d%2
    y=F(b,max(b,1+d.bit_length()))*min(F(1),F(d,2**(b-1)))
    return F('.0698')*y*prod(shape(p) for p in fac(d))
def cells(a):
    ans=Counter()
    for d,w in a.items():
        q,r=tag(d)
        v=F(w,d)/invI(r)
        for e in ds(r):ans[q,e]+=v
    return ans
def squared(a,pos):
    return sum(kappa(q)*price(e)*v*v for (q,e),v in a.items() if v>0 or not pos)
def slow(a):
    raw=positive=negative=F();s=0
    for q in sorted({tag(d)[0] for d in a}):
        rows=[(tag(d)[1],F(a[d],d)) for d in a if tag(d)[0]==q]
        for r,x in rows:
            for z,y in rows:
                raw+=kappa(q)*x*y*gcd(r,z)/invI(lcm(r,z));s+=1
        for e in {b for r,x in rows for b in ds(r)}:
            v=sum(x/invI(r) for r,x in rows if r%e==0)
            u=prod((p*invI(p)-1 if i==1 else (p**i-p**(i-1))*invI(p)) for p,i in fac(e).items())
            if v>0:positive+=kappa(q)*u*v*v
            else:negative+=kappa(q)*u*v*v
    assert raw==positive+negative
    return raw,positive,s

def compare(a):
    m=cells(a);y,h,k=slow(a)
    assert y==squared(m,False) and h==squared(m,True)
    print(len(a),'orders',len(m),'cells',k,'pairs raw and positive PASS')
def checks():
    assert F(3)**37>F(20,7)**38
    assert F(32,15)*2/F('.65')<8
    assert F(72,35)<F(32,15)
    for p in fk.primes_upto(30001)[1:]:
        assert shape(p)/invI(p)<=F(32,15)
    for p in (3,5,7,11,37,97,101,241):
        for h in range(1,60):
            d=p**h;b=d.bit_length()
            assert 2**(b-1)<d<2**b
            assert model(d)<=F('.0698')*shape(p)
    a={d:-model(d) for d in range(3,2048,2)}
    for p in fk.inert_primes(7,4096):
        h,g=fk.periods(p);d=lcm(h,g)
        a[d]+=F(d,max(h,g))
    compare(a)
    rng=random.Random(242)
    for d in a:a[d]=model(d)*F(rng.randint(-8,8),7)
    compare(a)
    # Test true labels with nontrivial high-order prices and references on either side of 2^37.
    w=Counter()
    for i in range(18,29):
        for j in range(1,7):
            d=3**i*5**j*7
            w[d]-=model(d)
    for p in (606131,608659,615343,1084103,1164811,2161279,2161927,244074908071,732224724211):
        h,g=fk.periods(p);d=lcm(h,g)
        z=cap(d,h,g)
        assert 16*z==gamma16(d,h,g)
        w[d]+=z
    compare(w)
    assert F(1,2**(38*2))<F(1,10**22)
    print('cutoff and local constants PASS')
if __name__=='__main__':checks()

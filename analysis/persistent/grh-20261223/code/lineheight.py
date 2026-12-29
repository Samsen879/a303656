"""Here: python3 -I -B -S code/lineheight.py | cmp - code/receipts/lineheight.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod,gcd,comb
from itertools import product,permutations,combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds

def directions(K):
    return [(u,v) for u in range(-K,K+1) for v in range(-K,K+1)
            if gcd(u,v)==1]

def mixed():
    # For each fixed direction enumerate all private offsets and shared
    # slopes. Compare support counting by killed primes and direct orders.
    base=(3,5,7,11)
    q=13
    labels=[]
    for k in (2,3,4):
        for support in combinations(base,k):
            r=prod(support)
            for j in (1,2):
                labels.append((r,support[0],j))
    orders=list(product(*(range(1,p) for p in base)))
    tested=qgone=retained=pairs=0
    for u,v in directions(4):
        cf=Counter()
        for slope in orders:
            s=dict(zip(base,slope))
            hits={j:set(p for p in base if (u+v*(s[p]+j))%p==0) for j in (0,1,2)}
            actual=Counter()
            for r,f,j in labels:
                t=sum((s[p] if p==f else s[p]+j)*(r//p)*pow(r//p,-1,p)
                      for p in base if r%p==0)%r
                d=r//gcd(r,u+v*t)
                assert r//d==prod(p for p in base if r%p==0 and p in hits[0 if p==f else j])
                cf[r,f,j,d]+=1
                actual[j,d]+=1
                tested+=1
            for (j,d),n in actual.items():
                assert n<=2**len(hits[0]|hits[j])
            if slope!=orders[0]:continue
            for r,f,j in labels[::2]:
                hist=Counter()
                for t0,t1 in permutations(range(1,q),2):
                    killed=int((u+v*t0)%q==0)+int((u+v*t1)%q==0)
                    assert killed<=1
                    hist[killed]+=1
                    qgone+=killed
                    retained+=2-killed
                assert F(hist[1],sum(hist.values()))<=F(4,q)
        for (r,f,j,d),n in cf.items():
            p=F(n,len(orders))
            exact=prod(F(sum(((u+v*(t+(j if b!=f else 0)))%b!=0)==(d%b==0)
                             for t in range(1,b)),b-1) for b in base if r%b==0)
            assert p==exact and p<=F(2**sum(r%b==0 for b in base)*d,r)
            pairs+=1
    print('shared sheets',len(orders),'directions',len(directions(4)),
          'orders',tested,'probabilities',pairs,'top absent present',qgone,retained)

def bounds():
    for a in (2**60,2**64,2**80,2**144):
        _,r=logbounds(a)
        assert ((3*r+20)/a+F(4,a**3)+F(1,a**20))**4*10000*a<1
        # Cheaper threshold than a in (2451).
        assert a>100200
        assert F(1,2)-F(1,100)>F(1,8)
    for b in range(1,100):
        beta=F(b,100);d=beta/100
        assert 1/(2-beta)>=F(1,2)+beta/4
        assert (F(1,2)-d)*(1-d)>=F(1,2)-F(3,2)*d
    h,_=logbounds(2)
    assert (h/4-F(1,16))/2>=F(1,32)
    assert h-F(1,4)>F(1,4)
    print('numerical inequalities 4 99 2')

def truncation():
    # Deliberately include a value larger than cap in each distribution.
    for k in range(1,7):
        law=Counter()
        for x in product((0,1,2,3,9),repeat=k):
            law[sum(min(t,3) for t in x)]+=1
        # Use numerator 2^{min(L,cap) / cap} <= 1 + min(L,cap) / cap.
        for a in (0,1,2,3,9):
            b=min(a,3)
            assert F(2)**b<=(1+F(b,3))**3
        assert sum(law.values())==5**k
        assert sum(n*t for t,n in law.items())==k*(1+2+3+3)*5**(k-1)
        for j in range(k+1):
            assert F(sum(n for t,n in law.items() if t>=3*j),5**k)*2**j<=F(8,5)**k
    print('capped sums',sum(5**k for k in range(1,7)))

if __name__=='__main__':
    bounds();truncation();mixed()
    print('PASS')

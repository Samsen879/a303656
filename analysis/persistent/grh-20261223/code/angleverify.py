"""Replay here: python3 -I -B -S code/angleverify.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import lcm,ceil
from functools import lru_cache
from pathlib import Path
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from front import booked,cuts
from moments import fk,fac

root=Path('code/receipts')
@lru_cache(None)
def base(p):
    assert p>10**7 and fk.is_inert(p)
    D=lcm(*fk.periods(p))
    return max(fac(D)),D

def same(p,D,l,w):
    assert 0<=w<=l and D%l==0
    i,k=(0,1) if w==l else (1,w)
    assert pow(9,i*(D//l),p)==pow(25,k*(D//l),p)

def direct(p,D,l):
    # Compare the relation by projecting the two powers simultaneously.
    L={pow(9,D//l*j,p):j for j in range(l)}
    if len(L)==1:
        assert pow(25,D//l,p)!=1
        return 0
    assert len(L)==l
    t=L[pow(25,D//l,p)]
    return pow(t,-1,l) if t else l

def parse(n,a,b,test,shadow=None):
    name=f'apairs_{n}_{a}_{b}'+('_test' if test else '')
    print(name)
    rows=iter(csv.reader(open(root/(name+'.csv'))))
    assert next(rows)==['pairs',*map(str,(n,a,b,int(test)))]
    hist=defaultdict(list)
    s=a;count=0
    T=Counter();H=Counter();raw=Counter();rat=F(0);wmax=set();orders=set()
    allrows=[];table={}
    expected=booked(n) if n>1 else None
    for u,*r in rows:
        v=list(map(int,r))
        if u=='detail':
            q,D,l,c,h,*items=v
            assert test and cuts[s]<=q<cuts[s+1] and 251<l<q and fk.is_prime(l)
            assert c>=2 and len(items)==2*c and (D,l) not in orders
            orders.add((D,l));count+=c
            primes=items[::2];lines=items[1::2]
            assert primes==sorted(set(primes)) and primes[-1]<=n<<31
            for p,j in zip(primes,lines):
                assert base(p)==(q,D)
                same(p,D,l,j)
            trials=0; y=0
            for i in range(c):
                for j in range(i):
                    trials+=1
                    if lines[i]==lines[j]:
                        y+=1
                        hist[q,D,primes[j],primes[i]].append((l,lines[i]))
            assert h==y and (n==1 or h>0)
            T[l]+=trials
            H[l]+=h
            if F(h,c)>rat:rat=F(h,c);wmax.clear()
            if F(h,c)==rat:wmax.add((h,c,D,l))
            continue
        assert a<=s<b and v[0]==s
        if shadow:assert v==shadow[(s,v[1] if u=='test' else 0)]
        if u=='test':
            _,l,x,y,p,t=v
            assert 251<l<cuts[s+1] and fk.is_prime(l) and 0<=y<=x and x>0
            if y:
                q,D=base(p)
                assert p<t<=n<<31 and base(t)==(q,D) and cuts[s]<=q<cuts[s+1] and l<q and D%l==0
                assert direct(p,D,l)==direct(t,D,l)
            else:assert p==t==0
            if test:
                assert H[l]==y
                if n==1: assert T[l]==x
            assert l not in raw
            raw[l]=(x,y);table[s,l]=v;continue
        assert u=='slice'
        _,labels,groups,d,rep,np,probed,both,ho,hit,most,h,c,D,l=v
        if expected:assert expected[s]==labels
        assert groups==sum(cuts[s]<=q<cuts[s+1] for q in fk.primes_upto(cuts[s+1]))
        assert labels>=d+rep and np>=labels-d>=rep>=probed>=ho
        assert 2<=most<=128 and np>=most*(most-1)//2
        assert sum(x for x,y in raw.values())==both and sum(y for x,y in raw.values())==hit
        assert hit>=ho>0 and F(h,c)==F(1,2) and D%l==0 and raw[l][1]>0
        if test:
            assert (h,c,D,l) in wmax and len(set(D for D,l in orders))==(probed if n==1 else ho)
            assert sum(H.values())==hit and sum(T.values())<=both
            if n==1:assert sum(T.values())==both
        pred=sum(F(x,l+1) for l,(x,y) in raw.items())
        allrows.append([labels,d,rep,np,probed,both,ho,hit,pred])
        print('row',s,*allrows[-1][:-1],most,'model x1e6 up',ceil(pred*10**6))
        table[s,0]=v;s+=1
        raw.clear();orders.clear();T.clear();H.clear();wmax.clear();rat=F(0)
    assert s==b and not raw and not orders
    sums=list(map(sum,zip(*allrows)))
    print('total',*sums[:-1],'model x1e6 up',ceil(sums[-1]*10**6))
    if test:
        assert len(set(D for q,D,p,t in hist))==sums[-3]
        assert sum(map(len,hist.values()))==sums[-2]
        print('detailed lines checked',count,'distinct colliding pairs',len(hist),'repeats',
              [(t,v) for t,v in hist.items() if len(v)>1])
    return table

if __name__=='__main__':
    parse(1,4,11,True)
    a=parse(2048,4,11,False)
    parse(2048,5,7,True,a)
    print('PASS primes independently checked',base.cache_info().currsize)

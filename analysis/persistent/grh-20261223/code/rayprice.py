"""Here: python3 -I -B -S code/rayprice.py | cmp - code/receipts/rayprice.txt"""
from collections import defaultdict
from itertools import combinations
from math import gcd
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from oneprice import check,read,extend,ds,fk,fac,invI,price,F,L,U,root,up,rootup,isqrt
from contextlib import redirect_stdout
from io import StringIO
from rarejoins import angle,common
@cache
def line(p,e):
    return tuple((l,*angle(p,l**i,l))for l,i in sorted(fac(e).items()))
def table(tags):
    items=sorted(tags,key=lambda p:(p.q,p.d,p.p))
    byq=defaultdict(list)
    loc={};weights=[];coef=[];cells=[];used=set()
    solo=0
    for p in items:
        q,d,r=p.q,p.d,p.r
        assert p.p not in used
        used.add(p.p)
        k=4 if q<=31 else 3
        a=F(L,d*invI(r))
        lo=a.numerator//a.denominator
        hi=up(a.numerator,a.denominator)
        assert 0<lo<=hi<=lo+1
        ids=[]
        for e in ds(r):
            key=q,e,line(p,e)
            i=loc.get(key)
            if i is None:
                i=loc[key]=len(coef)
                coef.append(price(e))
                weights.append(k)
            ids.append(i)
        z=sum(coef[i]for i in ids)
        assert z==U*r*invI(r)
        cells.append((lo,hi,k,z,ids))
        byq[q].append((p,set(ids)))
        solo+=min(5*k*lo,isqrt(3*k*z*lo*lo//U))
    pairs=used=0
    for v in byq.values():
        for (p,s),(t,w) in combinations(v,2):
            d=gcd(p.r,t.r)
            n=common(p,t,d)
            assert sum(coef[i]for i in s&w)==n*invI(n)*U
            pairs+=1;used+=int(n<d)
    print('pairs, strict',pairs,used,flush=True)
    return coef,weights,cells,solo
def main():
    tags=read(root/'rareclusters0_256.csv')
    with redirect_stdout(StringIO()):more=extend(tags)
    tags=tags+more
    print('column primes terms coordinates solo_lower joint_lower joint_upper gap sweeps x1e15')
    check('all',tags,table)
    for i,(a,b) in enumerate(fk.CLASSES):
        good=[p for p in tags if p.mask>>i&1]
        if not i:assert not good
        else:check(str(a)+str(b),good,table)
    print('PASS')
if __name__=='__main__':main()

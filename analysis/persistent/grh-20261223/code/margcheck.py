"""Here after bash code/rowcheck.sh: python3 -I -B -S code/margcheck.py"""
import csv,sys
from fractions import Fraction as F
from math import lcm,ceil,floor,prod,comb
from itertools import combinations
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gaptest import pi,Z,c,infl,pair
from margprice import load,norm,compute
from cost39 import fk,cap
def main():
    ref=load([256,257,0,3,3,0])
    with open('.work/rowcheck.csv') as file:
        rows=[tuple(map(int,row[1:])) for row in csv.reader(file) if row[0]=='p' and int(row[1])<3]
    N=M=B=0
    for t in ref:
        s,q,n,size,distinct,u,*r=t
        ps,L=norm(q);p0=F(4,3) if q<=31 else F(1)
        assert len(ps)==n
        data=Counter();Dset=Counter()
        for j,k,p,h,g in rows:
            if k!=q:continue
            assert j==s
            D=lcm(h,g);Dset[D]+=cap(D,h,g)
        assert len(Dset)==size==distinct
        N+=size
        cellprice=0
        for D,v in Dset.items():
            fs=fk.factorize(D)
            e=tuple(fs.get(l,0) for l in ps)
            x=prod(infl(l) for l,i in zip(ps,e) if i)
            low=high=1<<48
            for l in ps:
                low=floor(low*c(l,0));high=ceil(high*c(l,0))
            low//=q-1;high=ceil(F(high,q-1))
            for l,i in zip(ps,e):
                if not i:continue
                factor=(i+1+F(1,l-1))/c(l,0)
                low=floor(low*factor);high=ceil(high*factor)
            scale=F(2**24,D)*p0*x
            W=ceil(high*scale*v);lam=floor(low*scale)
            exact=L*(q-1)/q**fs[q]*prod(pi(l,i) for l,i in zip(ps,e))*2**72
            assert 0<lam<=exact<=W/v
            cellprice+=ceil(F(W**2,lam))
            data[e]+=W
        assert u==cellprice
        for d in range(4):
            f=j=0
            for T in combinations(range(n),d):
                M+=1
                hist=Counter()
                for i,m in data.items():hist[tuple(i[h] for h in T)]+=m
                f+=floor(sum(F(m*m)/prod(pi(ps[t],e) for t,e in zip(T,i)) for i,m in hist.items()))
                j+=floor(sum(F(m*b)*prod(pair(ps[t],e,v) for t,e,v in zip(T,i,g))
                                  for i,m in hist.items() for g,b in hist.items()))
                B+=len(hist)**2
            assert r[3*d:3*d+3]==[comb(n,d),f,j]
        compute(t,3)
    assert N==len(rows)
    print('points',N,'rounds',len(ref),'marginals',M,'ordered cells',B,'PASS')
if __name__=='__main__':main()

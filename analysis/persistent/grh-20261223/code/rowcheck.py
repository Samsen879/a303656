"""Here: bash code/rowcheck.sh"""
import csv,sys
from pathlib import Path
from math import prod,lcm
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import fk,cap,cuts,root

def infl(p):return F(4,3) if p<=31 else F(2)
def psi(b,x):return b*x*x if b*x<=1 else 2*x-1/b
@lru_cache(None)
def make(q):
    return prod((1+infl(l)/(l-1) for l in fk.primes_upto(q-1) if l>2),start=F(1,q-1))
def win(d,points,left):
    fs=fk.factorize(d);q=max(fs);del fs[q]
    b=make(q);weight=F(1,d)* (F(4,3) if q<=31 else 1)
    for l,e in fs.items():
        b*=(e+1+F(1,l-1))/(1+infl(l)/(l-1));weight*=infl(l)
    n=len(points);g=a=F(0);gs=[F(0)]*3;x=y=F(0)
    first=((left//(2*d))+1)//2
    for num,(p,h,u,j) in enumerate(sorted(points),1):
        c=p//2//d;t=cap(d,h,u)
        assert j==q and 2*c*d==p-1 and c%2==1
        g+=t;a+=F(d,max(h,u))
        for i,s in enumerate([1,31,127]):
            if c>s:gs[i]+=t
        i=(c+1)//2-first
        assert i>=num
        inc=psi(b,i)-psi(b,i-1)+2*(t-1)
        x+=inc
        if c>1:y+=inc
    return [weight*v for v in (b*n*n,b*g*g,b*a*a,psi(b,g),*(psi(b,t) for t in gs),x,y,psi(b,a))]
def test(name):
    head,*source=csv.reader(open(root/'row256_257_5.csv'))
    entries=defaultdict(list);count=0;total=0;extra=0
    lines=csv.reader(open(name));assert next(lines)==head==['row','256','257','5','42','72']
    for row in lines:
        if row[0]=='p':
            s,q,p,h,g=map(int,row[1:])
            assert s==count and cuts[s]<=q<cuts[s+1] and 256<<31<p<=257<<31 and p%4==3
            d=lcm(h,g)
            for r,a in ((9,h),(25,g)):
                assert pow(r,a,p)==1 and all(pow(r,a//l,p)!=1 for l in fk.factorize(a))
            entries[d].append((p,h,g,q))
            extra+=int(cap(d,h,g)>1)
            continue
        assert row==source[count]
        s,n,k,z,m,a,*r=map(int,row)
        assert s==count and a==extra and n==sum(map(len,entries.values())) and k==len(entries)
        assert m==max(map(len,entries.values()),default=0) and z==len({v[0][-1] for v in entries.values()})
        want=[F(0)]*10
        for d,v in entries.items():
            want=[l+u for l,u in zip(want,win(d,v,256<<31))]
        for i,v in enumerate(want):
            w=F(r[i],1<<72)
            assert v<=w<=v*(1+F(1,10**6))+F(n,1<<67),(s,i,v,w)
        print(s,n,k,z,m,a,'columns',len(want),'PASS')
        total+=n;count+=1;entries.clear();extra=0
    assert count==5 and not entries
    print('sample',total,'PASS')
if __name__=='__main__':test(sys.argv[1])

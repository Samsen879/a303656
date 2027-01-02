"""Here: bash code/widecheck.sh 1024 5"""
import sys
from pathlib import Path
from collections import defaultdict
from math import gcd
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import read,band,exact,fk
def test(name):
    path=Path(name)
    rows=path.read_text()
    i=rows.index('grid,')
    path=path.with_suffix('.csv')
    path.write_text(rows[i:])
    (lo,hi,start,_),sums,s,d=read(path)
    groups=defaultdict(list)
    for ln in rows[:i].strip().splitlines():
        p,q,h,g=map(int,ln.split(',')[1:])
        assert lo<p<=hi and p%4==3 and (p//2)%h==0 and (p//2)%g==0
        assert pow(9,h,p)==pow(25,g,p)==1
        for a,u in ((9,h),(25,g)):
            for l in fk.factorize(u):
                assert l<=q and pow(a,u//l,p)!=1
        assert h%q==0 or g%q==0
        groups[q].append((p,q,h,g))
    true=defaultdict(lambda:[0,F(0)])
    diag=defaultdict(lambda:[0,F(0)])
    high=0
    for q,r in groups.items():
        for x in r:
            p,_,h,g=x
            assert len(r)<=24
            k=band(q);a=int(p>1<<start)
            high+=a
            diag[k,a][0]+=1;diag[k,a][1]+=exact(x,x)
            for y in r:
                t,_,u,v=y
                b=int(t>1<<start)
                c=0 if h==g and u==v else (1 if h==g or u==v else (2 if h*v==g*u else 3))
                z=true[k,min(a,b),max(a,b),c]
                z[0]+=1;z[1]+=exact(x,y)
    for A,B in ((true,s),(diag,d)):
        assert A.keys()==B.keys()
        for k,(n,x) in A.items():
            m,l,h=B[k]
            assert n==m and l<=x<=h
    print('groups points new pairs cells',len(groups),sum(map(len,groups.values())),high,
          sum(len(r)**2 for r in groups.values()),len(s)+len(d),'PASS')
if __name__=='__main__':test(sys.argv[1])

"""Here: python3 -I -B -S code/crossref.py | cmp - code/receipts/crossref.txt"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt,lcm,gcd,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk,floorroot
from crosssum import verify,floor_sqrt

def calc(graph):
    a=Counter();b=Counter()
    for (i,j),w in graph.items():
        a[i]+=w;b[j]+=w
    x={i:1<<24 for i in a}
    def apply(z,trans):
        v=Counter()
        for (i,j),w in graph.items():
            if trans:i,j=j,i
            v[i]+=w*z[j]
        return v
    def cube(v):
        return {i:floorroot(t<<48,3) for i,t in v.items()}
    for _ in range(12):
        z=apply(cube(apply(x,True)),False)
        out={i:(a[i],x[i],z[i]) for i in a}
        x=cube(z)
    lo=0;hi=0
    for (i,j),w in graph.items():
        n=(a[i]*b[j])<<24
        lo+=w*isqrt(n)
        hi+=w*(isqrt(n-1)+1)
    l,h=verify(out.values())
    assert sum(graph.values())**4<=h*(1<<16)*len(a)*len(b)
    assert l*(1<<40)<=hi**2
    return out,lo,hi,l,h

def small():
    _,lo,hi,l,h=calc({(5,7):16,(5,9):16,(7,7):16})
    assert h*(1<<40)<lo**2
    print('3 edges 1e6 N2 vs M',floor_sqrt(l*10**12),floor_sqrt(h*10**12)+1,
          lo*10**6>>20,ceil(F(hi*10**6,1<<20)))
    for k in range(1,11):
        _,lo,hi,l,h=calc({(3,2*i+1):16 for i in range(1,k+1)})
        assert l<=k**3<=h and (lo**2<=k**3<<40<=hi**2)
    print('10 stars PASS')

def direct():
    ps=fk.inert_primes(10**7+1,2**24)
    graph={}
    large=high=multi=0
    for p in ps:
        M=(p-1)//2
        h,g=fk.order(9,p),fk.order(25,p)
        D=lcm(h,g);C=M//D;k=D//gcd(h,g)
        P=(M//h)*(M//g)
        assert P*D==C*M*k
        S=C**6>1<<23;T=10000*P**2>M
        if not (S or T):continue
        large+=S;high+=T
        G=16
        if D<16*k*k:
            r=41**3*k*k
            G=min(16*(D//max(h,g)),1+floorroot((r-1)//D,3))
        multi+=G>16
        assert G>=16 and (C,D) not in graph
        graph[C,D]=C*G
    out,ml,mh,l,h=calc(graph)
    rows=Path('.work/crosssum_0_16.grid').read_text().splitlines()
    assert out=={int(c):tuple(map(int,y)) for j,c,*y in map(str.split,rows) if j=='23'}
    row=list(map(int,Path('.work/crosssum_0_16.stat').read_text().splitlines()[1].split()[1:]))
    assert row[:6]==[23,len(graph),large,high,large+high-len(graph),multi]
    assert row[12:14]==[ml,mh]
    print('first window',len(ps),*row[:6],len(out),ml,mh,floor_sqrt(l),floor_sqrt(h)+1,'PASS')
if __name__=='__main__':small();direct()

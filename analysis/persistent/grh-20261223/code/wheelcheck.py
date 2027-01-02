"""Here: python3 -I -B -S code/wheelcheck.py | cmp - code/receipts/wheelcheck.txt"""
from fractions import Fraction as F
from math import gcd,prod,ceil
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sievepin import root,wheels,pr,rho,cost,atom,odd,U
def check():
    assert len(wheels())==9
    print('wheel endpoints',2*len(wheels()))
    def good(c,d,C):
        x=2*d*C+1
        return gcd(x,15)==1 and ((c//2*(x%3==1)+c%2*(x%5 in (2,3)))%2)
    def weight(d,ps):
        return prod(rho(p) for p in ps if d%p)
    for c in range(4):
        for d in range(15):
            assert sum(good(c,d,C) for C in range(15))<=15*weight(d,(3,5))
    print('residue rows',60)
    # Check all subsets of the small periods, allowing wrap-around.
    count=0
    ps=pr[2:6]
    table={p:z for p,z,r in wheels()}
    for mask in range(1<<len(ps)):
        selected=[p for j,p in enumerate(ps) if mask>>j&1]
        k=prod(selected);f=prod(p-1 for p in selected)
        x=lo=hi=0
        for i in range(k):
            x+=k*(gcd(i,k)==1)-f
            hi=max(hi,x);lo=min(lo,x)
        assert x==0 and F(hi-lo,f)<=table[max(selected or [5])]
        count+=k
    print('subset positions',count)
    rng=Random(904)
    m=prod(pr);hits=0;cases=0
    for j in range(256):
        d=rng.randrange(1,m)
        c=j%4;a=(j//4)%16
        h=cost(a)[0]
        y=1<<a
        price=0
        for C in range(y|1,2*y,2):
            if gcd(2*d*C+1,m)>1:continue
            hits+=1
            price+=U//C if good(c,d,C) else 515*U//(1000*C*C)
        assert price<=U*h*weight(d,pr)
        cases+=1
    print('harmonic samples',cases,'survivors',hits)
    rows=0
    for p in pr:
        f=F(p-1,p)
        a,b=atom(p,F(3,2));r=rho(p)
        def value(i):return 1 if not i else r*f*(1+f)**(i-1)
        for i in range(11):
            # Geometric continuation of the column n>i.
            w=F(1 if not i else F(4,3),p**i)*(r+sum(value(k) for k in range(1,i+1)))
            w+=F(4,3)*value(i+1)/(p**i*(p-1-f))
            assert w/value(i)==a*r*(1 if not i else b/r)*F(1,p**i)
            rows+=1
    assert m<2**66
    print('restricted Schur rows',rows)
    for a in range(27):
        x,p=cost(a)
        print('a last x1e12',a,p,ceil(x*10**12))
    print('PASS')
if __name__=='__main__':check()

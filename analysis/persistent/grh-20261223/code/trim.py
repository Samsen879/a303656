"""Here: python3 -I -B -S code/trim.py"""
import csv,gzip,sys
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors

def constants():
    J=2**62
    d=F(2,3)-F(49,50)*F('.6595')-(1+F(63,4096))/50
    assert d>F(1,25000)
    v=F('.50025')+F('.234')*F(100,147)
    assert v<F('.6595')
    assert J//25000>400 and F(1,50000)>F(1,100000)
    assert F(35*2**27,6*(J-1))+F(1,2**300)<F('.00000000017')
    print('loss margin, count exponent',d,v)
    delta=F(1,10**5)
    assert F(1,6)+8*delta/100+delta<F('.167')<F(2,11)
    assert F(2,11)/4+delta<F(1,21)
    assert F(2,11)+F('.29')+delta<F('.473')
    assert F(1,6)+F('.29')>F('.456')
    assert 1-F('.473')-delta>F('.52')>F('.5')
    assert F(2,11)-F(1,6)==F(1,66)
    assert 1+3*delta-F('.25')-F('.30')==F('.45003')
    assert F('.495')+F('.30')-1<=-F('.205')<-F(2,11)
    assert F('.495')+F('.303')<1
    assert 1-F('.56')+2*delta+F('.067')*F('1.01')<F('.51')
    assert F(102**2*2**109)<2**1000000
    assert F(2,5)**3*4**3>4 and F(1,2)**3*4<1
    print('exponents PASS')

def actual():
    totals=Counter();seen=set();stats=Counter();examples=[]
    for name in ['0_32','32_256']:
        with gzip.open('.work/axisflow_'+name+'.gz','rt') as w:
            for p,q,a,b in csv.reader(w):
                p,q,a,b=map(int,(p,q,a,b))
                j=p.bit_length()-1;X=1<<j;M=p//2
                C=gcd(a,b);h=M//a;g=M//b;n=gcd(h,g)
                y=max(M*C**3,min(M*min(a,b)**3,(a*b)**2))
                assert (a*b)*n==M*C and y**5>X**3*M**5
                assert y<=M*M*C*C
                if y==M*C**3:continue
                assert p not in seen and n*n*y<=M*M*C*C
                seen.add(p);stats['h*g']+=h*g;stats['D']+=lcm(h,g)
                assert fk.periods(p)==(h,g)
                totals[j]+=1
                if C**500<=X**117:stats['C small']+=1
                else:examples.append((p,C,n))
                if C**500<=(n**500)*(X**117):stats['C/n small']+=1
                if C==1:stats['unit']+=1
    assert sum(totals.values())==len(seen)==175
    assert all(r*r<1<<j for j,r in totals.items())
    print('Y>C by j',sorted(totals.items()))
    print('statistics',sorted(stats.items()),'C fails',examples)

def local():
    items=pairs=signs=relation=0
    for p in fk.inert_primes(7,30000):
        M=p//2;d=fac(M)
        if len(d)<3:continue
        q=max(d);r=M//(q**d[q])
        z=next(t for t in range(2,p) if all(pow(t,2*M//s,p)!=1 for s in fac(2*M)))
        for a in divisors(r):
            if a<=1:continue
            for ell in d:
                m=ell*a;g=M//m
                if ell<=max(fac(a)) or M%m or gcd(m,g)>1 or min(m,g)**3<M:continue
                assert r%a==0 and gcd(m,g)==1
                items+=1
                for h,k in [(M,M),(m,g)]:
                    vals=[]
                    for base,o in [(3,h),(5,k)]:
                        w=M//o
                        if pow(base,M,p)!=pow(z,w*M,p):w+=M
                        root=pow(z,w,p);x=pow(root,2,p)
                        assert pow(root,M,p)==pow(base,M,p) and fk.order(x,p)==o
                        vals.append(x);signs+=1
                    assert lcm(h,k)==M
                    A=M//h;B=M//k;C=gcd(A,B)
                    assert C==1 and max(M*C**3,min(M*min(A,B)**3,(A*B)**2))==(M if h==k else M*M)
                    if h==k:continue
                    for u in (0,1,-1,h,h-1,-h):
                        for v in (0,-1,1,k,k+1,-k):
                            assert (pow(vals[0],u,p)*pow(vals[1],v,p)%p==1)==(u%h==v%k==0)
                            relation+=1
                    pairs+=h*k
    assert items>0
    print('pairs of tables, sign/order checks, h*g, relation checks',items,signs,pairs,relation,'PASS')

if __name__=='__main__':
    constants();actual();local()

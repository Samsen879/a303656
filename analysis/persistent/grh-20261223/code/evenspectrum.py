"""Here: python3 -I -B -S code/evenspectrum.py | cmp - code/receipts/evenspectrum.txt"""
from pathlib import Path
import sys
from fractions import Fraction as F
from math import prod,gcd,lcm
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds,expbounds
from linearspectrum import diff,phi
def constants():
    l=logbounds(2)[0]
    assert l>F('.693') and 1024*l>700
    assert expbounds(F('0.171'))[1]<F('1.2')
    assert F(12,5)*F(101,100)<3
    assert 2048*72*1000<700**3
    assert 10000*710**9<2**1024
    assert 2**1024>10**6*710 and 700>6*logbounds(700)[1]
    assert F('1.01')/40<F('.24')/F(44,7)-F(1,1000)
    assert 10000*700**9<expbounds(1,16)[0]**700
    for j in range(1,200):assert (j+1)**4<=81*2**j
    assert 15**4>16 and 96==3*2**5
    # All polynomial vs exponential tests are decreasing from 2^20.
    x=2**20
    assert (1<<x)>1000*384*96**2*9*72*x**4*(1<<(x//2))
    assert (1<<(x//6))>10**8*x**10
    assert x//4>1000 and (1<<(x//4))**3>10**8*96*x**3
    assert 2*F(2,3)/F('.693')<2 and 2+F(2,3)/F('.693')<3
    print('bounds PASS')
def odd(n):return n//2**fac(n).get(2,0)
@lru_cache(None)
def canon(n):return n//2 if n%4==2 else n
@lru_cache(None)
def pieces(n,t):
    assert n%t==0 and t%2 and canon(n)==n
    return tuple(b for b in divisors(n) if canon(b)==b and b%t==0)
@lru_cache(None)
def mob(n,t):
    a=fac(n).get(2,0);m=odd(n)
    dy=[(2**a,1)]+([] if a==0 else [(1 if a==2 else 2**(a-1),-1)])
    return [(q*r*t,d*j) for q,d in dy for r,j in diff(m//t)]
def degree(n,t):
    z=1
    for p,a in fac(n).items():
        if p==2:
            assert a>=2
            z*=2**(a-2)
        else:
            z*=phi(p**a)-(phi(p**(a-1)) if t%p**a else 0)
    return z
def check():
    tests=rows=equal=0
    for n in range(3,501):
        if canon(n)!=n:continue
        a=fac(n).get(2,0)
        for t in divisors(odd(n)):
            G=sum(w*phi(d) for d,w in mob(n,t))
            assert G==degree(n,t) and G>0
            assert sum(w*phi(d)*max(0,fac(d).get(2,0)-1) for d,w in mob(n,t))==a*G
            assert sum(degree(d,t) for d in pieces(n,t))==phi(n)
            tests+=1
        for u in divisors(odd(n)):
            for v in divisors(odd(n)):
                z=sum(d*e*i*j for i,d in diff(u) for j,e in diff(v))
                assert z==phi(u)*phi(v)
                t=lcm(u,v)
                assert z%phi(t)==0
                assert sum(degree(m,t)*z for m in pieces(n,t))==z*phi(n)
                # A sample of the same local functions over the divisor rectangle.
                for x,y in ((7,19),(0,0),(n//3,0)):
                    a1=sum(d*e*i*j for i,d in diff(u) for j,e in diff(v) if x%i==y%j==0)
                    assert abs(a1)<=z
                    equal+=1
                rows+=1
    print('degree rows Ramanujan',tests,rows,equal)
def stack():
    # Check the 2^0 -> 2^2 jump and the correction's order of operations.
    cells=hits=0
    for t in (3,5,7,9,15,21,25):
        for j in range(21):
            paid={};e={};U={};goal={}
            for n in range(t,601,t):
                if canon(n)!=n:continue
                b=n.bit_length()+1
                e[n]=0 if j<=b else 7+(j*n*n+9*t+5)%97
                U[n]=(2 if j<=b else (1 if j<=2*b else 0))*sum(e[m] for m in pieces(n,t) if m<n)
                goal[n]=n*(13+j**3)-5
                # All correction values doubled.
                paid[n]=2*e[n]+sum(w*(2*goal[d]-U[d]) for d,w in mob(n,t))
                cells+=1
                if j<=b:
                    assert sum(paid[m] for m in pieces(n,t))==2*goal[n]
                    hits+=1
    print('correction',cells,hits)
def radicals():
    # Test unmodified layers at p where a large odd factor is discarded.
    ps=0;kept=0;changed=0;pt=0
    for p in fk.primes_upto(600):
        if p<=5 or p%4!=3:continue
        m=p//2
        q=max(fac(m))
        if fac(m)[q]!=1:continue
        h,g=fk.periods(p)
        if h%q or g%q:continue
        ps+=1
        a=next(c for c in range(q,p-1,q) if (c-1)%((p-1)//q)==0)
        yy=[pow(c,a,p) for c in [9,25]]
        for k in range(1,7):
            b=p**k-1
            for u in divisors(m):
                for v in divisors(m):
                    x=pow(9,b//u,p)==pow(25,b//v,p)==1
                    z=pow(yy[0],b//u,p)==pow(yy[1],b//v,p)==1
                    if (u*v)%q:
                        assert x==z
                        kept+=1
                    elif x!=z:changed+=1
                    pt+=1
    print('primes powers kept changed',ps,pt,kept,changed)
if __name__=='__main__':
    constants();check();stack();radicals()
    print('PASS')

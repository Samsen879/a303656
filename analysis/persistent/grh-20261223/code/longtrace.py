"""From here: python3 -I -B -S code/longtrace.py | cmp - code/receipts/longtrace.txt"""
from math import gcd,prod,lcm,comb,cos,pi,fsum
from fractions import Fraction as F
from functools import lru_cache as cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from layers import scale
from rays import ds,fac,mu
from moments import fk
@cache(None)
def phi(n):
    return prod((p-1)*p**(a-1) for p,a in fac(n).items())
@cache(None)
def P(n):
    return prod(F(p-2,p) for p in fac(n))
def inverse():
    rows=pairs=0;mx=(F(0),0,0)
    for m in range(1,6000,2):
        terms={k:phi(k)*P(k) for k in ds(m)}
        for t in ds(m):
            v=sum(terms.values())
            sc=scale(m,t)
            assert v<3*sc
            mx=max(mx,(F(v,sc),m,t))
            assert P(m)*m<=sc
            rows+=1
            for k in ds(m):
                if k%t:continue
                assert P(k)**2*phi(k)<=9*P(m)**2*phi(m)
                pairs+=1
    print('560 rows and B pairs, max',rows,pairs,*mx)
def character():
    roots=squares=first=phases=0
    for t in range(3,100,2):
        units=[i for i in range(t) if gcd(i,t)==1]
        ram=[]
        for a in range(t):
            value=sum(mu(t//d)*d for d in ds(t) if a%d==0)
            assert abs(fsum(cos(2*pi*i*a/t) for i in units)-value)<1e-9
            phases+=len(units);ram.append(value)
        assert sum(ram)==0 and sum(r*r for r in ram)==t*phi(t)
        for a,b in [(a,b) for a in range(t) for b in range(t) if gcd(a,b,t)==1][:20]:
            assert sum(ram[(a*x+b*y)%t]**2 for x,y in product(range(t),repeat=2))==t*t*phi(t)
            first+=1
        for y in range(t):
            if (y*y-1)%t:continue
            # The only input from the prime field is the order of p-1
            # on the factors of t with sign +1.
            n=gcd(t,y-1)
            assert sum(ram[(y+1)*i%t] for i in range(n))==n*phi(t)*int((y+1)%t==0)
            squares+=1
    for m in range(3,2000,2):
        w=[i for i in range(m) if (i*i-1)%m==0]
        for t in ds(m):
            r=sum((i+1)%t==0 for i in w)
            assert r<=2**len(fac(m//t)) and r*r*phi(t)<=4*phi(m)
            roots+=1
    print('558 phases, first, square means, joint sign counts',phases,first,squares,roots)
def permutations_test():
    # Exhaust ordered initial segments, including two uneven lift choices.
    cs=steps=draws=0
    for k in (1,3,5,9):
        for nh in sorted({k//2,(k+1)//2}-{0}):
            vals=[]
            for i in range(nh):
                v=[[(3*x+2*t+i)**2%17+(i+1)*x for t in (0,1)] for x in range(k)]
                mass=sum(sum(p) for p in v)
                vals.append([[2*k*w-mass for w in p] for p in v])
            bound=max(abs(t) for row in vals for p in row for t in p)
            v=[F(sum(t*t for p in row for t in p),2*k) for row in vals]
            def walk(rem,i,cap):
                nonlocal cs,steps,draws
                r=len(rem)
                if i==nh:
                    assert cap<=12*sum(v)
                    cs+=1;return
                # Conditional expectation before and after the reveal,
                # from all continuations by exchangeability.
                sums=[sum(sum(vals[h][x]) for x in rem) for h in range(i,nh)]
                before=F(sum(sums),2*r)
                z=[]
                for x in rem:
                    future=sum(sums[h-i]-sum(vals[h][x]) for h in range(i+1,nh))
                    after=F(future,2*(r-1)) if r>1 else F(0)
                    for t in vals[i][x]:
                        delta=after+t-before
                        formula=t-F(sums[0],2*r)
                        if i+1<nh:
                            formula+=(F(sum(sums[1:]),2*r)-F(sum(sum(vals[h][x]) for h in range(i+1,nh)),2))/(r-1)
                        assert formula==delta and abs(delta)<=4*bound
                        z.append(delta);draws+=1
                assert sum(z)==0
                var=sum(t*t for t in z)/len(z)
                target=4*v[i]+(4*sum(v[i+1:])/(r-1) if r>1 else 0)
                assert var<=target
                for x in rem:walk(rem-{x},i+1,cap+target)
                steps+=1
            walk(set(range(k)),0,F(0))
    print('553 complete half orders, nodes, next draws',cs,steps,draws)
def order_test():
    total=checks=profiles=0
    # The primitive mixed form is checked with actual powers of
    # the independent generators of the group of squares.
    for p in fk.inert_primes(7,220):
        m=p//2
        a=next(g for g in range(2,p) if pow(g,m,p)==1 and all(pow(g,m//l,p)!=1 for l in fac(m)))
        for d in ds(m):
            assert sum(pow(pow(a,x,p),d,p)==1 for x in range(m))==d
            assert sum(m//gcd(x,m)==d for x in range(m))==phi(d)
            assert sum(m//gcd(x,y,m)==d for x in range(m) for y in range(m))<=d*d
            checks+=1
        for u,v in [(u,v) for u,v in product(range(-3,4),repeat=2) if gcd(u,v)==1]:
            tab=[0]*m
            for x in range(m):
                for y in range(m):
                    i=(u*x+v*y)%m
                    assert pow(a,i,p)==pow(a,u*x,p)*pow(a,v*y,p)%p
                    tab[i]+=1;total+=1
            assert all(t==m for t in tab)
        for b in ds(m):
            for d in ds(b):
                for i in ds(d):
                    # Full block: two independent divisibility tests.
                    assert sum(not x%d and not y%i for x in range(b) for y in range(b))==b*b//(d*i)
                    profiles+=1
    print('mixed powers, order rows, complete profiles',total,checks,profiles)
def bounds():
    # Coefficients in (553), (557), (559), (562), (566)
    assert F(2**32,192*2**12)>100
    assert F(2*512,2**14)==F(1,16)
    assert 1/(1-F(1,16))*2**17<2**18
    assert 2**18*512+2**14<2**29
    assert 9*F(2**29,2**48)<F(1,1000)
    assert 192*64*100*2**24<2**46
    # 2/(1-2^(-1/4)) < 16.
    assert 8**4<2*7**4
    assert 384*9*2**800<2**812
    assert (F(10,9))**8<3
    assert F(1,10000)*2+F(2,3)+F(1,8)+F(1,100)<F(9,10)
    assert F(1,100)*5+F(1,1000)<F(1,10)
    assert F(1,100)*F(1,4)>F(1,1000)
    # K_B' majorant at and away from zero (pi>3).
    assert F(4,3)<4 and F(1+2+2*2,3)<4
    print('rational bounds PASS')
if __name__=='__main__':
    bounds();inverse();character();permutations_test();order_test()

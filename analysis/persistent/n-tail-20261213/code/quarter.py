#!/usr/bin/env python3
"""From here: python3 -I -B -S code/quarter.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product,permutations
from math import gcd,lcm,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fac,divisors,fee

def arith():
    for e in [F(1,t) for t in range(100,10001)]:
        for f in [F(1,4),F(1,3)]:
            a=f+e;r=e/10;b=F(1,2)-a-3*r
            assert F(3,20)<b<b+r<a<a+r<F(35,100)
            assert a+b+2*r==F(1,2)-r
            assert 1-a-b==F(1,2)+3*r and 1-a-2*r>F(64,100)
            assert 2*a-F(1,2)-2*r>e
            if f==F(1,3):
                assert 2*(2*a-F(1,2)-2*r)+b-(1-a-b)>=2*e
    print('exponents',9901*2)
    # v = log10 V at the smallest allowed integer decades.
    for v in range(300,3001):
        assert (99*v)//100>3 and 10**((99*v)//100)>10**6*v
        assert 10**(v//2)>10**9*v
        assert (v*99)//100>v//10+3
        assert 10**(v//10)>10**8
    # Positive differences for primitive real characters mod dividing 12.
    for j in range(250):
        n=12*j+1
        assert F(1,n)+F(1,n+10)>F(1,n+4)+F(1,n+6)
    print('large-scale endpoint comparisons',2701)

def rowprice(x,y,last):
    m,n=gcd(x.h,y.h),gcd(x.g,y.g)
    m//=last**fac(m).get(last,0);n//=last**fac(n).get(last,0)
    return min(F(m*n,x.H*y.H),F(1,x.H*max(y.h//m,y.g//n)),
               F(1,y.H*max(x.h//m,x.g//n)))

def isolate(vals,tot):
    # Use exact propensity 2^(-#undecided) and conditional expectation.
    C=set(row[2] for row in vals)
    sets=[{f:(f==c) for f in C if ((p-1)//2)%f==0} for p,_,c,*_ in vals]
    assert all(1<=len(S)<=3 for S in sets)
    fixed={}
    def expectation():
        return sum(F(1,1<<len(S.keys()-fixed.keys())) for S in sets
                   if all(fixed.get(q,v)==v for q,v in S.items()))
    val=expectation()
    for f in sorted(C):
        fixed[f]=True;u=expectation()
        fixed[f]=False;v=expectation()
        assert (u+v)/2==val
        fixed[f]=u>=v
        val=max(u,v)
    L=prod(q for q in C if fixed[q])
    ct=0
    for S,(p,d,c,h,g,x,y) in zip(sets,vals):
        if not all(fixed[q]==v for q,v in S.items()):continue
        assert gcd((p-1)//2,L)==c and x==h//gcd(h,L) and y==g//gcd(g,L)
        M=(p-1)//2
        assert gcd(L//c,M)==1
        for a,b in [(1,2),(x,y+gcd(x,y)),(x,y),(0,0)]:
            assert (pow(9,c*a,p)==pow(25,c*b,p))==(pow(9,L*a,p)==pow(25,L*b,p))
            tot['section points']+=1
        ct+=1
    assert ct==val and 8*ct>=len(sets)
    tot['isolated']+=ct

def increments():
    n=0;changes=0;switches=0
    for M in range(3,306,2):
        for h,g,J in product(divisors(M),repeat=3):
            hp=h//gcd(h,J);gp=g//gcd(g,J)
            D=lcm(h,g);Dp=lcm(hp,gp)
            assert Dp==D//gcd(D,J)
            A=M//hp;B=M//gp;C=gcd(A,B)
            assert C==M//Dp and C<=min(A,B)
            if (hp,gp)!=(h,g):
                assert C>M//D and ((M//h)%C or (M//g)%C)
                changes+=1
            switches+=(hp-gp)*(h-g)<0
            n+=1
    print('increments',n,changes,switches)
    assert 201*2*8*20<11000*6
    assert F(35,100)+F(2,1000)+F(3,100)+F(17,1000)<F(4,10)

def panels():
    tot=Counter();smp=None
    for j in range(11,21):
        X=1<<j
        sets=defaultdict(dict);aps=Counter();npr=0
        for p in fk.inert_primes(X+1,2*X):
            if p%12!=7:continue
            npr+=1;M=(p-1)//2
            fs=fac(M)
            pairs=[(k,d,c) for k in (3,4) for c in fs if X<c**k<=X*(2**k) for d in fs if
                   3<d<c and d*d*c*c<=4*X]
            for k,d,c in pairs:aps[k,d,c]+=1
            if not pairs:continue
            h,g=fk.periods(p)
            for k,d,c in pairs:
                if h%(d*c) or g%(d*c) or M%(c*c)==0:continue
                sets[k,d].setdefault(p,(c,h,g))
        for (k,d),S in sorted(sets.items()):
            choice=defaultdict(list)
            for p,(c,h,g) in sorted(S.items()):
                assert aps[k,d,c]
                if len(choice[c])<isqrt(X):choice[c].append(p)
            items=[];extra=Counter();primes=Counter()
            vals=[]
            for c,ps in choice.items():
                for p in ps:
                    _,h,g=S[p];M=(p-1)//2
                    a=Cell(h//c,g//c)
                    assert pow(3,M,p)==p-1
                    assert h*g%2==1 and a.h%d==a.g%d==0
                    assert M%(a.D*c)==0 and max(fac(a.D))<=max(d,M//(c*d))
                    for u,o in [(9,a.h),(25,a.g)]:
                        assert pow(u,c*o,p)==1 and all(pow(u,c*o//l,p)!=1 for l in fac(o))
                    A=M//h; B=M//g
                    assert max(A,B)%c!=0
                    for u,v in product(divisors(A*c),divisors(B*c)):
                        if A%u==B%v==0:continue
                        assert u%c==0 or v%c==0
                        extra[u,v]+=1
                        assert extra[u,v]<=isqrt(X)*len(fac(lcm(u,v)))
                        tot['new tests']+=1
                    primes.update(fac(a.D).keys())
                    items.append(a);vals.append((p,d,c,h,g,a.h,a.g))
                    tot['labels']+=1
            if not items:continue
            isolate(vals,tot)
            lo=min(choice);Y=X//lo;z=max(1,Y//d);n=len(items)
            assert n==len(vals)
            for x in items:assert x.H<=Y
            if smp is None or n>smp[0]:smp=(n,k,X,d,vals[0])
            orders=[sorted(primes),sorted(primes,reverse=True),[r for r in primes if r!=d]+[d]]
            if len(primes)<=4:orders+=list(permutations(primes))
            for o in orders:
                groups=defaultdict(list)
                for x in items:
                    l=next(q for q in reversed(o) if x.D%q==0)
                    groups[l].append(x)
                cost=0
                for q,row in groups.items():
                    assert q==d or q<=z
                    bound=F(1 if q==d else d,Y*Y)
                    for x,y in product(row[:7],repeat=2):
                        u=rowprice(x,y,q)
                        assert u>=bound
                        if q==x.ell==y.ell:assert fee(x,y)>=u
                        tot['individual pairs']+=1
                    cost+=bound*len(row)**2
                assert cost>=F(n*n,Y*Y)*F(d,d+z)
                tot['orders']+=1
            tot['panels']+=1
        # CRT incidence matrix independent count for both factors
        primes=[p for p in fk.inert_primes(X+1,2*X) if p%12==7]
        assert npr==len(primes)
        for (k,d,c),n in aps.items():
            assert sum((p-1)%(d*c)==0 for p in primes)==n
            centered=0;first=0;second=0
            for p in primes:
                dc=int((p-1)%d==0)*(d-1)-1
                cc=int((p-1)%c==0)*(c-1)-1
                centered+=dc*cc;first+=dc;second+=cc
            assert n*(d-1)*(c-1)==npr+first+second+centered
            tot['moduli']+=1
    print(sorted(tot.items()))
    print('largest toy panel',smp)

if __name__=='__main__':
    assert __debug__
    arith();increments();panels()

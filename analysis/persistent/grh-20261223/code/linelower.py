"""Here: python3 -I -B -S code/linelower.py | cmp - code/receipts/linelower.txt"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import gcd, prod, comb
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds

def constants():
    for a in (2**60, 2**96, 10**72):
        _,r=logbounds(a)
        assert a**3>10**16*r**8
        assert a**3>10**16 and a**10>10**20
        # exp(a/4)>a^20 from n=40. Controls denominators in (2455),(2460).
        assert a**20>4**40*prod(range(1,41))
        assert F(1,2)+F(3,a)<F(3,4)
        assert a**3>(2**20)**4
        assert 3*((7*a)**2+1)<150*a**2
    for b in range(1,100):
        beta=F(b,100);l=1-beta;rho=(1+l)/2
        P=l/(1+l);R=1/(1+l)
        # Formal coefficients of log(beta), log(l), log(2 rho), log(x)
        # in (2454). log(m0)=log(2rho)-P log(l).
        assert (beta,2*l,-beta-2*l,beta+2*l)==(beta,2*rho*P+l,-2*rho,2*rho)
    print('constant samples 3 entropy 99')

def tilt():
    p=(5,7,11,13,17,19)
    n=0
    for q in (23,29):
        for y in ((F(2),F(3),F(3)),(F(7,5),F(9,4),F(9,4))):
            Z=prod(1+sum(y)/h for h in p)
            mass=pair=floor=0
            for s in product(range(4),repeat=len(p)):
                nums=[prod(h for j,h in zip(s,p) if j==i) for i in range(1,4)]
                u,v,w=nums
                change=prod(y[j-1] for j in s if j)
                prob=prod(y[j-1]/h if j else 1 for j,h in zip(s,p))/Z
                mass+=prob
                if min(nums)<=1:continue
                assert gcd(u*v,u*w)==u
                A=1+u*v%5;B=1+u*w%5
                price=F(A*B,3*q*q*u*v*w)
                assert prob*Z*A*B/change/(3*q*q)==price
                pair+=price;floor+=prob*Z*A*B/change
                n+=1
            assert mass==1 and pair==floor/(3*q*q)
    print('tilt recovered ordered terms',n)

def lowstates(ell,slopes):
    # Iterate actual (2x+1,2y) at every low prime. Compress by active-set mask.
    c=Counter()
    for x,y in product(range(ell),repeat=2):
        c[sum(1<<j for j,t in enumerate(slopes)
              if t is None or (2*x+1-2*y*t)%ell==0)]+=1
    return c

def active():
    # Three orders with common u=3, private v=5,7,11.
    # Each has two labels. Additional orders test sharing of private primes.
    primes=(3,5,7,11)
    supports=((3,5),(3,7),(3,11),(3,5,7),(3,7,11))
    group=[i for i in range(len(supports)) for _ in range(2)]
    lines=[]
    for i in group[::2]:
        for j in (1,2):
            lines.append({ell:(1 if ell==3 else 1+j) for ell in supports[i]})
    den=prod(primes)**2
    ways=Counter({(1<<len(lines))-1:1})
    for ell in primes:
        table=lowstates(ell,[d.get(ell) for d in lines])
        tmp=Counter()
        for x,k in ways.items():
            for y,m in table.items():tmp[x&y]+=k*m
        ways=tmp
    assert sum(ways.values())==den
    tested=0
    for i,j in permutations(range(6),2):
        if group[i]==group[j]:continue
        S=lines[i]|lines[j]
        h=1<<i|1<<j
        d=sum(k for mask,k in ways.items() if mask&h==h)
        assert F(d,den)==F(1,prod(S))
        for g,r in enumerate(supports):
            shared=set(r)&S.keys()-{3}
            outside=prod(t for t in r if t not in S)
            conditional=F(sum(k*((m>>(2*g))&3).bit_count()
                              for m,k in ways.items() if m&h==h),d)
            if shared:
                ell=max(shared)
                assert conditional<=(1+F(6,ell))/outside
            else:assert conditional==F(2,outside)
            tested+=1
        assert F(sum(k*m.bit_count() for m,k in ways.items() if m&h==h),d)<F(23,4)
    print('Haar atoms',den,'compressed',len(ways),'conditional means',tested)
    return ways,den

def union(ways,den):
    # First three orders. Exact outcome for two successive top blocks.
    c=Counter()
    for m,n in ways.items():c[m&63]+=n
    marginal={m:F(n,den) for m,n in c.items()}
    total=0
    for q in (13,17):
        ntests=0
        subsets=[tuple((1<<x)|(1<<y) for x,y in combinations(range(1,q),2)),
                 tuple(1<<x for x in range(1,q)),(0,)]
        for k1,k2,k3 in product(range(3),repeat=3):
            # An unordered subset is sufficient for count of distinct top slopes.
            n=6-k1-k2-k3
            sizes=Counter((a|b|d).bit_count()
                         for a,b,d in product(subsets[k1],subsets[k2],subsets[k3]))
            N=sum(sizes.values())
            mean=F(sum(s*h for s,h in sizes.items()),N)
            assert mean>=n-F(comb(n,2),q-1) and mean>=F(n,3)
            e=F(sum((int(s>0)+(q-1)*s)**2*h for s,h in sizes.items()),q**4*N)
            assert e>=F(n*n,36*q*q)
            ntests+=N
        # Fix a collection of injections with deliberate collisions and draw
        # from the original complementary kernel. It preserves the low marginal.
        t=(1,2,2,1,1,3) if q==13 else (1,2,3,1,2,4)
        fresh=Counter()
        moment=0
        for m,w in marginal.items():
            slopes={s for k,s in enumerate(t) if (m>>k)&1}
            bad=sum(any((2*x+1-2*y*s)%q==0 for s in slopes)
                    for x,y in product(range(q),repeat=2))
            assert bad==int(bool(m))+(q-1)*len(slopes) and 2*bad<q*q
            moment+=w*F(bad,q*q)**2
            for _ in range(q*q-bad):fresh[m]+=w/(q*q-bad)
        assert marginal==fresh
        marginal=fresh
        P=sum(F(4,3*q*q*v*w) for v,w in permutations((5,7,11),2))
        assert moment>P/48
        print('top',q,'subsets',ntests,'selected',P,'actual fixed',moment)
        total+=moment
    print('square sum',total)

if __name__=='__main__':
    constants();tilt();union(*active())
    print('PASS')

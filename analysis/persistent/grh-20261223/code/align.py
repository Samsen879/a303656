"""Here: python3 -I -B -S code/align.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds

def endpoints():
    assert logbounds(2)[0]>F('.69')
    assert 2**110<(2**20-1)**6
    print('s, then   (A,c down x1e6)   for h=1,4,64,1024')
    for s in (36,40,44,48,51,52,54,56,60,64,68,72,80,96,128,224,512,1024):
        j=2**s;L=s+1;cells=[]
        for h in (1,4,64,1024):
            A=5
            while True:
                a=A+1
                n=a*(2*a*a+56*2**a+16*L);w=6*n+42+78*L
                assert w==3*(2*n+14+18*L)+24*L
                assert n>=25*a and 4*n*n*a>=2*(a+1)*(a+2)*n
                assert F(5,6*a)-F(5,6*n)>=F(4,5*a)
                assert 4*a+2*(a+1)*(a+2)<=5*a*a
                assert 8*5*a*a<=2**(2*a*a-a-1)
                if 5*j<6*h*n*w:break
                A=a
            if A<6:cells.extend((0,0));continue
            v=F(1,A)
            c=2*(F(1,2)-v-F(2*L+5,j))/(3-v)
            C=int(c*10**6)
            assert (3-v)*(F(C*j,2*10**6)+F(3,2))+v*j+2*L<=j//2
            cells.extend((A,C))
            if (s,h)==(64,64):
                A0=48
                lam=F(20+2*A0**2+30*2**A0+12+64+14,j)
                assert lam<F(458,10**6) and F(296329,10**6)+lam<F(C,10**6)
                assert F(4,5*A)>F('.047')
        print(s,*cells)

def smooth():
    count=cut=visits=high=late=0
    for a in range(201):
        assert (a+1)**2<=comb(a+3,3)
    for n in range(3,18001,2):
        fs=fac(n);count+=1
        for N in (2,3,5,7):
            E=prod(p**a for p,a in fs.items() if p**N<=n)
            assert gcd(E,n//E)==1 and sum(fac(n//E).values())<=N
            assert prod(a+1 for a in fs.values())<=2**N*prod(a+1 for a in fac(E).values())
            if E==1:continue
            for A in (2,3,4,5):
                if E**A<=n:continue
                late+=1
                h=N+1
                while True:
                    e=prod(p**a for p,a in fs.items() if p**h<=n)
                    if e**A<=n:break
                    h+=1
                w=e
                for p in sorted(fs):
                    if p**(h-1)<=n<p**h:
                        for _ in range(fs[p]):
                            if (w*p)**A>n:break
                            w*=p
                        if (w*p)**A>n and n//w%p==0:break
                assert n%w==0 and w**A<=n and w**(A*(h-1))*n**A>n**(h-1)
                assert all(p**h>n for p in fac(n//w))
                assert all(p**(h-1)<=n for p in fac(w))
                cut+=1;visits+=h-N;high+=int(gcd(w,n//w)>1)
    print('odd inputs, late, cuts, steps, split powers',count,late,cut,visits,high,'PASS')

@lru_cache(None)
def I(n):
    return prod((F(4,3) if p<=31 else F(2) for p in fac(n)),start=F(1))
@lru_cache(None)
def J(n):
    return prod(((F(p)/I(p)-1) if a==1 else F((p-1)*p**(a-1))/I(p) for p,a in fac(n).items()),start=F(1))
@lru_cache(None)
def phi(n):
    return prod((p-1)*p**(a-1) for p,a in fac(n).items())
@lru_cache(None)
def dirs(r,x,y,e):
    assert r%e==0 and gcd(x,y,e)==1
    return frozenset((x*a%e,y*a%e) for a in range(e))
def kernel():
    # All primitive cyclic lines at selected complete moduli. Full CRT
    # intersections measured by counting the joint solutions, not by Fourier.
    groups=defaultdict(list);rows=inter=terms=0
    for r in (1,3,5,7,9,15,21,25,27,35):
        lines={}
        for x in range(r):
            for y in range(r):
                if gcd(x,y,r)==1:lines[dirs(r,x,y,r)]=(r,x,y)
        assert len(lines)==r*prod(1+F(1,p) for p in fac(r))
        for R,x,y in lines.values():
            groups[r].append((R,x,y))
    def dotgroup(r,x,y):
        return {(a,b) for a in range(r) for b in range(r) if (a*x+b*y)%r==0}
    for r,t in product(groups,repeat=2):
        d=gcd(r,t);ds=divisors(d);L=lcm(r,t)
        for a,b in product(groups[r],groups[t]):
            X=dotgroup(*a);Y=dotgroup(*b)
            assert len(X)==r and len(Y)==t
            xx=Counter((x%d,y%d) for x,y in X)
            yy=Counter((x%d,y%d) for x,y in Y)
            full=F(sum(xx[k]*yy[k] for k in xx)*r*t,L**2)
            es=[e for e in ds if dirs(*a,e)==dirs(*b,e)]
            assert all(0<J(e)<=e for e in es)
            assert full==sum(phi(e) for e in es)
            assert full/I(d)<=sum(J(e) for e in es)
            rows+=1;terms+=len(es);inter+=int(r!=t)
    print('ordered line pairs, different cofactor, matched projections',rows,inter,terms,'PASS')

def empirical():
    from itertools import combinations
    from rarejoins import label,common
    from pathlib import Path
    table=Path(__file__).resolve().parent/'receipts'/'aligndups.csv'
    rows=labels=pairs=both=restricted=queries=0
    peak=(0,0,0,0);high=(0,0,0,0)
    bounds=(1,3,9,31,127,511,2047)
    near=Counter();bins=Counter();bits=[Counter() for _ in range(4)]
    for line in table.read_text().splitlines():
        d,*cs=map(int,line.split(','))
        assert 2<=len(cs)<=3 and cs==sorted(set(cs)) and min(cs)>32
        group=[label(2*d*c+1,d,c) for c in cs]
        rows+=1;labels+=len(group)
        for s,t in combinations(group,2):
            pairs+=1
            assert 10**7<s.p<t.p<=2**39
            if s.p.bit_length()!=t.p.bit_length():continue
            both+=1
            def balanced(z):
                a=max(v for v in divisors(z) if v*v<=z)
                return 2*a*a>=z
            isnear=balanced(s.c) and balanced(t.c)
            restricted+=int(isnear)
            r=s.r
            assert r==t.r and s.q==t.q
            m=common(s,t,r)
            peak=max(peak,(m,d,s.c,t.c))
            if s.mask&t.mask:high=max(high,(m,d,s.c,t.c))
            for F0 in bounds:
                tests=[e for e in divisors(r) if e>F0]
                mini=[e for e in tests if e//min(fac(e))<=F0]
                assert (m>F0)==any(m%e==0 for e in tests)==any(m%e==0 for e in mini)
                queries+=len(mini)
                bins[F0]+=int(m>F0);near[F0]+=int(m>F0 and isnear)
                for k in range(4):bits[k][F0]+=int(m>F0 and (s.mask&t.mask)&(1<<k)>0)
    assert (rows,labels,pairs)==(1546,3093,1548)
    print('orders, labels, pairs, within dyad, both balanced, minimal tests',rows,labels,pairs,both,restricted,queries)
    print('max match, D, C1, C2 all and common parity',peak,high)
    m,d,c1,c2=peak
    for c in (c1,c2):
        s=label(2*d*c+1,d,c)
        assert s.r==m==69 and s.mask==12 and s.h*3==s.g==s.d
        assert [y for y in range(m) if pow(9,d//m,s.p)==pow(25,y*(d//m),s.p)]==[33]
    print('F0, all, near, 00,01,10,11')
    assert tuple(fk.CLASSES)==((0,0),(0,1),(1,0),(1,1))
    for F0 in bounds:print(F0,bins[F0],near[F0],*(v[F0] for v in bits))

if __name__=='__main__':
    endpoints();smooth();kernel();empirical()

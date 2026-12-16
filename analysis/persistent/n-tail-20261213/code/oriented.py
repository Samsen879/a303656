#!/usr/bin/env python3
"""Here: python3 -I -B -S code/oriented.py"""
from math import log,log2,sqrt,exp,ceil,floor,prod,lcm
from functools import reduce
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import lift,log as ivlog

def constants():
    assert ivlog(1000)<'6.91' and ivlog(1000)>6
    assert lift(1)/2-22*ivlog(1000)/1000>'.34'
    assert 30*ivlog(1000)/1000<'.21'
    for b in [1000.,1000.7,1200.,2000.,1e4,1e8,1e16]:
        z=log(b);r=b/3;L=(b+z)/2
        e=b/2-22*z;B=ceil(b);m=int(b/4)
        assert 4*log(4*(b+2))<5*z
        assert 4*log(4*r)>2*log(3*r)+log(3*r+1)+log(3*r/4)
        assert L-log(B)>r and 0<m<=b/4
        assert 6*log(b)+log(2)+2<L
        assert (18*z+e+log(2)+log(b+16))<L-z
        assert 1-4*e/b+3/b<-.2 and (2-8*e/b)/3+3/b<-.2
        assert 1-90*z/b>0
        assert -12*m*z/b+1+2/b<-1
        assert -12*z+2<-50
        print('b, cap coefficient, log lambda/b, star margin',
              b,1-90*z/b,e/b,12*m*z/b-1-2/b)

def tuples():
    # Ordered m-fold sums, including identical labels, equal the lcm expectation.
    count=Counter()
    panel=fk.inert_primes(5,1000)
    for choose in range(4):
        for S in [3,5,7,11,13,17]:
            cells=defaultdict(list)
            for p in panel:
                h,g=fk.periods(p);a=[0,1,int(g>h),int(g<h)][choose]
                H,f=(h,g) if not a else (g,h)
                lo=prod(l**e for l,e in fac(H).items() if l<S);hi=H//lo
                W=prod(1+(q%7)//2 for t in (H,f) for q in fac(t))
                for q in fac(hi):cells[a,q].append((lo,F(W,hi)))
            for C in cells.values():
                if len(C)>11:C=C[:11]
                L=lcm(*(l for l,v in C))
                P=defaultdict(F)
                for l,v in C:P[l]+=v
                # gcd(W,L) law when W is uniform mod L
                dlist=divisors(L)
                def phi(k):return prod(q**(a-1)*(q-1) for q,a in fac(k).items())
                for m in [2,3]:
                    exact=sum(prod(v for l,v in w)/lcm(*(l for l,v in w))
                              for w in product(C,repeat=m))
                    expect=sum(F(phi(L//d),L)*sum(v for l,v in P.items() if d%l==0)**m for d in dlist)
                    rough=max(P.values())**m*sum(F(phi(L//d),L)*len(divisors(d))**m for d in dlist)
                    assert exact==expect<=rough
                    count['tuples']+=len(C)**m
                    count['groups']+=1
                    count['strict']+=exact<rough
    print(count)
def caps():
    # capacitated two-choice assignment via an alternating path versus subset inequalities
    A=[(0,3),(0,5),(0,9)]
    B=[(1,3),(1,5),(1,15)]
    labels=list(product(A,B))
    cases=Counter()
    for j in range(1,1<<len(labels)):
        for caps in [(1,1,1,1,1,1),(1,0,2,2,0,1)]:
            cap=dict(zip(A+B,caps));edges=[x for k,x in enumerate(labels) if (j>>k)&1]
            owner=defaultdict(set)
            def insert(e,seen):
                for x in e:
                    if x in seen:continue
                    seen.add(x)
                    if len(owner[x])<cap[x]:
                        owner[x].add(e);return True
                    for f in sorted(owner[x]):
                        if insert(f,seen):
                            owner[x].remove(f);owner[x].add(e);return True
                return False
            ok=all(insert(e,set()) for e in edges)
            def accepts(bits):
                S={x for i,x in enumerate(A+B) if bits>>i&1}
                return sum(x in S and y in S for x,y in edges)<=sum(cap[x] for x in S)
            assert ok==all(accepts(k) for k in range(64))
            cases['yes' if ok else 'no']+=1
    print(cases)
if __name__=='__main__':
    assert __debug__
    constants()
    tuples()
    caps()

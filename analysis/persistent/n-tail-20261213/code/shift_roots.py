#!/usr/bin/env python3
"""Here: python3 -I -B -S code/shift_roots.py"""
import sys
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from math import prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from points import det,poly
from energy import fk

def ivec(roots):
    c=prod(r.denominator for r in roots)
    a=[v*c for v in poly(roots)]
    assert all(v.denominator==1 for v in a)
    return list(map(int,a))
def resultant(a,b):
    d=len(a)-1;e=len(b)-1
    rows=[[0]*i+A+[0]*(l-1-i) for A,l in ((a,e),(b,d)) for i in range(l)]
    return abs(det(rows)) if rows else 1
def reduce_set(S,p):
    return Counter(x.numerator*pow(x.denominator,-1,p)%p for x in S)
def norm(A):return sum(map(abs,A))
def run(Y,stats):
    # Orbit lengths 1, 2, 3, 4, 5, including negative powers and gaps.
    orbits=[(1,[-1,0,2,3]),(-1,[0,3,4]),(2,[-3,-2,-1,0,1]),(7,[-3,-1]),(17,[2])]
    blocks={}
    for a,R in orbits:
        blocks.setdefault(1<<(len(R).bit_length()-1),set()).update(a*F(Y)**j for j in R)
    roots=set.union(*blocks.values())
    Q=ivec(list(roots)+list(roots)[:5]+[F(0)])
    n=len(Q)-1;B=max(n,norm(Q).bit_length())
    primes=[p for p in fk.inert_primes(5,211) if Y%p]
    for m,S in blocks.items():
        G=ivec(S);N=len(S)
        assert N*m<=8*B and norm(G)<2**(2*B)
        disc=resultant(G,[i*G[i] for i in range(1,len(G))])
        assert disc>0
        bad=1;data=[]
        J=16*m;L=J+1
        for p in primes:
            f=fk.periods(p)[Y==25]
            subgroup={pow(Y,i,p) for i in range(f)}
            A=reduce_set(S,p);A.pop(0,None)
            e=sum(A.values())-len(A);bad*=p**e
            stats['extra']+=e
            for a in sorted(A):
                subset={x for x in A if x*pow(a,-1,p)%p in subgroup}
                if a!=min(subset):continue
                data.append([p,f,subset,e,0,0,0])
        assert disc%bad==0
        for j in range(-J,J+1):
            T={r*F(Y)**(-j) for r in S}
            D=S&T
            a,b=ivec(S-D),ivec(T-D)
            R=resultant(a,b)
            assert 0<R<=norm(a)**(len(b)-1)*norm(b)**(len(a)-1)
            charge=1
            for row in data:
                p,f,A,e=row[:4]
                common={x for x in A if x*pow(Y,j,p)%p in A}
                reuse=common&set(reduce_set(D,p))
                misses=common-reuse
                assert misses<=set(reduce_set(S-D,p))&set(reduce_set(T-D,p))
                charge*=p**len(misses)
                row[4]+=len(common);row[5]+=len(reuse);row[6]+=len(misses)
                stats['comparisons']+=1;stats['wrap']+=abs(j)>f
                stats['exceptional']+=len(misses)
            assert R%charge==0 and R.bit_length()<=2000*N*B
        for p,f,A,e,c,d,r in data:
            assert f*c>=L*len(A)**2 and d<=2*m*(len(A)+e)
            assert 2*len(A)<f or L*len(A)<=4*(2*m*e+r)
            stats['cases']+=1
            stats['dense']+=2*len(A)>=f
if __name__=='__main__':
    assert __debug__
    s=Counter()
    for Y in (9,25):run(Y,s)
    print(s)

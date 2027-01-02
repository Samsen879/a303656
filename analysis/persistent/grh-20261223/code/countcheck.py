"""Here: python3 -I -B -S code/countcheck.py
Independent checks on the coefficient constraints, support, masses and higher powers.
"""
from pathlib import Path
from itertools import combinations,chain
from math import prod,comb,ceil
from fractions import Fraction as F
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bycount import (price_cap,limits,counts,maxmean,first,data,conv,
                     positions,small,top,S,G,R,support,series)
from countcover import Z,decode
from fineslack import constants,coins,over,err,rec,p2
from fineprice import table,params
def proof():
    nrow=terms=cap=0
    ss=small()
    L,U,A=limits()
    for a in range(11):
        assert 1<<L[a]<=prod(ss[:a])**G<1<<(L[a]+1)
        assert 1<<U[a]>=prod(ss[10-a:10])**G
    for b in range(65):
        assert 1<<A[b]<=prod(ss[10:10+b])**G<1<<(A[b]+1)
    with (Path(__file__).parent/'receipts/countcover.txt').open() as f:
        for line in f:
            j,l,B,H1,u,r,H,E=map(int,line.split()[1:])
            d=[decode(next(f)) for i in range(2)]
            assert next(f).startswith('price ')
            for z in d:
                for m,n in counts(H1):
                    xx=[L[m],min(U[m],H1-A[n]),max(L[m],H1-n*B*G)]
                    xx=[q for q in xx if q<=U[m] and q<=H1-A[n]]
                    v=0;e=G*max(m,1)*max(n,1)
                    for (a,b,t),w in z.items():
                        if m<a or n<b:continue
                        h=max(q*a*max(n,1)+min(n*B*G,H1-q)*b*max(m,1) for q in xx)
                        x,y=maxmean(B,H1,m,n,a,b)
                        assert x==h and e==y*G
                        if not t:
                            assert prod(ss[10-a:10])*(1<<(b*B))<=1<<(u+8)
                            cap+=1
                        v+=(max(0,t*e-x) if t else e)*comb(m,a)*comb(n,b)*w
                        terms+=1
                    assert v*3**m>=4**m*2**n*e*Z
                    nrow+=1
    print('coverage comparisons',nrow,'terms',terms,'constants',cap,'PASS')
def products():
    # Small dense convolutions and exact products of selected primes.
    nprod=ndense=0
    for a in range(5):
        for c in range(2):
            if (a,c) not in first():continue
            x,p=first()[a,c]
            for b in range(3):
                y,v=series(18)[b]
                k,t=data(18,a,b,c)
                assert k==x+y
                d=[0]*len(t)
                for i,z in enumerate(p):
                    if z:
                        for j,h in enumerate(v):
                            if j+i<len(d):d[i+j]+=z*h
                assert [top(u,S) for u in d]==t
                ndense+=len(t)
                ref=Counter()
                for q in combinations(small()[:10],a):
                    if int(3 in q)!=c:continue
                    z=(prod(q)**R).bit_length()-1
                    for r in combinations(small()[10:30],b):
                        h=z+sum((n**R).bit_length()-1 for n in r)
                        P=prod(q+r)**R
                        assert 1<<h<=P<=1<<(h+int(a>0)+b)
                        ref[h]+=S//prod(n-1 for n in q+r)
                        nprod+=1
                assert all(t[i-k]>=u for i,u in ref.items())
    print('dense coefficients',ndense,'direct products',nprod,'PASS')
def sieve():
    n=1<<22
    st=bytearray(n//2)
    for i in range(3,2048,2):
        if not st[i//2]:
            h=i*i//2
            st[h::i]=b'\1'*((len(st)-1-h)//i+1)
    return (i for i in range(3,n,2) if not st[i//2])
def exact():
    from intervalmass import shift
    from edgeweight import mass
    v=Counter();w=Counter();l=Counter();s=0
    for p in sieve():
        s+=1
        if p>1<<18:
            k=(p**8).bit_length()
            w[k]+=top(S,p-1)
        if p>1<<20:
            k=(p**R).bit_length()
            v[k]+=top(S,p-1)
        r=p*p
        while r<1<<30:
            k=(r**8).bit_length()
            l[k]+=top(S*(p**64).bit_length(),64*(r//p)*(p-1))
            r*=p
    m,t=positions(22)
    # Reconstruct available extra virtual capacities after subtracting the small-prime cells.
    z,y=positions(20)
    assert z==m
    c=Counter()
    for k,q in enumerate(t,m):c[k]=q-(y[k-m] if k-m<len(y) else 0)
    for k in sorted(v):
        left=v[k]
        for i in range(k-shift(k),k+1):
            a=min(left,c[i-1])
            c[i-1]-=a;left-=a
        assert not left
    a=b=0
    for k in sorted(w,reverse=True):
        a+=w[k];b+=ceil(S*mass(k,1,k==176))
        # The true sum here is bounded even after rounding the individual terms up.
        assert a<=b
    A,T=coins(22)
    h={k:p+q for k,p,q in T}
    assert all(h[k]>=q for k,q in l.items())
    print('odd primes',s,'virtual cells',len(v),'prime tails',len(w),'higher powers',len(l),'PASS')
def steps():
    n=0
    for j in (226,236,246,256,288):
        for B in (18,22,30,42,48):
            for t in (22,31,40,53):
                l=30*t+3*(j-256)
                u,r,H,E=params(j,l,B)
                f=table(B,u,r,H,E)
                assert all(0<w<=q<=2*w for w,q in zip(*f))
                x,y=rec(B,H,E)
                for k in range(len(x)):
                    g=over(E,k)
                    m=161 if k+8*E>=240 else 281
                    assert (g*g*10**9)**8<<k >= (4*m*m*188*(3150+27*E)*(1<<E)*S*S)**8
                    assert y[k]<=x[k]<=2*y[k]
                    assert x[k]<=top(19*S,20)+err(k)
                    n+=1
    print('steps',n,'PASS')
if __name__=='__main__':
    constants();proof();products();exact();steps()

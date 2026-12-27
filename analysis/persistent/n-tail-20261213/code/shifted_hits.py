# python3 -I -B -S code/shifted_hits.py
"""Shifted powers. Finite boxes, torsion quotients, true labels and constants."""
from itertools import product
from collections import Counter,defaultdict
from math import lcm,gcd,prod
from fractions import Fraction as F
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
R=Random(763); C=Counter()
def size(S):
    A=set(S)
    for y in S:
        for j in range(len(y)):A.add(y[:j]+(y[j]+1,)+y[j+1:])
    return len(A)
def compressed(S):
    n=len(S);m=len(next(iter(S)));k=size(S)
    for j in range(m):
        H=Counter(y[:j]+y[j+1:] for y in S)
        S={x[:j]+(l,)+x[j:] for x,z in H.items() for l in range(z)}
        a=size(S)
        assert a<=k and len(S)==n
        C["smaller"]+=a<k;k=a;C["steps"]+=1
    assert all(prod(z+1 for z in y)<=n for y in S)
    assert k*n.bit_length()>=(m+1)*n
for m in range(1,6):
    for n in range(1,40):
        compressed({tuple(R.randrange(-2,3) for _ in range(m)) for __ in range(n)})
primes=[2,3,5,7,11,13]
def trial(U,N):
    # Z=(component in the A direction, nonzero quotient, torsion tuple).
    T=[]
    for i in range(N):
        x=F(R.choice(primes[:4]),R.choice(primes[:3]))
        a=F(R.randrange(5),R.choice([1,1,1,2,3,5]))
        u=tuple(R.randrange(2) if R.randrange(4)==0 else 0 for _ in primes)
        T.append((a,x,u))
    S=set(T);s=len(S);Y=Counter((a%1,x,z) for a,x,z in S)
    full=set();keep=set();lost=0;maps=defaultdict(Counter)
    weights=Counter(x for a,x,z in S)
    for v in primes:
        def f(y):
            a,x,z=y
            return a*v%1,v*x,tuple(w*v%p for p,w in zip(primes,z))
        group=defaultdict(list)
        for y in Y:group[f(y)].append(y)
        wanted={max(g,key=lambda y:Y[y]) for g in group.values()}
        l=s-sum(Y[y] for y in wanted);lost+=l
        C["same_lost"]+=l
        count=0
        for a,x,z in S:
            _,w,d=f((a,x,z))
            if (a%1,x,z) in wanted:
                maps[w][v]+=1;count+=1
            for i in range(U):
                p=(a*v+i,w,d);full.add(p)
                if (a%1,x,z) in wanted:keep.add(p)
        assert count==s-l
    assert 2**lost<=s**s
    M=sum(max(x.values()) for x in maps.values())
    assert U*M<=len(keep)<=len(full)
    allw={v*w for v in primes for w in weights}
    M0=sum(max(weights[w/v] for v in primes) for w in allw)
    assert (s+M0)*s.bit_length()>=(len(primes)+1)*s and M>=M0-lost
    C["cross_lost"]+=s*len(primes)-M0;C["groups"]+=1
for n in range(1,145):
    trial(2,n)
def arithmetic():
    # Real non-rational-power points with many power labels at a given place.
    for p in fk.primes_upto(1000):
        if p<=5 or p%4!=3:continue
        d=lcm(*fk.periods(p))
        if d>200 or any(q>5 for q in fac(d)):continue
        for e in (1,2):
            mod=p**e
            # A and a synthetic lift, preserve all labels mod p^e.
            A=(pow(9,p**(e-1),mod),pow(25,p**(e-1),mod))
            theta={tuple(pow(a,j,mod) for a in A) for j in range(d)}
            src=sorted(theta)[:10]
            rows=[(x+mod*(k+1),y+mod) for k in range(2) for x,y in src]
            Z={(x**v*A[0]**u,y**v*A[1]**u) for x,y in rows for v in (3,5,7) for u in range(3)}
            assert len(Z)==9*len(rows)
            assert all((x%mod,y%mod) in theta for x,y in Z)
            C["residue"]+=len(Z);C["primes"]+=1
arithmetic()
from decimal import Decimal as D,getcontext
getcontext().prec=100
for j in [8,10,30,60,200]:
    K=D(10)**j
    assert 4*K.ln()+1<K/2 and K**2/3000>8
    for l in range(3):
        for v in [D(1)/32,D(1)/3,D(23)/288]:
            assert 1/(1-D(2)**(-v))<48
print(dict(C))

# python3 -I -B -S code/tensor_filter.py
"""Tensor lattice heights, Fibonacci kernels, true p-adic multiplicity and cuts."""
from collections import Counter
from itertools import product
from math import prod,lcm,gcd,isqrt
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from hankel_box import det
R=Random(748);C=Counter()
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def gram(A):return [[dot(x,y) for y in A] for x in A]
def ten(X,Y):return [[dot(x,y) for y in zip(*Y)] for x in zip(*X)]
def lattice():
    for r in range(1,7):
        for _ in range(60):
            # K has chosen basis with all singular values >= a.
            a=R.randrange(1,16)
            X=[[a*(i==j) for j in range(r)]+[R.randrange(-7,8) for _ in range(3)] for i in range(r)]
            t=R.randrange(1,13)
            Y=[[t*R.randrange(-7,8) for _ in range(r+1)] for i in range(r)]
            u=det(gram(X));v=det(gram(Y))
            if v==0:continue
            z=ten(X,Y);tr=sum(dot(x,x) for x in z)
            assert u>=a**(2*r) and v*r**r>=t**(2*r)
            assert tr**r>=r**r*u*v and tr>=(a*t)**2
            C["Gram"]+=1
    # A table of integral rows with coordinates in {-1,0,1}.  G is full.
    for m in (3,5,7,20,40,80,240):
        q=[1,1]
        E=[[1,-1]+[0]*(m-2)]
        for i in range(2,m):
            q.append(q[-1]+q[-2])
            E.append([0]*(i-2)+[1,1,-1]+[0]*(m-1-i))
        assert all(dot(q,z)==0 for z in E)
        assert det(gram(E))==dot(q,q)
        for k in range(1,7):
            # The minimal defect is k and the tensor norm is exactly exp(k c).
            tr=dot(q,q)**k
            if m**k<=20000:
                assert sum(prod(r)**2 for r in product(q,repeat=k))==tr
                C["sharp tensor"]+=1
            C["sharp"]+=1
def valuation(x,p):
    assert x
    u=0
    while x%p==0:x//=p;u+=1
    return u
def primes():
    ps=[p for p in fk.primes_upto(400) if p>5 and p%4==3 and
        all(q in (3,5) for q in fac(lcm(*fk.periods(p))))]
    A=(9,25)
    for i in range(0,len(ps)-1):
        group=ps[i:i+3]
        Q=lcm(*(t for p in group for t in fk.periods(p)))
        if Q>5000:continue
        base={p:min(valuation(a**Q-1,p) for a in A) for p in group}
        for b in range(1,6):
            for k in range(1,b+1):
                # Positive sum of all multilinear products indexed by k-subsets.
                n=[R.randrange(1,9) for _ in range(b)]
                axis=[R.randrange(2) for _ in range(b)]
                m=[A[h]**(Q*j)-1 for j,h in zip(n,axis)]
                def value(ms):return sum(prod(y) for y in __import__('itertools').combinations(ms,k))
                assert value(m)>0
                for h in range(k):assert value(m[:h]+[0]*(b-h))==0
                for p,e in base.items():
                    mod=p**(k*e+1)
                    vals=[(pow(A[h],Q*j,mod)-1)%mod for j,h in zip(n,axis)]
                    z=value(vals)%mod
                    assert z%(mod//p)==0
                    C["exact"]+=int(z!=0)
                    C["divisibility"]+=1
def avoid():
    for p in fk.primes_upto(600):
        if p<=5 or p%4!=3:continue
        d=lcm(*fk.periods(p))
        if any(q not in (3,5) for q in fac(d)):continue
        for x,y in product(range(-5,6),repeat=2):
            if x==y==0:continue
            a=pow(9,x,p)*pow(25,y,p)%p
            f=next(j for j in range(1,d+1) if pow(a,j,p)==1)
            hist=Counter(pow(a,j,p) for j in range(d) if gcd(j,d)==1)
            assert len(hist)==sum(gcd(j,f)==1 for j in range(f))
            assert len(set(hist.values()))==1
            l=max(abs(x),abs(y))
            z=abs(9**(f*max(0,x))*25**(f*max(0,y))-9**(f*max(0,-x))*25**(f*max(0,-y)))
            assert z and z%p==0 and 15*f<=30*len(hist) and z<225**(l*f)
            C["characters"]+=1
lattice();primes();avoid()
print(dict(C))

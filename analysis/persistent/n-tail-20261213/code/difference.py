#!/usr/bin/env python3
"""Here: python3 -I -B -S code/difference.py"""
from math import gcd,prod,isqrt,lcm
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from functools import cache

@cache
def G(m):
    assert m>0
    return gcd(9**m-1,25**m-1)

def bareiss(a):
    n=len(a)
    b=[list(row) for row in a]
    prev=1;sgn=1
    for i in range(n):
        k=next((k for k in range(i,n) if b[k][i]),None)
        if k is None:return 0
        if k!=i:b[k],b[i]=b[i],b[k];sgn=-sgn
        t=b[i][i]
        for k in range(i+1,n):
            for j in range(i+1,n):
                u=b[k][j]*t-b[k][i]*b[i][j]
                q,r=divmod(u,prev);assert not r
                b[k][j]=q
        prev=t
    return sgn*prev

def content(matrix):
    # Integer row operations on the transpose, then multiply pivots.
    a=[list(z) for z in zip(*matrix)]
    s=1
    for i in range(len(matrix)):
        while True:
            k=min((j for j in range(i,len(a)) if a[j][i]),key=lambda j:abs(a[j][i]))
            a[k],a[i]=a[i],a[k]
            for j in range(i+1,len(a)):
                if a[j][i]:
                    q=a[j][i]//a[i][i]
                    a[j]=[x-q*y for x,y in zip(a[j],a[i])]
            if all(t[i]==0 for t in a[i+1:]):break
        s*=abs(a[i][i])
    return s

def cleaned(x):
    assert x>0
    while (q:=gcd(x,15))>1:x//=q
    return x

def shape(T,a,b,full=False):
    M=len(T)
    assert M>=2 and len(set(T))==M and T[0]==0
    B=sorted(9**u*25**v for u in range(a) for v in range(b))
    mat=[[x**t for x in B] for t in T]
    P=prod(G(y-x) for x,y in combinations(T,2))
    if full:
        assert a==b==M
        c=content(mat)
        if M<=3:
            d=0
            for cols in combinations(range(M*M),M):
                d=gcd(d,bareiss([[z[j] for j in cols] for z in mat]))
            assert d==c
        assert cleaned(c)==P
        return P
    assert a*b==M
    v=bareiss(mat)
    assert 0<v<prod(x**t for x,t in zip(B,T))
    assert v%P==0
    # prime exponents in the 3- and 5-parts and real height bound
    U=sum(i//b*t for i,t in enumerate(T[::-1]))
    V=sum(i//a*t for i,t in enumerate(T[::-1]))
    assert v%(9**U*25**V*P)==0
    dist=sum(y-x for x,y in combinations(T,2))
    assert sum(i//b*t for i,t in enumerate(T))-U<=F(dist,b)
    assert sum(i//a*t for i,t in enumerate(T))-V<=F(dist,a)
    assert P**M < 9**(a*dist)*25**(b*dist)
    return P

def test():
    rng=Random(159);nf=nr=0
    for M in range(2,7):
        trials=[tuple([0]+sorted(rng.sample(range(1,17),M-1))) for _ in range(18)]
        trials+=[tuple(range(0,5*M,5)),tuple(range(0,3*M,3)),tuple(range(0,8*M,8))]
        for t in trials:
            shape(t,M,M,True);nf+=1
            for a in range(1,M+1):
                if M%a==0:shape(t,a,M//a);nr+=1
    for a,b in ((3,3),(4,2),(2,4),(4,3),(5,2)):
        for _ in range(10):
            t=[0]+sorted(rng.sample(range(1,81),a*b-1))
            shape(t,a,b);nr+=1
    print("full-minor gcd and rectangular tests",nf,nr)
    for t in ((0,3,6,9),(0,2,4,6,8),(0,27,30,33)):
        v=shape(t,len(t),len(t),True)
        print(t,v,fk.factorize(v))
    # Sharpness of the difference multiplicity for a p-primary subgroup
    for p in fk.inert_primes(7,1200):
        h,g=fk.periods(p);D=lcm(h,g)
        assert G(D)%p==0
    for base in (9,25):
        for a in range(1,12):
            m=2**a
            if a>=3:assert pow(base,2**(a-3),m)==1 and (a==3 or pow(base,2**(a-4),m)!=1)

def projected():
    rng=Random(160)
    trials=hit=0
    for m in range(3,8):
        for mode in range(3):
            for _ in range(15):
                C={(0,0)}
                while len(C)<m:
                    x,y=rng.randrange(-5,6),rng.randrange(-5,6)
                    C.add((x,2*x) if mode==0 else (3*x,y) if mode==1 else (x,y))
                a,b=map(min,zip(*C))
                X=sorted(9**(u-a)*25**(v-b) for u,v in C)
                T=[0]+sorted(rng.sample(range(1,50),m-1))
                v=bareiss([[x**t for x in X] for t in T])
                assert 0<v<prod(x**t for x,t in zip(X,T))
                for p in fk.primes_upto(200):
                    if p in (3,5):continue
                    d=lcm(*(fk.order(x*pow(X[0],-1,p)%p,p) for x in X))
                    k=sum((j-i)%d==0 for i,j in combinations(T,2))
                    assert v%p**k==0
                    trials+=1;hit+=k>0
    print('sublattice tests, nontrivial orders hit',trials,hit)

def progression():
    n=0;repeat=0
    for x in range(1,36):
        for d in range(1,17):
            for s in range(1,25):
                T=sorted(set(range(0,s*d,d))|set(range(x,x+(2*s-1)*d,d)))
                M=len(T);assert 2*s<=M<=3*s-1
                ns=range(x,x+s*d,d)
                dist=sum(b-a for a,b in combinations(T,2))
                assert dist<=M*M*(T[-1]-T[0])//4
                P=prod(G(m) for m in ns)
                A=prod(G(b-a) for a,b in combinations(T,2))
                assert A%P**s==0
                for m in ns:
                    assert sum((t+m) in T for t in T)>=s
                if any(gcd(G(k),G(k+d))>8 for k in ns):repeat+=1
                h=s*isqrt(M)
                assert P.bit_length()*h<=5*dist or P**h<3**(5*dist)
                n+=1
    print('discrete progression checks, overlapping factors',n,repeat)

def direct():
    n=0
    for M in range(2,401):
        for a in range(1,isqrt(M)+1):
            b=M//a
            if a*b!=M:continue
            for j in range(M+1):
                l,t=divmod(j,b)
                r=b*l*(a-l)+t*(a-1-2*l)
                assert b*r==j*(M-j)-t*(b-t)
                n+=1
    print("coordinate ranges",n)
    for M in range(2,25):
        for s in range(1,M+1):
            if 2*s<=M<=3*s-1:assert (5*M*M)**2<=s*(32*s*isqrt(M))**2
    assert (6**2*3**3)<(4*8)**2 and F(19,2)**4/2<4096
    for j in range(1,2001):
        eps=F(j,1000)
        k=-int(-F(15,2)//eps)
        N=k*k-1
        assert F(15,2*k)<=eps and (N-1)*((N+1)//2)<=4096/eps**4
    print("effective weak fourth-power constants OK")

if __name__=="__main__":
    assert __debug__
    test();projected();direct();progression()

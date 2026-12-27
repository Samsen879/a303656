# python3 -I -B -S code/carry_units.py
"""Exact ranks for the one-axis carry, short slopes, and the last jet model."""
from collections import Counter
from math import prod,gcd
from itertools import product
from random import Random
C=Counter()
def rad(d):return prod(i for i in range(2,d+1) if d%i==0 and all(i%j for j in range(2,int(i**.5)+1)))
def rank(rows,p=1000003):
    B={}
    for v in rows:
        for j,z in enumerate(v):
            if not z%p:continue
            if j not in B:
                B[j]=[b*pow(z,-1,p)%p for b in v];break
            v=[(a-z*b)%p for a,b in zip(v,B[j])]
    return len(B)
def phi(n):return sum(gcd(i,n)==1 for i in range(n))

for d in sorted({3**i*5**j*7**h for i in range(8) for j in range(6) for h in range(3)
                 if 8<=3**i*5**j*7**h<=1500}|{11**2,13**2,17**2,11**3,19**2,23**2}):
    b=d//rad(d)
    if b<3:continue
    T=(b-1)//2
    assert phi(d)>T
    rows=([w*i%d-w*i for i in range(2,T+1)] for w in range(1,d) if gcd(w,d)==1)
    assert rank(rows)==T-1
    C['d']+=1;C['cols']+=T-1
    for s in range(d):
        groups={}
        for i,j in product((0,1),range(T+1)):
            z=(i*s+j)%d
            groups.setdefault(z%b,[]).append(z)
        assert max(map(len,groups.values()))<=2
        equality=sum(len(L)-len(set(L)) for L in groups.values())
        assert equality==max(0,T+1-min(s,d-s))
        C['slope']+=1
        C['short']+=equality>0
rng=Random(78)
for B,s in product((2,4,6,10,16,30),(1,2,3,4,6,8,9)):
    G=B**(s+1)-1
    if B**s>=G:continue
    def rep(z):
        z%=G
        return [z//B**j%B for j in range(s+1)]
    def mul(u,v):
        return [sum(a*v[(j-i)%(s+1)] for i,a in enumerate(u)) for j in range(s+1)]
    def value(v):return sum(a*B**i for i,a in enumerate(v))
    for _ in range(40):
        u,v=(rng.randrange(G) for j in range(2))
        a,b=rep(u),rep(v)
        assert max(a)<B and value(a)==u
        w=mul(a,b)
        assert mul(b,a)==w and value(w)%G==u*v%G
        for i in range(s+1):
            assert value(a[-i:]+a[:-i])%G==u*B**i%G
        C['digits']+=1
for G,primes in [(101,[101]),(997,[997]),(11*31,[11,31]),(19*43,[19,43]),(13*17*31,[13,17,31])]:
    for n in range(2,5):
        for _ in range(8):
            F=[rng.randrange(-2,3)*rng.choice([1,primes[0]]) for j in range(n)]
            if not any(F):continue
            cnt=sum(sum(a*pow(x,i,G) for i,a in enumerate(F))%G==0 for x in range(G))
            assert cnt<=gcd(*F,G)*(n-1)**len(primes)
            C['roots']+=1
# exhaustive near the actual scale, not just the weaker guaranteed one
for G in (31,101,173,11*19,353):
    smax=3
    bad=set()
    for s in range(1,smax+1):
        B=(G//2)**(1/(s+1))/2
        H=max(1,int(B))
        for a in product(range(-H,H+1),repeat=s+1):
            if any(a):
                bad.update(x for x in range(G) if sum(c*pow(x,i,G) for i,c in enumerate(a))%G==0)
    C['strong_fail']+=len(bad)==G
    if len(bad)<G:
        x=min(set(range(G))-bad)
        for s in range(1,smax+1):
            H=1
            while len({sum(c*pow(x,i,G) for i,c in enumerate(a))%G
                       for a in product(range(-H,H+1),repeat=s+1)})<G:
                H+=1
            assert H<=4*G**(1/(s+1))
            C['cover']+=1
print(C)

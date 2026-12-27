from functools import cache
from itertools import combinations
from math import isqrt
L=3**15+5**10
U=3**16+1
S=sorted({3**c+5**d for c in range(16) for d in range(11)})
Q=1000
assert len(S) == 175 and S[-1] == L and min(3**16+1, 5**11+1) == U
assert U-L == 18932190 and 1000**11 > U-L
primes=[]
for p in range(2,isqrt(S[-1]-S[0])+1):
    if all(p%q for q in primes if q*q<=p):
        primes.append(p)

@cache
def factors(m):
    out=[]
    for p in primes:
        if p*p>m:
            break
        if m%p==0:
            if p>=Q and p%4==3:
                out.append(p)
            while m%p==0:
                m//=p
    if m>=Q and m%4==3:
        out.append(m)
    return out

P={s:set() for s in S}
for s,t in combinations(S,2):
    for p in factors(t-s):
        P[s].add(p)
        P[t].add(p)

def odd(x,p):
    parity=0
    while x%p==0:
        x//=p
        parity^=1
    return parity

assert odd(7, 7) and not odd(49, 7) and odd(343, 7)

B={(p,s%p): [] for s in S for p in P[s]}
for s in S:
    for p in P[s]:
        B[p,s%p].append(s)

def shared(n,s,p):
    return odd(n-s,p) and any(t!=s and odd(n-t,p) for t in B[p,s%p])

# Seed only two-anchor actual lifts. Targets outside the set miss at least eleven anchors.

for e in range(2):
    F=sorted({3**c+5**d for c in range(1,16) for d in range(e,11,2)},key=lambda s:(len(P[s]),s))[:12]
    hits=set()
    for s,t in combinations(F,2):
        for p in P[s]:
            for q in P[t]:
                if p==q:
                    if (s-t)%p:
                        continue
                    b,D=s%p,p
                else:
                    b,D=s+p*((t-s)*pow(p,-1,q)%q),p*q
                for n in range(b+((L-b)//D+1)*D,U,D):
                    if n%3!=pow(5,e,3) and shared(n,s,p) and shared(n,t,q):
                        hits.add(n)
    best=max((sum(any(shared(n,s,p) for p in P[s]) for s in F) for n in hits),default=1)
    minimum=12
    for n in hits:
        deficit=0
        for s in S:
            if s % 3 == n % 3:
                continue
            if not any(shared(n,s,p) for p in P[s]):
                deficit += 1
                if deficit == 12:
                    break
        minimum = min(minimum, deficit)
    print(e,F,len(hits),best,minimum,flush=True)
    assert (len(hits), best, minimum) == ((45812, 4, 12), (51195, 5, 12))[e]

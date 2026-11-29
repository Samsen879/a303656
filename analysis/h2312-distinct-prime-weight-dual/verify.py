from collections import Counter
from functools import lru_cache
from itertools import combinations, product

H = 2312
assert H == 3**7+5**3

def powers(b):
    n = 1
    while n < H:
        yield n
        n *= b

S = frozenset(x+y for x,y in product(powers(3),powers(5)) if x+y<H)
Z = sorted(S|{H})
assert len(S)==37

def valuation(n,p):
    assert n
    v = 0
    while not n%p:
        n //= p
        v += 1
    return v

def legal(n,p,e):
    n %= p**e
    if not n:
        return True
    v = valuation(n,p)
    return (e-v==1 or (n>>v)%4==1) if p==2 else v%2==0

def hit(a,p,e,F=S):
    return frozenset(h for h in F if not legal(a-h,p,e))

def head(p,literal=False):
    L = max(valuation(y-x,p) for x,y in combinations(Z,2))
    E = L+4 if p==2 else 2*((L+1)//2)+2
    out = {frozenset()}
    for e in range(1 if literal else 2,E+1,1 if literal or p==2 else 2):
        q = p**e
        if literal:
            A = range(q)
        elif p==2:
            A = {(h+3*(q//4))%q for h in S}
        else:
            m = q//p
            A = (r+j*m for r in {h%m for h in S} for j in range(p))
        out.update(hit(a,p,e) for a in A if legal(a-H,p,e))
    return E,out

E,A = head(2)
F,B = head(3)
assert (E,F,len(A),len(B))==(13,8,95,48)
assert A==head(2,True)[1] and B==head(3,True)[1]
Dall = {S-a-b for a,b in product(A,B)}
Dmin = sorted((D for D in Dall if not any(R<D for R in Dall)),
              key=lambda D:(len(D),sorted(D)))
assert (len(Dall),len(Dmin))==(1126,63)

@lru_cache(None)
def primes(n):
    assert n>0
    ans = set()
    d = 2
    while d*d<=n:
        if n%d==0:
            if d>=7 and d%4==3:
                ans.add(d)
            while n%d==0:
                n//=d
        d+=1
    if n>=7 and n%4==3:
        ans.add(n)
    return frozenset(ans)

def edge(x,y):
    return primes(abs(x-y))

def collision_primes(D):
    return frozenset().union(*(edge(x,y) for x,y in combinations(D,2)))

def buckets(D,p):
    return {frozenset(h for h in D if h%p==r) for r in {x%p for x in D}}

cliques = [(6,152,368,854),(86,134,734,854),(2,8,152,248),
           (706,730,754,1354),(28,268,652,2188),(52,244,628,868),
           (10,106,126,706),(128,152,248,368),(8,10,26,706),
           (6,134,730,1354)]
for C in cliques:
    assert set(C)<=S and all(not edge(x,y) for x,y in combinations(C,2))
left = [D for D in Dmin if not any(set(C)<=D for C in cliques)]
assert len(left)==15

def upper(D,w):
    c = [max(sum(w[h] for h in A) for A in buckets(D,p))
         for p in collision_primes(D)]
    return sum(sorted(c+[max(w.values())]*3)[-3:])

W = ["111110","1201012","1221201","1012021","1212101","1111111",
     "1111111","1111011","1111111","1011112","10111111","01111111",
     "01111111","00121111","01111111"]
scores = []
for i,(D,s) in enumerate(zip(left,W)):
    assert len(s)==len(D)
    w = dict(zip(sorted(D),map(int,s)))
    score = sum(w.values()),upper(D,w)
    if i!=7:
        assert score[0]>score[1]
    else:
        assert score==(6,6)
    scores.append(score)

D = left[0]
assert D=={6,8,34,134,634,706}
assert legal(202-H,2,9) and legal(3041-H,3,8)
assert D == S-hit(202,2,9)-hit(3041,3,8)
bad_repeat = [(7,2,13),(7,2,1),(11,2,7)]
assert all(legal(a-H,p,e) for p,e,a in bad_repeat)
assert D == frozenset().union(*(hit(a,p,e,D) for p,e,a in bad_repeat))
assert scores[0]==(5,4)

D = left[7]
assert D=={8,26,82,126,368,634,730}
assert legal(418-H,2,9) and legal(449-H,3,6)
assert D == S-hit(418,2,9)-hit(449,3,6)
A = D-{368}
assert all(len(C&A)<=2 for p in collision_primes(D) for C in buckets(D,p))
forced = {(p,C&A) for p in collision_primes(D) for C in buckets(D,p)
          if 368 in C and len(C&A)==2}
assert forced == {(11,frozenset((82,126))),(19,frozenset((26,634)))}
for p,C in forced:
    remain = A-C
    assert len(remain)==4 and 8 in remain
    for h in remain-{8}:
        x,y = sorted(remain-{8,h})
        assert not any(q!=r for q in edge(8,h)-{p} for r in edge(x,y)-{p})

half = [(11,(26,730)),(11,(82,126,368)),(19,(26,368,634)),
        (19,(8,730)),(23,(82,634)),(59,(8,126))]
assert all(frozenset(C) in buckets(D,p) for p,C in half)
assert Counter(h for p,C in half for h in C)==Counter({h:2 for h in D})
assert max(Counter(p for p,C in half).values())==2

print("heads / minima / clique-excluded",len(Dall),len(Dmin),len(Dmin)-len(left))
print("weight / distinct-prime upper",scores)
print("tight residual / fractional rows / integer completion",sorted(D),len(half),0)


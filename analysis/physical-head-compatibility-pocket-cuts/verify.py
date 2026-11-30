from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt, prod

def shifts(H):
    def powers(b):
        x = 1
        while x < H:
            yield x
            x *= b
    return frozenset(a+b for a,b in product(powers(3),powers(5)) if a+b < H)

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def inert_factors(n):
    d = 2
    while d*d<=n:
        if n%d==0:
            if d>=7 and d%4==3:
                yield d
            while n%d==0:
                n//=d
        d+=1
    if n>=7 and n%4==3:
        yield n

def legal(n,p,e):
    n %= p**e
    if not n:
        return True
    v = 0
    while n%p==0:
        n//=p
        v+=1
    return (e-v==1 or n%4==1) if p==2 else v%2==0

def hit(S,row):
    p,e,a = row
    return frozenset(h for h in S if not legal(a-h,p,e))

def colors(F):
    G = defaultdict(set)
    for x,y in combinations(sorted(F),2):
        for p in inert_factors(y-x):
            G[p,x%p].update((x,y))
    return dict(G)

def obstruction(F,k,pocket):
    G = [(p,A) for (p,r),A in colors(F).items() if (p,r) not in pocket]
    if len(F)==k+1:
        assert not G
    else:
        assert len(F)==k+2 and all(len(A)==2 for p,A in G)
        assert all(p==q or A&B for (p,A),(q,B) in combinations(G,2))

def in_pocket(row,pocket):
    p,e,a = row
    return p>=7 and (p,a%p) in pocket

def physical(H,n,x,y,k,rows,X,Y,pocket):
    S = shifts(H)
    assert n==H+x*x+y*y and sum(p>=7 for p,e,a in rows)<=k
    assert len({p for p,e,a in rows})==len(rows)
    assert all((p in (2,3) or (p>=7 and p%4==3 and prime(p)))
               and n%p**e==a and legal(a-H,p,e) for p,e,a in rows)
    assert frozenset().union(*(hit(S,r) for r in rows))==S
    heads = {r[0]:hit(S,r) for r in rows if r[0]<7}
    assert heads[2] in X and heads[3] in Y
    assert sum(in_pocket(r,pocket) for r in rows)==1

H = 868
S = shifts(H)
P = {(19,7),(23,3)}
xr = [(2,7,62),(2,7,100)]
yr = [(3,4,58),(3,2,2),(3,2,4),(3,2,5)]
assert all(legal(a-H,p,e) for p,e,a in xr+yr)
X = [hit(S,r) for r in xr]
Y = [hit(S,r) for r in yr]
assert (len(set(X)),len(set(Y)))==(2,4)

tests = [
    [(26,86,126,634,854),(4,10,28,106),(4,26,86,634,854),(4,10,28,106)],
    [(26,32,128,706),(2,10,28,34),(26,32,128,706),(10,28,34,82)],
]
for i,A in enumerate(X):
    for j,B in enumerate(Y):
        F = set(tests[i][j])
        assert F<=S-A-B
        obstruction(F,3,P)

def fractional(mix,d,previous=False):
    use,coverage = Counter(),Counter()
    left = right = pocket = rank = 0
    for p,e,a,m in mix:
        row = (p,e,a)
        assert p in (2,3) or (p>=7 and p%4==3 and prime(p))
        assert 0<=a<p**e and legal(a-H,p,e)
        A = hit(S,row)
        use[p] += m
        for h in A:
            coverage[h] += m
        left += m*(p==2 and A in X)
        right += m*(p==3 and A in Y)
        pocket += m*in_pocket(row,P)
        rank += m*((len(A&{4,8,368})+1)//2)
        if previous:
            assert p!=2 or A!=hit(S,(2,2,1))
    assert max(use.values())<=d and min(coverage[h] for h in S)>=d
    assert sum(m for p,m in use.items() if p>=7)==3*d
    if previous:
        assert rank>=2*d
        assert prod(p**(e*m) for p,e,a,m in mix)==(
            2**3922*3**1200*(7*11*19)**1508)
    assert left+right>d+pocket
    return left,right,pocket,d

half = [(2,2,1,1),(2,7,100,1),(3,2,2,1),(3,2,4,1),
        (7,2,11,1),(7,2,35,1),(11,2,24,1),(11,2,18,1),
        (19,2,25,1),(19,2,33,1)]
assert fractional(half,2)==(1,2,0,2)

prior = [(2,4,8,209),(2,4,14,149),(2,5,12,112),(2,6,56,58),(2,7,100,226),
         (3,2,2,243),(3,2,5,58),(3,2,4,299),
         (7,2,23,80),(7,2,25,114),(7,2,11,78),(7,2,13,138),
         (7,2,17,95),(7,2,35,171),(7,2,19,56),(7,2,33,22),
         (11,2,24,200),(11,2,15,108),(11,2,17,17),(11,2,19,20),
         (11,2,16,114),(11,2,106,107),(11,2,18,188),
         (19,2,23,228),(19,2,82,261),(19,2,29,93),
         (19,2,33,2),(19,2,12,116),(19,2,31,15),(19,2,134,39)]
assert fractional(prior,754,previous=True)==(226,600,0,754)

physical(868,8024723518,10017,89019,3,
         [xr[0],yr[0],(7,2,35),(11,2,9),(19,2,7)],X,Y,P)

S1 = shifts(2312)
a,b = (2,7,82),(3,4,62)
A,B = hit(S1,a),hit(S1,b)
assert B==hit(S1,(3,4,35))
F = {10,82,106,126,706}
P1 = {(11,5)}
assert F<=S1-A-B and colors(F)=={(11,5):{82,126}}
obstruction(F,4,P1)
physical(2312,354074066,7455,17277,4,
         [a,b,(7,2,17),(11,2,115),(19,2,212),(23,2,83)],[A],[B],P1)

print("H868: 8 pairs; fractional excesses 1/2 and 72/754")
print("Physical pocket rows at H868 and H2312:",(19,2,7),(11,2,115))


from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, gcd
from functools import cache

def joint_tags(seed, periods, seed_weight, read):
    periods = tuple(lcm(*a) for a in zip(*periods))
    dims = tuple(gcd(a, b) for a, b in zip(seed, periods))
    def image(a):
        return tuple(u % d for u, d in zip(a, dims))
    w = Counter()
    for x in product(*(range(a) for a in seed)):
        w[image(x)] += seed_weight(x)
    result = Counter()
    for y in product(*(range(a) for a in periods)):
        if n := w[image(y)]:
            result[read(y)] += n
    return periods, dims, result

@cache
def tag(p, u, v):
    return (pow(3, 2*u, p) + pow(5, 5+18*v, p)) % p

t = 566731091
read = lambda z: (tag(43,*z), tag(127,*z))
live = lambda z: all(t % p != tag(p,*z) for p in (7,19,31,11,71))
P, g, H = joint_tags((315,5), ((21,7),(63,7)), live, read)
assert (P, g, len(H), sum(H.values())) == ((63,7), (63,1), 429, 9387)
# Literal augmented seed/exponent box check; no presumed product of marginals.
direct = Counter(read(z) for z in product(range(315),range(35)) if live(z))
assert H == direct
occ = Counter(read(z)[1] for z in product(*(range(a) for a in P)))
bucket = {}
for y in range(127):
    bucket.setdefault(occ[y],[]).append(y)
assert [len(bucket[a]) for a in sorted(bucket)] == [28,56,14,14,14,1]

ell, b = F(902277,10**6), F(1001775,10**6)
norm = F(43*127,42*126)
mass = sum(H.values())
T, K = 10**12, 2**16
lists = [[],[],[]]
reversed_ = []
protected = 0
for x in range(43):
    # One pass: a target y of row 2 removes exactly this surviving mass.
    seen = Counter()
    for (i,j), n in H.items():
        if i != x:
            seen[j] += n
    left = sum(seen.values())
    def score(S):
        mu = norm*F(len(S)*left-sum(seen[y] for y in S),mass*len(S))
        if mu <= b:
            return F(0)
        return F(len(S),43*127)*(mu-ell)*(mu-b)**2/(ell*b*b*mu)
    parent=score(range(127))*T
    lists[0].append(parent)
    total=0
    for k,S in sorted(bucket.items()):
        child=score(S)*T
        grandchildren=[score([y])*T for y in S]
        assert child <= sum(grandchildren)
        lists[1].append(child)
        lists[2].extend(grandchildren)
        l, r = int(child), sum(map(int,grandchildren))
        if l>r:
            reversed_.append((x,k,l,r))
        total += max(l,r)
    assert parent <= sum(score(S)*T for S in bucket.values())
    protected += max(int(parent),total)
floors=[]
for layer in lists:
    a=sum(int(K*x) for x in layer)
    lo,hi=a//K,(a+len(layer)-1)//K
    assert lo==hi
    floors.append(lo)
assert floors == [2404266,2814321,2835265]
assert sum(map(int,lists[2])) == 2834025
print("individually rounded partitions", [sum(map(int,x)) for x in lists])
assert protected == 2834046 and len(reversed_) == 5
assert (13,4,10016,10011) in reversed_
print(floors, protected, reversed_)

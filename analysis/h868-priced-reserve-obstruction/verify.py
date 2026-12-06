from itertools import combinations, product
from math import gcd, isqrt, prod

H, M = 868, 22191345792
assert H == 3**5+5**4

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = sorted({a+b for a,b in product(powers(3),powers(5)) if a+b<H})
assert len(S)==32
Z = S+[H]
FULL = (1<<len(S))-1

def bits(A):
    return sum(1<<S.index(h) for h in A)

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def factors(n):
    d = 2
    while d*d<=n:
        if n%d==0:
            yield d
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        yield n

def inert(p):
    return p>=7 and p%4==3 and prime(p)

def val(x,p):
    assert x
    v = 0
    while x%p==0:
        x//=p
        v+=1
    return v

def legal(x,p,e):
    x %= p**e
    if not x:
        return True
    v = val(x,p)
    return (e-v==1 or (x>>v)%4==1) if p==2 else v%2==0

def mask(p,e,a):
    return sum(1<<i for i,h in enumerate(S) if not legal(a-h,p,e))

def head_menu(p,literal=False):
    L = max(val(y-x,p) for x,y in combinations(Z,2))
    E = L+4 if p==2 else 2*((L+1)//2)+2
    out = {0:1}
    for e in range(1 if literal else 2,E+1,1 if literal or p==2 else 2):
        q = p**e
        if literal:
            A = range(q)
        elif p==2:
            A = {(h+3*(q//4))%q for h in S}
        else:
            m = q//p
            A = [r+j*m for r in {h%m for h in S} for j in range(p)]
        for a in A:
            if legal(a-H,p,e):
                B = mask(p,e,a)
                out[B] = min(q,out.get(B,q))
    return L,E,out

L,E,A = head_menu(2)
J,F,B = head_menu(3)
assert (L,E,J,F,len(A),len(B)) == (8,12,5,8,70,33)
assert A==head_menu(2,True)[2] and B==head_menu(3,True)[2]

heads = {}
for (a,m),(b,n) in product(A.items(),B.items()):
    D = FULL&~(a|b)
    heads[D] = min(m*n,heads.get(D,m*n))
assert len(heads)==725 and min(D.bit_count() for D in heads)==4
small = [D for D in heads if not any(E!=D and E&D==E for E in heads)]
assert len(small)==26

cliques = [(14,134,734),(6,26,134),(2,26,626),(706,730,754),
           (52,244,628),(152,248,368),(4,652,854),(2,626,734),(2,14,626)]

def incompatible(x,y):
    return not any(inert(p) for p in factors(abs(x-y)))

for C in cliques:
    assert all(incompatible(x,y) for x,y in combinations(C,2))
words = [bits(C) for C in cliques]
assert [D for D in small if not any(D&t==t for t in words)] == [
    bits((26,86,634,854))]
assert all(incompatible(86,h) for h in (26,634,854))
assert gcd(634-26,854-26)==4

special = {p for x,y in combinations(Z,2) for p in factors(y-x) if inert(p)}
ordinary = []
p = 7
while len(ordinary)<3:
    if p not in special and inert(p):
        ordinary.append(p)
    p+=4
P = tuple(sorted(special|set(ordinary)))
assert len(P)==36 and P[:3]==(7,11,19)

G = {}
for p in P:
    classes = {}
    for i,h in enumerate(S):
        a = h%p
        classes[a] = classes.get(a,0)|(1<<i)
    G[p] = tuple(classes.values())

def union(R):
    a = 0
    for b in R:
        a |= b
    return a

def union_cover(D,Q):
    options = [{a&D for a in G[p]} for p in Q]
    return any(union(R)==D for R in product(*options))

# Separate literal check of the two-class obstruction.
assert all(not union_cover(D,Q) for D in small for Q in combinations(P,2))

floor = prod(P[:3])**2
assert M//floor==10368
affordable = {D:m for D,m in heads.items() if m*floor<=M}
priced = {D:m for D,m in affordable.items()
          if not any(E!=D and E&D==E and n<=m
                     for E,n in affordable.items())}
assert (len(affordable),len(priced)) == (573,245)
triples = sorted((prod(Q)**2,Q) for Q in combinations(P,3))

def capacities(D):
    return {p:max((D&a).bit_count() for a in G[p]) for p in P}

counts, strict = [0,0,0], [0,0,0]
success = set()
for D,m in priced.items():
    c = capacities(D)
    for q,Q in triples:
        t = m*q
        if t>M:
            break
        counts[0]+=1
        strict[0]+=t<M
        if sum(c[p] for p in Q)<D.bit_count():
            continue
        counts[1]+=1
        strict[1]+=t<M
        if union_cover(D,Q):
            counts[2]+=1
            strict[2]+=t<M
            success.add((D,m,Q))
assert counts==[8879,16,2] and strict==[8863,13,0]
assert success == {(bits(D),10368,(7,11,19)) for D in
                   [(2,14,206,626,706),(26,86,126,634,854)]}

D = bits((4,6,52,126,244,628))
assert priced[D]==288
c = capacities(D)
q,Q = next((q,Q) for q,Q in triples if sum(c[p] for p in Q)>=6)
assert (q,Q,[c[p] for p in Q]) == (90231001,(7,23,59),[2,2,2])
assert 288*q>M

D = bits((2,6,126,134,626,706,734))
assert priced[D]==5184
Q = (7,11,19)
assert [capacities(D)[p] for p in Q]==[3,3,2]
assert 5184*prod(Q)**2<=M and not union_cover(D,Q)

R = ((2,7,62),(3,4,58),(7,2,35),(11,2,9),(19,2,7))
n,x,y = 8024723518,10017,89019
assert n==H+x*x+y*y and prod(p**e for p,e,a in R)==M
assert len({p for p,e,a in R})==len(R)
assert all(n%p**e==a and legal(a-H,p,e) for p,e,a in R)
assert union(mask(*row) for row in R)==FULL

print("heads / inclusion minima / two-row survivors",len(heads),len(small),0)
print("price-relevant heads / Pareto heads",len(affordable),len(priced))
print("triples / capacity passes / covers",counts,strict)
print("minimum and witness",M,n,x,y)


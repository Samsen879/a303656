from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod

H, M = 2312, 11739221923968
assert H == 3**7+5**3

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = sorted({x+y for x,y in product(powers(3),powers(5)) if x+y<H})
assert len(S)==37
Z = S+[H]
ALL = (1<<len(S))-1

def points(D):
    while D:
        b = D&-D
        yield b
        D ^= b

def bits(F):
    return sum(1<<S.index(h) for h in F)

def factors(n):
    d = 2
    while d*d <= n:
        if n%d==0:
            yield d
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        yield n

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def val(n,p):
    assert n
    v = 0
    while n%p==0:
        n//=p
        v+=1
    return v

def legal(n,p,e):
    n %= p**e
    if not n:
        return True
    v = val(n,p)
    return (e-v==1 or (n>>v)%4==1) if p==2 else v%2==0

def hit(p,e,a):
    return sum(1<<i for i,h in enumerate(S) if not legal(a-h,p,e))

def head(p,literal=False):
    L = max(val(y-x,p) for x,y in combinations(Z,2))
    E = L+4 if p==2 else 2*((L+1)//2)+2
    T = {0:1}
    for e in range(1 if literal else 2,E+1,1 if literal or p==2 else 2):
        q = p**e
        if literal:
            A = range(q)
        elif p==2:
            A = {(h+3*(q//4))%q for h in S}
        else:
            m = q//p
            A = (r+j*m for r in {h%m for h in S} for j in range(p))
        for a in A:
            if legal(a-H,p,e):
                U = hit(p,e,a)
                T[U] = min(q,T.get(U,q))
    return E,T

E,A = head(2)
F,B = head(3)
assert (E,F,len(A),len(B)) == (13,8,95,48)
assert A == head(2,True)[1] and B == head(3,True)[1]

heads = {}
for (a,m),(b,n) in product(A.items(),B.items()):
    D = ALL&~(a|b)
    heads[D] = min(m*n,heads.get(D,m*n))
assert len(heads)==1126

special = {p for x,y in combinations(Z,2) for p in factors(y-x)
           if p>=7 and p%4==3}
ordinary = []
p = 7
while len(ordinary)<4:
    if p not in special and prime(p):
        ordinary.append(p)
    p+=4
P = tuple(sorted(special|set(ordinary)))
assert len(P)==61 and P[:4]==(7,11,19,23)

G = {}
for p in P:
    R = {}
    for i,h in enumerate(S):
        a = h%p
        R[a] = R.get(a,0)|(1<<i)
    G[p] = tuple(R.values())

# If d>k, one row of any geometric cover must hit at least ceil(d/k).
collisions = [(p,A) for p in P for A in G[p] if A.bit_count()>1]

@lru_cache(None)
def geom(D,k,used=frozenset()):
    d = D.bit_count()
    if d<=k:
        return True
    if k==0:
        return False
    need = (d+k-1)//k
    return any(p not in used and (A&D).bit_count()>=need
               and geom(D&~A,k-1,used|{p}) for p,A in collisions)

minima = [D for D in heads if not any(E!=D and E&D==E for E in heads)]
assert len(minima)==63 and all(not geom(D,3) for D in minima)

base = prod(P[:4])**2
budget = {D:m for D,m in heads.items() if m*base<=M}
states = {D:m for D,m in budget.items()
          if not any(E!=D and E&D==E and n<=m for E,n in budget.items())}
assert (len(budget),len(states),M//base)==(809,381,10368)
tuples = sorted((prod(Q)**2,Q) for Q in combinations(P,4) if prod(Q)**2<=M)
assert len(tuples)==2071

def union(A):
    y = 0
    for x in A:
        y |= x
    return y

def cut(d,Q,R,c):
    total = sum(c[p] for p in Q)
    return [tuple(A for A in R[p] if A.bit_count()>=d-total+c[p]) for p in Q]

def colors(D,F):
    U = [union(A) for A in F]
    return {x:sum(1<<i for i,A in enumerate(U) if x&A) for x in points(D)}

def deficiency(C,c,Q):
    hist = Counter(C.values())
    for u in range(16):
        need = sum(n for v,n in hist.items() if v&u==v)
        cap = sum(c[p] for i,p in enumerate(Q) if u>>i&1)
        if need>cap:
            return u,need,cap
    return None

counts,strict = [0]*5,[0]*5
survivors = []
for D,m in states.items():
    d = D.bit_count()
    R = {p:tuple({A&D for A in G[p]}) for p in P}
    c = {p:max(A.bit_count() for A in R[p]) for p in P}
    for q,Q in tuples:
        cost = m*q
        if cost>M:
            break
        def count(i):
            counts[i]+=1
            strict[i]+=cost<M
        count(0)
        if sum(c[p] for p in Q)<d:
            continue
        count(1)
        if any(sum(max(A.bit_count()+bool(A&x) for A in R[p])
                   for p in Q)<d+1 for x in points(D)):
            continue
        count(2)
        F = cut(d,Q,R,c)
        if deficiency(colors(D,F),c,Q):
            continue
        count(3)
        if any(union(A)==D for A in product(*F)):
            count(4)
            survivors.append((D,m,Q,cost))

assert counts==[20729,125,57,26,1] and strict==[20688,110,50,20,0]
D0 = bits((10,82,106,126,152,206,368,706,1354))
assert survivors==[(D0,10368,(7,11,19,23),M)]

D = bits((2,8,10,26,152,248,626))
Q = (7,11,19,23)
assert states[D]==1296
R = {p:{A&D for A in G[p]} for p in Q}
c = {p:max(A.bit_count() for A in R[p]) for p in Q}
assert list(c.values())==[3,2,1,1]
C = colors(D,cut(D.bit_count(),Q,R,c))
assert all(C.values())
assert {S[x.bit_length()-1] for x,v in C.items() if v&12==v}=={2,8,26,152}
assert deficiency(C,c,Q)==(12,4,2)

menus = []
for p in Q:
    masks = Counter(hit(p,2,a)&D0 for a in range(p*p) if legal(a-H,p,2))
    del masks[0]
    menus.append(masks)
legal_covers = [A for A in product(*menus) if union(A)==D0]
blocks = [(10,206,1354),(82,126,368),(706,),(106,152)]
assert legal_covers==[tuple(map(bits,blocks))]
assert sum(prod(T[A] for T,A in zip(menus,R)) for R in legal_covers)==17010

rows = [(2,7,82),(3,4,35),(7,2,45),(11,2,16),(19,2,60),(23,2,428)]
n,x,y = 470365010,1983,21597
assert n==H+x*x+y*y and M==prod(p**e for p,e,a in rows)
assert all(n%p**e==a and legal(a-H,p,e) for p,e,a in rows)
assert ALL&~union(hit(*r) for r in rows[:2])==D0
assert union(hit(*r) for r in rows)==ALL

print("heads / affordable / Pareto",len(heads),len(budget),len(states))
print("inclusive / strict",counts,strict)
print("physical mask covers / residue tuples",len(legal_covers),17010)
print("modulus / witness / coordinates",M,n,x,y)


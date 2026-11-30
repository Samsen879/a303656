from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm, prod

P = (43,127,211,631,883,271,379)
B = (7,19,31,11,71)
PH = tuple(product(range(2),range(18)))
win = (1,3)

def order(g,p):
    return next(i for i in range(1,p) if pow(g,i,p)==1)

AX = {p:(order(9,p),order(pow(5,18,p),p)) for p in P}

def periods(S):
    return tuple(lcm(*(AX[p][i] for p in S)) for i in (0,1))

def tag(S,phi,u,v):
    c,d = phi
    return tuple((pow(3,c+2*u,p)+pow(5,d+18*v,p))%p for p in S)

def lookup(p,g):
    d = order(g,p)
    T = [None]*p
    T[0] = (0,0,1)
    for t in range(1,p):
        if T[t] is None:
            for e in range(d):
                x = t*pow(g,e,p)%p
                assert T[x] is None
                T[x] = (t,e,d)
    return T

def literal(S,phi):
    a,b = periods(S)
    return Counter(tag(S,phi,u,v) for u,v in product(range(a),range(b)))

def compressed(S):
    a,b = periods(S)
    X = [tuple(pow(9,u,p) for p in S) for u in range(a)]
    Y = [tuple(pow(5,18*v,p) for p in S) for v in range(b)]
    g = len(set(X)&set(Y))
    gamma = X[(a//g)%a]
    assert lcm(*(order(h,p) for h,p in zip(gamma,S)))==g
    Z = [tuple(pow(h,-1,p) for h,p in zip(y,S)) for y in Y]
    image = {tuple(x*z%p for x,z,p in zip(X[u],Z[v],S)):(u,v)
             for u,v in product(range(a//g),range(b))}
    assert len(image)*g==a*b

    reps,maps = {},{}
    for phi in PH:
        c,d = phi
        for psi in reps:
            e,f = psi
            ratio = tuple(pow(3,c-e,p)*pow(5,f-d,p)%p for p in S)
            if ratio in image:
                u,v = image[ratio]
                mul = tuple(pow(3,e-c,p)*x%p for x,p in zip(X[u],S))
                assert mul==tuple(pow(5,f-d,p)*y%p for y,p in zip(Y[v],S))
                maps[phi] = psi,mul
                break
        else:
            reps[phi] = None
            maps[phi] = phi,(1,)*len(S)

    steps,tables = {1},[]
    for p,h in zip(S,gamma):
        T = {s:lookup(p,pow(h,s,p)) for s in steps}
        tables.append(T)
        steps = {s*d for s,tab in T.items() for d in (1,tab[1][2])}

    def canon(t):
        E,s,key = 0,1,[]
        for p,h,v,T in zip(S,gamma,t,tables):
            x,e,d = T[s][v*pow(h,-E,p)%p]
            key.append(x)
            E += s*e
            s *= d
        return tuple(key),s

    def spectrum(H):
        Q = Counter()
        for t,w in H.items():
            Q[w] += canon(t)[1]
        return Q

    for psi in reps:
        H = Counter()
        for u,v in image.values():
            t,s = canon(tag(S,psi,u,v))
            assert g%s==0
            H[t] += g//s
        assert sum(w*canon(t)[1] for t,w in H.items())==a*b
        reps[psi] = H

    rawkeys = 0
    for phi in PH:
        L = literal(S,phi)
        rawkeys += len(L)
        psi,mul = maps[phi]
        H = reps[psi]
        assert all(H[canon(tuple(x*y%p for x,y,p in zip(t,mul,S)))[0]]==w
                   for t,w in L.items())
        assert spectrum(H)==Counter(L.values())

    if S==(43,127,211):
        fixed = (4,49,0)
        assert gamma==(1,1,71)
        assert canon(fixed)==(fixed,1)
        assert reps[win][fixed]==literal(S,win)[fixed]==5

    stats = (36*a*b,len(reps)*len(image),sum(map(len,reps.values())),
             len(image),sum(len(tab) for T in tables for tab in T.values()),
             rawkeys)
    return (a*b,spectrum(reps[maps[win][0]])),stats

panels = sorted(combinations(P,3),key=lambda S:prod(p-2 for p in S))[:6]
tri,stats = {},[]
for S in panels:
    tri[S],row = compressed(S)
    stats.append(row)
    print(S,*row)
counts = tuple(map(sum,zip(*stats)))
assert counts==(2667168,783216,768935,29988,3709,2594873)
print("counts",*counts)

k = 1095
target = (1,0,13,6,26)
live = [(u,v) for u,v in product(range(315),range(5))
        if all(x!=y for x,y in zip(tag(B,win,u,v),target))]
S = (43,127,211)
H = Counter(tag(S,win,u,v+5*j) for u,v in live for j in range(7))
actual = F(sum(w*w for w in H.values()),sum(H.values())**2)
assert (len(live),sum(H.values()),len(H),actual)==(
    1095,7665,7489,F(8173,58752225))

def energy(den,spectrum):
    T = left = F(k*den,1575)
    total = F(0)
    for w in sorted(spectrum,reverse=True):
        q = min(spectrum[w],left//w)
        total += q*w*w
        left -= q*w
        if q<spectrum[w]:
            total += left*left
            left = 0
        if not left:
            break
    assert not left
    return total/T**2

base = {S:(prod(periods(S)),Counter(literal(S,win).values()))
        for r in (1,2) for S in combinations(P,r)}
e2 = {frozenset(S):energy(*data) for S,data in base.items()}
e3 = {frozenset(S):energy(*data) for S,data in tri.items()}
S = frozenset((43,127,211))
pair = min(v for T,v in e2.items() if T<=S)
assert actual<=e3[S]<pair
assert (pair,e3[S])==(F(277,1305605),F(569,3916815))

A0 = prod(F(p*(p-2),(p-1)**2) for p in P)
V = [A0-1,A0-1]
strict = []
for r in range(1,8):
    changed = 0
    for I in combinations(P,r):
        S = frozenset(I)
        x = min(v for T,v in e2.items() if T<=S)
        y = min([x]+[v for T,v in e3.items() if T<=S])
        w = A0/prod(p-2 for p in I)
        V[0] += w*x
        V[1] += w*y
        changed += y<x
    strict.append(changed)

def up(x):
    return -(-x.numerator//x.denominator)

assert strict==[0,0,6,11,8,4,1]
vout = tuple(up(v*10**24) for v in V)
assert vout==(655341676439544032994,655341292664718335164)
print("native",actual,pair,e3[frozenset((43,127,211))])
print("variance",*vout)

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, prod

import numpy as np

X, CORE, S = 2**15, 1512, 13
PS = (11, 1171, 79, 859, 23)
PHASES = tuple(product(range(6), range(18)))
ORD = ((5, 5), (39, 5), (13, 13), (143, 143), (11, 11))
SCALE = 10**18
assert 13*75*1573*prod(p+1 for p in PS) < 2**63


def period(a, q):
    seen, x, i = {}, 1 % q, 0
    while x not in seen:
        seen[x] = i
        x, i = a*x % q, i+1
    return i-seen[x]


def crt(a, p, b, q):
    return a+p*((b-a)*pow(p, -1, q) % q)


def rg(k):
    return np.arange(k, dtype=np.int64)


j, i5, i11 = rg(13), rg(5), rg(11)
a1171 = crt(j[:, None], 13, rg(3)[None, :], 3)
a859 = crt(j[:, None], 13, i11[None, :], 11)
axes = ((i5[:, None], i5[None, :]),
        (a1171[:, :, None], i5[None, None, :]),
        (j[:, None], j[None, :]),
        (a859[:, None, :, None], a859[None, :, None, :]),
        (i11[:, None], i11[None, :]))
assert [period(a, CORE) for a in (3, 5)] == [6, 18]
tables = {}
for p, (da, db), (a, b) in zip(PS, ORD, axes):
    assert p % 4 == 3 and all(p % k for k in range(2, isqrt(p)+1))
    assert (period(3**6, p), period(5**18, p)) == (da, db)
    aa = np.array([pow(3, 6*i, p) for i in range(da)], dtype=np.int64)[a]
    bb = np.array([pow(5, 18*i, p) for i in range(db)], dtype=np.int64)[b]
    tables[p] = [(pow(3,c,p)*aa+pow(5,d,p)*bb) % p for c,d in PHASES]
inverse = []
for a in tables[859]:
    flat = a.ravel()
    order = np.argsort(flat)
    inverse.append((order, np.searchsorted(flat[order], rg(860))))

core_labels = [(pow(3,c+6,CORE)+pow(5,d,CORE)) % CORE for c,d in PHASES]
atoms = []
for q in (8, 27, 7):
    sq = [u*u % q for u in range(q)]
    atoms.append(Counter((u+v) % q for u in sq for v in sq))
W = [prod(a[n % q] for a,q in zip(atoms,(8,27,7))) for n in range(CORE)]
assert sum(W) == CORE**2


def weights(p, n, i):
    return p+1-p*(tables[p][i] == n % p).astype(np.int64)


def phase(n, i, full):
    L = weights(1171,n,i).sum(axis=1) @ weights(11,n,i).sum(axis=0)
    a = weights(79,n,i)
    if full:
        b = weights(23,n,i).ravel()
        base = 860*int(b.sum())*int(L @ a.sum(axis=1))
        ix, off = inverse[i]
        p = n % 859
        hits = ix[off[p]:off[p+1]]
        shared = hits//1573
        mass = a[shared,hits//121 % 13]*b[hits % 121]
    else:
        base = 80*13*int(L.sum())
        shared, _ = np.nonzero(a == 1)
        mass = [1]*len(shared)
    e = [0]*S
    for j,m in zip(shared,mass):
        e[int(j)] += int(m)
    return tuple(map(int,L)), base, tuple(e)


def span(L, g):
    return max(L[j] for j in g)-min(L[j] for j in g)


@lru_cache(None)
def candidates(L):
    order = tuple(sorted(range(S), key=lambda j:(L[j],j)))
    cuts = [(order[:k],order[k:]) for k in range(1,S)]

    def ls_score(groups):
        return sum(F(sum(L[j] for j in g)**2,len(g)) for g in groups)

    ls = max(cuts, key=ls_score)
    x = tuple(sorted(set(L)))
    blocks = tuple(tuple(j for j in range(S) if L[j] == v) for v in x)
    s = len(blocks)

    def lift(P):
        return tuple(tuple(j for i in g for j in blocks[i]) for g in P if g)

    contiguous = [lift((range(k),range(k,s))) for k in range(1,s)]
    if not contiguous:
        contiguous = [lift((range(s),))]
    minimax = min(contiguous, key=lambda P:max(span(L,g) for g in P))
    binary = []
    for bits in product((0,1), repeat=s-1):
        a = (0,)+bits
        binary.append(lift(tuple(tuple(i for i in range(s) if a[i] == b)
                                 for b in (0,1))))
    return x, blocks, ls, minimax, contiguous, binary


def policies(L, e):
    x, blocks, ls, pri, contig, binary = candidates(L)

    def cost(groups):
        return sum(span(L,g)*sum(e[j] for j in g) for g in groups)

    groups = ls, pri, min(contig,key=cost), min(binary,key=cost)
    return x, tuple(sum(e[j] for j in g) for g in blocks), groups, tuple(map(cost,groups))


def powers(a):
    x = 1
    while x <= 2*X:
        yield x
        x *= a


def gaussian(ns):
    r = [0]*(2*X+1)
    for a in range(isqrt(2*X)+1):
        for b in range(isqrt(2*X-a*a)+1):
            r[a*a+b*b] += (1+(a != 0))*(1+(b != 0))
    labels = Counter(a+b for a in powers(3) for b in powers(5) if a+b <= 2*X)
    return [sum(w*r[n-s] for s,w in labels.items() if n >= s) for n in ns]


def logs(a):
    z = F(a-1,a+1)
    s = 2*sum(z**(2*j+1)/(2*j+1) for j in range(50))
    return s, s+2*z**101/(101*(1-z*z))


def atan_inverse(a):
    s = sum(F((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(40))
    return s, s+F(1,81*a**81)


a,b = logs(2)
c,d = logs(3)
e,f = logs(5)
U0,U1 = c*e/(15*b)**2, d*f/(15*a)**2
a,b = atan_inverse(5)
c,d = atan_inverse(239)
P0,P1 = 16*a-4*d, 16*b-4*c


def error(G, lo, hi):
    a = b = F(0)
    for g,l,h in zip(G,lo,hi):
        assert 0 <= l <= h
        left,right = U0*g-P1*h, U1*g-P0*l
        a += 0 if left <= 0 <= right else min(left*left,right*right)
        b += max(left*left,right*right)
    return (SCALE*a/len(G)).__floor__(), (SCALE*b/len(G)).__ceil__()


def window(ns, G, full):
    q = CORE*prod(PS if full else PS[:3])
    p = 859 if full else 79
    den = q*len(PHASES)*13*75*(1573 if full else 13)
    count = 0
    wider = [0]*4
    profiles = []
    for n in ns:
        low,high = [0]*4,[0]*4
        for i,s in enumerate(core_labels):
            z = W[(n-s) % CORE]
            if not z:
                continue
            count += 1
            L,b,e = phase(n,i,full)
            _,_,groups,costs = policies(L,e)
            truth = b-p*sum(a*m for a,m in zip(L,e))
            for j,g in enumerate(groups):
                lower = b-p*sum(max(L[k] for k in c)*sum(e[k] for k in c) for c in g)
                upper = b-p*sum(min(L[k] for k in c)*sum(e[k] for k in c) for c in g)
                assert lower <= truth <= upper and upper-lower == p*costs[j]
                low[j] += z*lower
                high[j] += z*upper
                wider[j] += costs[j] > costs[-1]
        profiles.append(([F(v,den) for v in low],[F(v,den) for v in high]))
    print("q, phases, wider by method:",q,count,wider)
    for j in range(4):
        lo,hi = [row[0][j] for row in profiles],[row[1][j] for row in profiles]
        print("method and D x1e18:",j,error(G,lo,hi))


ns = range(X+1+(11-X-1) % 216,2*X+1,216)
G = gaussian(ns)
print("N and raw G2:",len(ns),sum(g*g for g in G))
window(ns,G,True)
window(ns,G,False)

i = PHASES.index((4,0))
first,second = 55739,39007883
assert first in ns and second-first == 2*CORE*11*1171
L,_,e = phase(first,i,False)
L2,_,e2 = phase(second,i,False)
assert L == L2 and sum(e) == sum(e2) == 1
for n,mass in ((first,e),(second,e2)):
    x,w,_,costs = policies(L,mass)
    print("native n, core weight, levels, masses, costs:",
          n,W[(n-core_labels[i]) % CORE],x,w,costs)

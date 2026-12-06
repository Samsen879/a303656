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
    tables[p] = [(pow(3, c, p)*aa+pow(5, d, p)*bb) % p for c, d in PHASES]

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


def diam(L, g):
    return max(L[j] for j in g)-min(L[j] for j in g)


@lru_cache(None)
def plans(L, support):
    values = sorted({L[j] for j in support})
    if not values:
        return (), [()]
    blocks = [tuple(j for j in support if L[j] == a) for a in values]
    s = len(blocks)

    def lift(parts):
        return tuple(tuple(j for k in g for j in blocks[k]) for g in parts if g)

    cuts = [lift((range(k),range(k,s))) for k in range(1,s)] or [lift((range(s),))]
    minimax = min(cuts, key=lambda P:max(diam(L,g) for g in P))
    binary = []
    for bits in product((0,1), repeat=s-1):
        a = (0,)+bits
        binary.append(lift(tuple(tuple(k for k in range(s) if a[k] == b)
                                 for b in (0,1))))
    return minimax,binary


def worst(L, c, T, groups):
    value = 0
    rows = [(diam(L,g),sum(c[j] for j in g)) for g in groups]
    for d,m in sorted(rows, reverse=True):
        take = min(m,T)
        value += d*take
        T -= take
    return value


@lru_cache(None)
def prior(L, c, T):
    support = tuple(j for j in range(S) if c[j])
    old,_ = plans(L,tuple(range(S)))
    mm,choices = plans(L,support)
    best = min(choices,key=lambda g:worst(L,c,T,g))
    uncapped = min(T,sum(c))*max((diam(L,g) for g in mm),default=0)
    return old,best,uncapped,worst(L,c,T,best)


tmax = {p:[int(np.bincount(a.ravel()).max()) for a in tables[p]]
        for p in (79,859)}
coarse = {}
for p in (79,859):
    u = a859 if p == 859 else j[:,None]
    coarse[p] = [
        ([[pow(3,c+6*int(a),p) for a in row] for row in u], pow(5,-d,p))
        for c,d in PHASES]


def before_mass(n, i, p):
    L = weights(1171,n,i).sum(axis=1) @ weights(11,n,i).sum(axis=0)
    A,inv = coarse[p][i]
    scale = 1920 if p == 859 else 1
    caps = tuple(scale*sum(pow((n-a)*inv % p,(p-1)//3,p) == 1 for a in row)
                 for row in A)
    return tuple(map(int,L)),caps,scale*tmax[p][i]


def reveal(n, i, p, L):
    a = weights(79,n,i)
    if p == 859:
        b = weights(23,n,i).ravel()
        base = 860*int(b.sum())*sum(v*int(w) for v,w in zip(L,a.sum(axis=1)))
        ix,off = inverse[i]
        h = n % p
        hits = ix[off[h]:off[h+1]]
        shared = hits//1573
        values = a[shared,hits//121 % 13]*b[hits % 121]
    else:
        base = 80*13*sum(L)
        shared,_ = np.nonzero(a == 1)
        values = [1]*len(shared)
    e = [0]*S
    for j,v in zip(shared,values):
        e[int(j)] += int(v)
    return base,tuple(e)


def interval(L, c, groups, masses, tight):
    def endpoint(reverse):
        total = 0
        for g,m in zip(groups,masses):
            if not tight:
                f = max if reverse else min
                total += m*f(L[j] for j in g)
                continue
            for j in sorted(g,key=lambda j:L[j],reverse=reverse):
                take = min(m,c[j])
                total += take*L[j]
                m -= take
            assert m == 0
        return total
    return endpoint(False),endpoint(True)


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
    return s,s+2*z**101/(101*(1-z*z))


def atan_inverse(a):
    s = sum(F((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(40))
    return s,s+F(1,81*a**81)


a,b = logs(2)
c,d = logs(3)
e,f = logs(5)
U0,U1 = c*e/(15*b)**2,d*f/(15*a)**2
a,b = atan_inverse(5)
c,d = atan_inverse(239)
P0,P1 = 16*a-4*d,16*b-4*c


def error(G, lo, hi):
    a = b = F(0)
    for g,l,h in zip(G,lo,hi):
        assert 0 <= l <= h
        left,right = U0*g-P1*h,U1*g-P0*l
        a += 0 if left <= 0 <= right else min(left*left,right*right)
        b += max(left*left,right*right)
    return (SCALE*a/len(G)).__floor__(), (SCALE*b/len(G)).__ceil__()


def window(ns, G, p):
    q = CORE*prod(PS if p == 859 else PS[:3])
    den = q*len(PHASES)*13*75*(1573 if p == 859 else 13)
    data = []
    tighter = robust = 0
    for n in ns:
        low,high = [0]*3,[0]*3
        for i,s in enumerate(core_labels):
            z = W[(n-s) % CORE]
            if not z:
                continue
            L,c,T = before_mass(n,i,p)
            old,best,uncapped,opt = prior(L,c,T)
            base,e = reveal(n,i,p,L)
            assert all(a <= b for a,b in zip(e,c)) and sum(e) <= T
            truth = sum(a*b for a,b in zip(e,L))
            robust += opt < uncapped
            widths = []
            for k,groups in enumerate((old,best,best)):
                masses = tuple(sum(e[j] for j in g) for g in groups)
                l,h = interval(L,c,groups,masses,k == 2)
                assert l <= truth <= h
                low[k] += z*(base-p*h)
                high[k] += z*(base-p*l)
                widths.append(h-l)
            tighter += widths[1] < widths[0]
        data.append((low,high))
    print("q, strict support-width and cap-robust cases:",q,tighter,robust)
    for k in range(3):
        lo = [F(a[k],den) for a,b in data]
        hi = [F(b[k],den) for a,b in data]
        print("method and D x1e18:",k,error(G,lo,hi))


ns = range(X+1+(11-X-1) % 216,2*X+1,216)
G = gaussian(ns)
print("N and raw G2:",len(G),sum(g*g for g in G))
window(ns,G,79)
window(ns,G,859)

for n,theta,p in ((39971,(2,2),79),(33491,(0,8),859),(116893811,(2,16),79)):
    i = PHASES.index(theta)
    L,c,T = before_mass(n,i,p)
    old,best,a,b = prior(L,c,T)
    trimmed = tuple(tuple(j for j in g if c[j]) for g in old)
    before = worst(L,c,T,tuple(g for g in trimmed if g))
    _,e = reveal(n,i,p,L)
    summary = [(x,sum(c[j] for j in range(S) if L[j] == x),
                sum(e[j] for j in range(S) if L[j] == x)) for x in sorted(set(L))]
    print("native n, phase, level/cap/hit, T, support-only, old restricted, optimal:",
          n,theta,summary,T,a,before,b)
    if n == 116893811:
        assert n-37379 == 6*CORE*11*1171 and before == 25762 and b == 0

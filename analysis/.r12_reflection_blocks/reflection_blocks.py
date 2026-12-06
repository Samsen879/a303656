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
axes = {11:(i5[:, None], i5[None, :]),
        1171:(a1171[:, :, None], i5[None, None, :]),
        79:(j[:, None], j[None, :]),
        23:(i11[:, None], i11[None, :])}
tables = {}
assert [period(a, CORE) for a in (3, 5)] == [6, 18]
for p, (da, db) in zip(PS, ORD):
    assert p % 4 == 3 and all(p % k for k in range(2, isqrt(p)+1))
    assert (period(3**6, p), period(5**18, p)) == (da, db)
    if p in axes:
        a, b = axes[p]
        aa = np.array([pow(3, 6*i, p) for i in range(da)], dtype=np.int64)[a]
        bb = np.array([pow(5, 18*i, p) for i in range(db)], dtype=np.int64)[b]
        tables[p] = [(pow(3,c,p)*aa+pow(5,d,p)*bb) % p for c,d in PHASES]

left_values, cube, inverse = {}, {}, {}
for p, U in ((79, j[:, None]), (859, a859)):
    cube[p] = {pow(a, 3, p) for a in range(1, p)}
    left_values[p] = [tuple(pow(3,c+6*int(u),p) for u in U.flat)
                      for c,d in PHASES]
    inverse[p] = [pow(5,-d,p) for c,d in PHASES]
    assert all(len(set(a)) == len(a) for a in left_values[p])

core_labels = [(pow(3,c+6,CORE)+pow(5,d,CORE)) % CORE for c,d in PHASES]
atoms = []
for q in (8, 27, 7):
    sq = [u*u % q for u in range(q)]
    atoms.append(Counter((u+v) % q for u in sq for v in sq))
W = [prod(a[n % q] for a,q in zip(atoms,(8,27,7))) for n in range(CORE)]
assert sum(W) == CORE**2


def weight(p, n, i):
    return p+1-p*(tables[p][i] == n % p).astype(np.int64)


def left_message(n, i):
    L = weight(1171,n,i).sum(axis=1) @ weight(11,n,i).sum(axis=0)
    return tuple(map(int,L))


def oracle(n, i, p):
    allowed = {}
    for k,a in enumerate(left_values[p][i]):
        t = (n-a)*inverse[p][i] % p
        if t in cube[p]:
            allowed[t] = k
    single = tuple((k,) for k in allowed.values())
    blocks = []
    while allowed:
        t,k = allowed.popitem()
        other = allowed.pop((-t) % p,None)
        blocks.append((k,) if other is None else (k,other))
    return single,tuple(blocks)


@lru_cache(None)
def partitions(L, active):
    x = sorted({L[j] for j in active})
    if not x:
        return ((),)
    levels = [tuple(j for j in active if L[j] == v) for v in x]
    ans = []
    for bits in product((0,1),repeat=len(x)-1):
        tags = (0,)+bits
        groups = [tuple(j for k,g in enumerate(levels) if tags[k] == tag
                        for j in g) for tag in (0,1)]
        ans.append(tuple(g for g in groups if g))
    return tuple(ans)


def robust_width(L, groups, blocks, r, cap):
    d = [0]*S
    for g in groups:
        width = max(L[j] for j in g)-min(L[j] for j in g)
        for j in g:
            d[j] = width
    return cap*sum(max(d[k//r] for k in b) for b in blocks)


@lru_cache(None)
def exact_lut(p, i):
    d = PHASES[i][1]
    B = {pow(5,d+18*v,p):v for v in range((p-1)//6)}
    assert len(B) == (p-1)//6
    return B


def reveal(n, i, p, L):
    a = weight(79,n,i)
    if p == 859:
        b = weight(23,n,i)
        base = 860*int(b.sum())*sum(x*int(y) for x,y in zip(L,a.sum(axis=1)))
    else:
        base = 80*13*sum(L)
    B = exact_lut(p,i)
    e = []
    for k,x in enumerate(left_values[p][i]):
        v = B.get((n-x) % p)
        if v is None:
            e.append(0)
        elif p == 79:
            e.append(1)
        else:
            e.append(int(a[k//11,v%13])*int(b[k%11,v%11]))
    return base,tuple(e)


def endpoints(L, blocks, groups, masses, r, cap):
    def extreme(reverse):
        value = 0
        for g,m in zip(groups,masses):
            g = set(g)
            rows = [[L[k//r] for k in b if k//r in g] for b in blocks]
            op = max if reverse else min
            for x in sorted((op(row) for row in rows if row),reverse=reverse):
                take = min(m,cap)
                value += take*x
                m -= take
            assert m == 0
        return value
    return extreme(False),extreme(True)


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


def at(a):
    s = sum(F((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(40))
    return s,s+F(1,81*a**81)


a,b = logs(2)
c,d = logs(3)
e,f = logs(5)
U0,U1 = c*e/(15*b)**2,d*f/(15*a)**2
a,b = at(5)
c,d = at(239)
P0,P1 = 16*a-4*d,16*b-4*c


def error(G,lo,hi):
    a = b = F(0)
    for g,l,h in zip(G,lo,hi):
        assert 0 <= l <= h
        left,right = U0*g-P1*h,U1*g-P0*l
        a += 0 if left <= 0 <= right else min(left*left,right*right)
        b += max(left*left,right*right)
    return (SCALE*a/len(G)).__floor__(),(SCALE*b/len(G)).__ceil__()


def run(p, ns, G):
    r,C = (11,1920) if p == 859 else (1,1)
    q = CORE*prod(PS if p == 859 else PS[:3])
    den = q*len(PHASES)*13*75*(1573 if p == 859 else 13)
    result = []
    count = Counter()
    for n in ns:
        low,high = [0]*3,[0]*3
        for i,s in enumerate(core_labels):
            z = W[(n-s) % CORE]
            if not z:
                continue
            L = left_message(n,i)
            single,blocks = oracle(n,i,p)
            active = tuple(sorted({b[0]//r for b in single}))
            choices = partitions(L,active)
            g = min(choices,key=lambda a:robust_width(L,a,single,r,C))
            h = min(choices,key=lambda a:robust_width(L,a,blocks,r,C))
            v = robust_width(L,g,single,r,C)
            w = robust_width(L,g,blocks,r,C)
            count["prior"] += w < v
            count["partition"] += robust_width(L,h,blocks,r,C) < w
            count["pairs"] += sum(len(b) == 2 for b in blocks)

            base,e = reveal(n,i,p,L)
            assert all(sum(e[k] for k in b) <= C for b in blocks)
            assert sum(e) == sum(e[b[0]] for b in single)
            exact = sum(L[k//r]*x for k,x in enumerate(e))
            masses = [sum(x for k,x in enumerate(e) if k//r in a) for a in g]
            bounds = [endpoints(L,B,g,masses,r,C) for B in (single,blocks)]
            assert bounds[0][0] <= bounds[1][0] <= exact <= bounds[1][1] <= bounds[0][1]
            count["endpoint"] += bounds[1] != bounds[0]
            for k,(lo,hi) in enumerate(bounds+[(exact,exact)]):
                low[k] += z*(base-p*hi)
                high[k] += z*(base-p*lo)
        result.append((low,high))
    print("p and paired controls:",p,sorted(count.items()))
    for k in range(3):
        print("D x1e18",k,error(G,[F(a[k],den) for a,b in result],
                                 [F(b[k],den) for a,b in result]))


def witness():
    p,n,i = 859,48179,PHASES.index((0,2))
    L = left_message(n,i)
    single,blocks = oracle(n,i,p)
    e = reveal(n,i,p,L)[1]
    c,d = PHASES[i]
    a,b = weight(79,n,i),weight(23,n,i)
    rebuilt = [0]*143
    for j in range(13):
        for u in range(11):
            a0 = pow(3,c+6*crt(j,13,u,11),p)
            for v in range(143):
                if (a0+pow(5,d+18*v,p)-n) % p == 0:
                    rebuilt[11*j+u] += int(a[j,v%13])*int(b[u,v%11])
    assert tuple(rebuilt) == e

    active = tuple(sorted({a[0]//11 for a in single}))
    groups = min(partitions(L,active),key=lambda P:robust_width(L,P,single,11,1920))
    masses = [sum(v for k,v in enumerate(e) if k//11 in a) for a in groups]
    bounds = [endpoints(L,B,groups,masses,11,1920) for B in (single,blocks)]
    assert bounds == [(48040907520,48090370560),(48040907520,48065639040)]
    print("witness",n,PHASES[i],"core weight",W[(n-core_labels[i])%CORE])
    print("pairs, scaled t, true masses:",
          [(z,tuple((n-left_values[p][i][k])*inverse[p][i]%p for k in z),
            tuple(e[k] for k in z)) for z in blocks if len(z)==2])
    print("group masses and intervals:",masses,bounds)
    print("prior independent/reflected:",
          [robust_width(L,groups,B,11,1920) for B in (single,blocks)])


ns = range(X+1+(11-X-1) % 216,2*X+1,216)
G = gaussian(ns)
print("N and G2:",len(G),sum(g*g for g in G))
run(79,ns,G)
run(859,ns,G)
witness()

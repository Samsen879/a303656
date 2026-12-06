from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, prod

import numpy as np

X, CORE, S, SCALE = 2**15, 1512, 13, 10**18
PS = (11, 1171, 79, 859, 23)
PHASES = tuple(product(range(6), range(18)))
ORD = ((5, 5), (39, 5), (13, 13), (143, 143), (11, 11))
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
a1171 = crt(j[:, None],13,rg(3)[None, :],3)
a859 = crt(j[:, None],13,i11[None, :],11)
axes = {
    11:(i5[:, None],i5[None, :]),
    1171:(a1171[:, :, None],i5[None,None,:]),
    79:(j[:, None],j[None, :]),
    23:(i11[:, None],i11[None, :]),
}
tables = {}
assert [period(a,CORE) for a in (3,5)] == [6,18]
for p,(da,db) in zip(PS,ORD):
    assert p % 4 == 3 and all(p % k for k in range(2,isqrt(p)+1))
    assert (period(3**6,p),period(5**18,p)) == (da,db)
    if p in axes:
        a,b = axes[p]
        aa = np.array([pow(3,6*i,p) for i in range(da)],dtype=np.int64)[a]
        bb = np.array([pow(5,18*i,p) for i in range(db)],dtype=np.int64)[b]
        tables[p] = [(pow(3,c,p)*aa+pow(5,d,p)*bb) % p for c,d in PHASES]

left_values, cube, inverse = {}, {}, {}
for p,U in ((79,j[:,None]),(859,a859)):
    cube[p] = {pow(a,3,p) for a in range(1,p)}
    left_values[p] = [tuple(pow(3,c+6*int(u),p) for u in U.flat)
                      for c,d in PHASES]
    inverse[p] = [pow(5,-d,p) for c,d in PHASES]
    assert all(len(set(a)) == len(a) for a in left_values[p])

core_labels = [(pow(3,c+6,CORE)+pow(5,d,CORE)) % CORE for c,d in PHASES]
atoms = []
for q in (8,27,7):
    sq = [u*u % q for u in range(q)]
    atoms.append(Counter((u+v) % q for u in sq for v in sq))
W = [prod(a[n % q] for a,q in zip(atoms,(8,27,7))) for n in range(CORE)]
assert sum(W) == CORE**2


def weight(p,n,i):
    return p+1-p*(tables[p][i] == n % p).astype(np.int64)


def left_message(n,i):
    L = weight(1171,n,i).sum(axis=1) @ weight(11,n,i).sum(axis=0)
    return tuple(map(int,L))


def oracle(n,i,p):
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
def partitions(L,active):
    levels = [tuple(j for j in active if L[j] == v)
              for v in sorted({L[j] for j in active})]
    if not levels:
        return ((),)
    result = []
    for bits in product((0,1),repeat=len(levels)-1):
        tags = (0,)+bits
        groups = [tuple(j for k,g in enumerate(levels)
                        if tags[k] == tag for j in g) for tag in (0,1)]
        result.append(tuple(g for g in groups if g))
    return tuple(result)


def robust_width(L,groups,blocks,r,C):
    widths = [0]*S
    for g in groups:
        d = max(L[j] for j in g)-min(L[j] for j in g)
        for j in g:
            widths[j] = d
    return C*sum(max(widths[k//r] for k in b) for b in blocks)


@lru_cache(None)
def exact_lut(p,i):
    d = PHASES[i][1]
    B = {pow(5,d+18*v,p):v for v in range((p-1)//6)}
    assert len(B) == (p-1)//6
    return B


def reveal(n,i,p,L):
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


def best_dual(rows,mass):
    active = [i for i,m in enumerate(mass) if m]
    m = tuple(mass[i] for i in active)
    if not m:
        return 0,()
    types = Counter()
    for C,x in rows:
        types[tuple(x[i] for i in active)] += C
    vals = [{x[i] for x in types if x[i] is not None} for i in range(len(m))]
    if len(m) == 1:
        vertices = [(a,) for a in vals[0]]
    else:
        assert len(m) == 2
        diag = {a-b for a,b in types if a is not None and b is not None}
        A,B = vals
        vertices = set(product(A,B))
        vertices.update((a,a-d) for a in A for d in diag)
        vertices.update((b+d,b) for b in B for d in diag)

    def score(y):
        return sum(a*b for a,b in zip(y,m))+sum(
            C*max([0]+[a-b for a,b in zip(x,y) if a is not None])
            for x,C in types.items())

    y = min(vertices,key=lambda a:(score(a),a))

    # Include an extra bin for unused capacity and check all Hall cuts.
    demand = m+(sum(types.values())-sum(m),)
    assert demand[-1] >= 0
    masks = Counter()
    for x,C in types.items():
        values = tuple(a-b if a is not None else None for a,b in zip(x,y))+(0,)
        peak = max(a for a in values if a is not None)
        tag = sum(1<<i for i,a in enumerate(values) if a == peak)
        masks[tag] += C
    for mask in range(1,1<<len(demand)):
        need = sum(a for i,a in enumerate(demand) if mask >> i & 1)
        assert need <= sum(C for tag,C in masks.items() if tag & mask)
    return score(y),y


def endpoints(L,B,P,m,r,C):
    cells = [[[L[k//r] for k in b if k//r in g] for g in P] for b in B]
    rows = []
    for sign in (-1,1):
        rows.append([(C,tuple(max(sign*a for a in x) if x else None for x in row))
                     for row in cells])

    def separate(row):
        value = 0
        for j,need in enumerate(m):
            vals = sorted((x[j] for _,x in row if x[j] is not None),reverse=True)
            for a in vals:
                take = min(need,C)
                value += take*a
                need -= take
            assert need == 0
        return value

    local = -separate(rows[0]),separate(rows[1])
    (a,y),(b,z) = [best_dual(row,m) for row in rows]
    return local,(-a,b),(y,z),rows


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
PI0,PI1 = 16*a-4*d,16*b-4*c


def out(lo,hi):
    return (SCALE*lo).__floor__(),(SCALE*hi).__ceil__()


def error(G,lo,hi):
    a = b = F(0)
    for g,l,h in zip(G,lo,hi):
        assert 0 <= l <= h
        left,right = U0*g-PI1*h,U1*g-PI0*l
        a += 0 if left <= 0 <= right else min(left*left,right*right)
        b += max(left*left,right*right)
    return out(a/len(G),b/len(G))


def run(p,ns,G):
    r,C = (11,1920) if p == 859 else (1,1)
    q = CORE*prod(PS if p == 859 else PS[:3])
    den = q*len(PHASES)*13*75*(1573 if p == 859 else 13)
    data = []
    strict = [0,0]
    for n in ns:
        low,high = [0]*5,[0]*5
        for i,s in enumerate(core_labels):
            z = W[(n-s) % CORE]
            if not z:
                continue
            L = left_message(n,i)
            single,B = oracle(n,i,p)
            active = tuple(sorted({a[0]//r for a in single}))
            default = min(partitions(L,active),
                          key=lambda P:robust_width(L,P,single,r,C))
            parity = tuple(g for g in (tuple(j for j in active if j % 2 == h)
                                      for h in (0,1)) if g)
            base,e = reveal(n,i,p,L)
            assert sum(e) == sum(e[b[0]] for b in single)
            assert all(sum(e[k] for k in b) <= C for b in B)
            exact = sum(L[k//r]*v for k,v in enumerate(e))
            bounds = []
            for mode,P in enumerate((default,parity)):
                m = [sum(v for k,v in enumerate(e) if k//r in g) for g in P]
                local,joint,dual,rows = endpoints(L,B,P,m,r,C)
                assert local[0] <= joint[0] <= exact <= joint[1] <= local[1]
                strict[mode] += joint != local
                bounds.extend((local,joint))
                if p == 859 and n == 39971 and PHASES[i] == (2,2) and mode == 1:
                    marginal = []
                    for sign,row in zip((-1,1),rows):
                        value = 0
                        for j in range(len(P)):
                            one = [(cap,tuple(a if k == j else
                                              (0 if a is not None else None)
                                              for k,a in enumerate(x)))
                                   for cap,x in row]
                            value += best_dual(one,m)[0]
                        marginal.append(sign*value)
                    assert tuple(marginal) == local
                    assert joint == (38893797120,39653729280)
                    print("native, masses, local, marginal, joint, dual, true:",
                          n,m,local,marginal,joint,dual,exact)
            for k,(lo,hi) in enumerate(bounds+[(exact,exact)]):
                low[k] += z*(base-p*hi)
                high[k] += z*(base-p*lo)
        data.append((low,high))

    print("q, strict default/parity:",q,strict)
    for k in range(5):
        lo = [F(a[k],den) for a,b in data]
        hi = [F(b[k],den) for a,b in data]
        print(k,error(G,lo,hi))
    H = [F(a[4],den) for a,b in data]
    gh = sum(g*h for g,h in zip(G,H))/len(G)
    h2 = sum(h*h for h in H)/len(G)
    print("GH and H2 x1e18:",out(gh,gh),out(h2,h2))


ns = range(X+1+(11-X-1) % 216,2*X+1,216)
G = gaussian(ns)
print("window N, G2:",len(ns),sum(g*g for g in G))
run(79,ns,G)
run(859,ns,G)

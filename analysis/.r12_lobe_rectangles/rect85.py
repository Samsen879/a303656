from collections import Counter, defaultdict
from itertools import product
from math import isqrt, lcm, prod

# Row maps are literal label -> set of occupied point indices. None is empty.
def partition(row, w):
    assert None in row and not row[None]
    owner, weight = {}, {}
    for a, mask in row.items():
        weight[a] = 0
        for i in mask:
            assert 0 <= i < len(w) and i not in owner
            owner[i] = a
            weight[a] += w[i]
    return owner, weight


def compress(A, B, lobes, w, prune=True):
    assert all(isinstance(t, int) and t >= 0 for t in w)
    left, u = partition(A, w)
    right, v = partition(B, w)
    owner, scores, orders, occupied = {}, [], [], set()
    for j, Q in enumerate(lobes):
        own, values = partition(Q, w)
        assert not (occupied & own.keys())
        occupied.update(own)

        def max_loss(side):
            by_pair, out = Counter(), Counter()
            for i in own.keys() & side.keys():
                c, a = own[i], side[i]
                by_pair[c,a] += w[i]
                out[c] = max(out[c], by_pair[c,a])
            return out

        if prune:
            U, V = max_loss(left), max_loss(right)
            floor = max(t-U[c]-V[c] for c,t in values.items())
            values = {c:t for c,t in values.items() if c is None or t>=floor}
        owner.update({i: (j, c) for i, c in own.items() if c in values})
        scores.append(values)
        orders.append(sorted(values, key=values.get, reverse=True))
    peaks = [s[o[0]] for s, o in zip(scores, orders)]
    peak = sum(peaks)

    def group(side, values):
        loss = defaultdict(Counter)
        for i in side.keys() & owner.keys():
            if w[i]:
                loss[side[i]][owner[i]] += w[i]
        sig, groups = {}, defaultdict(list)
        for a in sorted(values, key=values.get, reverse=True):
            sig[a] = frozenset(loss[a].items())
            groups[sig[a]].append(a)
        return sig, groups

    def payoff(loss):
        touched = defaultdict(dict)
        for (j,c), t in loss.items():
            assert t >= 0
            touched[j][c] = t
        z = peak
        for j, D in touched.items():
            s = scores[j]
            free = next(s[c] for c in orders[j] if c not in D)
            z += max(free, max(s[c]-t for c,t in D.items())) - peaks[j]
        return z

    X, L = group(left, u)
    Y, R = group(right, v)
    overlap, refund = Counter(), defaultdict(Counter)
    for i in left.keys() & right.keys():
        if w[i]:
            key = left[i], right[i]
            overlap[key] += w[i]
            if i in owner:
                refund[key][owner[i]] += w[i]
    buckets = defaultdict(list)
    for a,b in overlap:
        buckets[X[a],Y[b]].append((a,b))

    def pair_loss(G,H):
        loss = Counter(dict(G))
        loss.update(dict(H))
        return loss

    corr = {}
    best, checks = -1, 0
    for G,H in product(L,R):
        loss = pair_loss(G,H)
        z = payoff(loss)
        for a,b in buckets.get((G,H), ()):
            d = payoff(loss-refund[a,b])-z-overlap[a,b]
            assert d <= 0
            if d:
                corr[a,b] = d
                best = max(best, u[a]+v[b]+z+d)
        k = sum(ab in corr for ab in buckets.get((G,H), ()))
        for a in L[G][:k+1]:
            for b in R[H]:
                checks += 1
                if (a,b) not in corr:
                    best = max(best, u[a]+v[b]+z)
                    break

    def value(a,b):
        return u[a]+v[b]+payoff(pair_loss(X[a],Y[b]))+corr.get((a,b),0)

    stats = len(L),len(R),len(overlap),len(corr),checks
    return best, value, stats


def oracle(A, B, lobes, w):
    def mass(mask):
        return sum(w[i] for i in mask)

    core = {(a,b): A[a] | B[b] for a,b in product(A,B)}
    return {ab: max(mass(U.union(*masks)) for masks in
                    product(*(Q.values() for Q in lobes)))
            for ab,U in core.items()}


GM = {7:7,19:19,11:11,151:151,163:163,31:31,271:271,251:251,
      2251:2251,131:131,491:491,5:25,29:841}
D = {5,7,8}
N3 = 55511151231259980715144679934730566837


def label(x,y,m):
    return (3*pow(9,x,m)+pow(5,18*y,m))%m


def labels(F,m,K):
    row = {None:set()}
    for i,(x,y) in enumerate(F):
        row.setdefault(label(x,y,m),set()).add(i)
    return {a:S for a,S in row.items()
            if all(t <= K[y] for y,t in Counter(F[i][1] for i in S).items())}


def vp(n,p):
    assert n > 0
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e


def family(m,p,q):
    a = {}
    for t in GM.values():
        z,k = 9%t,1
        while z != 1:
            z,k = z*9%t,k+1
        a[t] = k
    step = lcm(9,11,*a.values())
    assert step == 4114860750
    F = tuple((x,1) for x in [*(14+i*step for i in range(2*m)),
                             *(16+i*step for i in range(2*m)),8])
    assert len(set(F)) == 4*m+1
    pp = (p,q,23)
    assert len(set(pp)) == 3 and not (set(pp)&GM.keys())
    for t in pp:
        assert t%4 == 3 and all(t%d for d in range(2,isqrt(t)+1))
    mods = (*GM.values(), *pp)
    M = prod(mods)
    rs = [N3%t for t in GM.values()]+[label(14,1,t) for t in pp]
    tau = sum(r*(M//t)*pow(M//t,-1,t) for r,t in zip(rs,mods))%M
    X = max(x for x,y in F)
    delta = 1+(tau-label(X,1,M)-1)%M
    assert 1 <= delta <= M
    assert [((label(X,1,t)+delta)%t) for t in mods] == rs
    assert (N3%133,N3%25,N3%841) == (130,12,592)
    for x,y in F:
        assert x%9 in D and all(label(x,y,t) != N3%t for t in GM.values())
    # N=3**(1+2*X)+5**18+delta, so all remainders are positive.
    rows = []
    for t in pp:
        hits = Counter(label(x,y,t) for x,y in F)
        K = hits[label(14,1,t)]
        assert max(hits.values()) <= K
        rows.append(labels(F,t,{1:K}))
    A,B,Q = rows
    assert len(A)==len(B)==4*m+2 and len(Q)==4
    w = (2,)*(2*m)+(1,)*(2*m)+(4*m-2,)
    best,f,stats = compress(A,B,(Q,),w,prune=False)
    O = oracle(A,B,(Q,),w)
    assert best==max(O.values())==8*m-1
    assert all(f(a,b)==v for (a,b),v in O.items())
    assert stats[:4]==(4,4,4*m+1,4*m+1)
    xx = [label(x,1,p) for x,y in F]
    yy = [label(x,1,q) for x,y in F]
    for i,j in product((*range(m),*range(2*m,3*m)),
                       (*range(m,2*m),*range(3*m,4*m))):
        assert f(xx[i],yy[j]) == 4*m+1+(i//(2*m)==j//(2*m))
    # Four-way differences are 2 on all m^4 type-transversal rectangles.
    if m==2:
        assert delta == 465787365538589565895336579532114
    bp,fp,sp = compress(A,B,(Q,),w)
    assert bp==best and all(fp(a,b)==v for (a,b),v in O.items())
    print('family',m,p,q,'delta',delta,'cap',best,'stats',stats,sp,
          'unary lower bound',m*m)


def native():
    n = 55511151231259980715144888890306341937
    F = []
    for y,h in enumerate((39,39,25),1):
        s = 5**(18*y)
        assert 3**(1+2*h)+s < n <= 3**(3+2*h)+s
        F += [(x,y) for x in range(h+1) if x%9 in D
              and all(label(x,y,m)!=n%m for m in GM.values())]
    assert n < 3+5**72
    assert (n%133,n%25,n%841,len(F)) == (130,12,592,24)
    rs = [n-3**(1+2*x)-5**(18*y) for x,y in F]
    pp = (23719,311,379,23,53)
    ms = (23719,311,379,23,2809)
    rows, budgets, actual = [], [], set()
    for p,m in zip(pp,ms):
        assert all(p%d for d in range(2,isqrt(p)+1))
        assert m==p**(1+(p%4==1))
        e = 1+(m!=p)
        K = {y:sum(vp(r,p) for (_,t),r in zip(F,rs) if y==t)//e
             for y in (1,2,3)}
        M = labels(F,m,K)
        hit = {i for i,r in enumerate(rs) if r%m==0}
        assert M.get(n%m,set())==hit
        actual |= hit
        rows.append(M)
        budgets.append(tuple(K.values()))
    assert budgets==[(0,1,0),(0,1,0),(0,0,1),(2,1,0),(0,0,0)]
    A,B,C,Q,S = rows
    assert S=={None:set()} and sum(vp(r,53) for r in rs)==1
    assert F[21]==(14,3) and rs[21]%53**2==636
    assert Q[8]=={1,3,14}
    w = tuple(1+(i in (1,3)) for i in range(len(F)))
    lobes = (C,Q)
    O = oracle(A,B,lobes,w)
    stats = []
    for pruned in (False,True):
        best,f,st = compress(A,B,lobes,w,prune=pruned)
        assert best==max(O.values())==8
        assert all(f(a,b)==v for (a,b),v in O.items())
        stats.append(st)
    assert actual=={1,3,9,14,19} and sum(w[i] for i in actual)==7
    a,b=7976,279
    assert A[a]==B[b]=={14} and O[a,b]==6
    wrong = 1+sum(max(sum(w[i]*(1-(i in A[a])-(i in B[b])) for i in T)
                      for T in Z.values()) for Z in lobes)
    assert wrong==5
    assert F[7]==(5,2) and 7 not in actual and vp(rs[7],359)==1
    assert 359%4==3 and all(359%d for d in range(2,isqrt(359)+1))
    assert F[23]==(25,3) and 23 not in actual
    assert rs[23]==1981534**2+15033347**2
    assert stats==[(6,6,11,10,43),(2,2,11,10,15)]
    print('native',pp,'points',len(F),'stats',stats,
          'cap 8, forced surviving mass 18, actual surviving mass 19')
    print('native regressions: omitted refund 5 vs 6; v53 = 1; v359 = 1')
    print('native norm at (25,3): 1981534^2 + 15033347^2')
    return n,F,rs


if __name__ == '__main__':
    family(2,307,419)
    family(32,607,647)
    native()

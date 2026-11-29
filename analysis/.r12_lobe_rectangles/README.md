**The quadratic exception barrier can be bypassed on the same modular family.** Group each separator’s labels by their loss vectors on the lobes. The exact maximizer streams the resulting rectangles and stores corrections only for pairs that cover a common point. On the $m=32$ instance, an additive baseline needs at least **1,024 explicit cell exceptions**. The new method uses **9 rectangles and 129 corrections** after dominance pruning, and agrees with a literal-union oracle on all **16,900** separator assignments.

A different native packet also passes. Its **24 active points** have total weight **26**. The exact maximum covered weight is **8** over the admitted valuation-budget labels. The prescribed target actually covers weight **7**, leaving **19**. The replay checks the exact $53^2$ guard, a two-square witness, and an odd-$359$-valuation failure at that same target.

### Exact join

Let $A_a,B_b$ be the two separator masks, and let $C_{jc}$ be a mask of lobe $j$. Each row’s occupied masks are disjoint, and the lobe supports are pairwise disjoint. Write $w$ for nonnegative point mass. Use signatures
$
L_a(j,c)=w(A_a\cap C_{jc}),\qquad
R_b(j,c)=w(B_b\cap C_{jc}).
$
For a loss vector $V$, define
$
H(V)=\sum_j\max_c\bigl(w(C_{jc})-V(j,c)\bigr).
$
The default score on a signature rectangle is $w(A_a)+w(B_b)+H(L_a+R_b)$. For a pair sharing points, set $u=w(A_a\cap B_b)$ and $T(j,c)=w(A_a\cap B_b\cap C_{jc})$. The exact correction is
$
H(L_a+R_b-T)-H(L_a+R_b)-u.
$
This follows by inclusion–exclusion on each lobe mask. The correction is nonpositive. The increase in each lobe maximum is at most the mass of the shared points on that lobe, and the lobe supports are disjoint. The number of pairs requiring inspection is at most the number of shared positive-weight points, since each point has a unique owner in each separator.

Sort the labels within each rectangle by separator weight. For a rectangle with $k$ nonzero corrections, evaluate those $k$ corrected pairs. For the uncorrected maximum, inspect the top $k+1$ left labels and take the highest-weight uncorrected right label for each. If any left label was omitted, at least one of the top $k+1$ pairs with the top right label is uncorrected and dominates every omitted pair. Skipped right labels account for at most $k$ probes in that rectangle. Thus the default search uses $O(G_A G_B+E)$ probes, where $G_A,G_B$ are the signature counts and $E$ is the number of nonzero corrections. Each payoff evaluation also uses the relevant loss entries. The implementation stores **neither a separator-pair grid nor a rectangle grid**. The signatures and corrections take linear space in the point incidences and label counts. The number of rectangles visited can still be quadratic if all signatures differ.

A lobe label can also be discarded if its weight is below
$
\max_d\bigl(w(C_{jd})-\max_a L_a(j,d)-\max_b R_b(j,d)\bigr).
$
The expression is a lower bound on that lobe’s maximum even before refunding any double subtraction. This makes the pruning valid for both the default and corrected scores.

### Arithmetic controls

- **Same lower-bound family.** At $y=1$ use $2m$ points $14+iL$ of weight 2, $2m$ points $16+iL$ of weight 1, and the point $8$ of weight $4m-2$, with $L=4114860750$. Row 23 has exactly these three occupied classes. For every $m\ge2$, choose two distinct inert primes outside the guard set that divide none of the finitely many $9^{|x-x'|}-1$. Both separator rows then have singleton classes. The CRT in the replay fixes the inherited guards and admits every occupied label at a positive target. Split each of the two $2m$-point classes in half between the separator sides. On the resulting submatrix the score is $4m+2$ for equal types and $4m+1$ for opposite types. Each of the $m^4$ rectangles formed from opposite types on each side has alternating difference 2. Each cell lies in only $m^2$ of these rectangles, so any additive baseline needs at least $m^2$ corrected cells. The signatures have at most four types per side for every $m$, with at most $4m+1$ genuine overlap pairs. The constructed family uses a sparse set of exponents and can require separator primes outside the fixed panel.
- **New fixed-panel packet.** Use $n=55511151231259980715144888890306341937$, phase $(1,0)$, $x\bmod9\in\{5,7,8\}$, and $y=1,2,3$. The exact positive endpoints for $x$ are $39,39,25$. With both literal 5/29 guards and all other inherited guards, the remaining prime exposures in the 8,059-row panel are $23,53,311,379,23719$. The total $53$-valuation is 1, so its $53^2$ row has no occupied label. Use separators $23719,311$ and lobes $379,23$. Pruning reduces the signature grid from $6\times6$ to $2\times2$. Ten of the eleven shared-point pairs have nonzero corrections. For labels $(7976,279)$, dropping the lobe refund gives **5** instead of the exact **6**.
- **Same-target norm controls.** At $(x,y)=(25,3)$ the remainder is $1981534^2+15033347^2$. At $(5,2)$ the remainder survives the panel and has $v_{359}=1$, so it is not a sum of two squares. The cap concerns the stated window and finite panel.

### Standalone replay

Save as `rect85.py` and run `python3 rect85.py`. The compressed solver and the literal-union oracle use separate scoring implementations. The local [replay bundle](/workspace/A303656_R12_C3_rect85.zip) also contains the 8,059-row cross-check and 2,000 seeded control packets. Its SHA-256 is `8aae41ce0184cbdd63bfec6636bac7fa7b38b98cd6667e03a874cbc51566dc17`. A clean extraction reproduced the recorded output byte for byte.

```python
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
```

The standalone script reconstructs the local packet. To verify that it is the complete residual projection of the inherited panel, run `orders.py` from the earlier `A303656_R12_C3_lobe84.zip` extraction and run the following with that directory and `rect85.py` on `PYTHONPATH`.

```python
from math import gcd, prod
from rect85 import GM, labels, native, vp
from jointcap79 import legal_labels
from window77 import panel

n,F,rs = native()
R = panel()
assert len(R)==8059
assert all(R[p][0]==m for p,m in GM.items())
value = prod(rs)
remaining = set(R)-GM.keys()
g = gcd(value,prod(remaining))
assert {p:vp(value,p) for p in remaining if g%p==0} == {
    23:3,53:1,311:1,379:1,23719:1}
for p,m,counts in ((23719,23719,(0,1,0)),(311,311,(0,1,0)),
                   (379,379,(0,0,1)),(23,23,(2,1,0)),(53,2809,(0,0,0))):
    assert m==R[p][0]
    K,A = legal_labels(n,F,p,m)
    assert tuple(K.values())==counts
    assert A=={a:sum(1<<i for i in I) for a,I in labels(F,m,K).items()}
    assert A.get(n%m,0)==sum(1<<i for i,r in enumerate(rs) if r%m==0)
assert sum(all(r%m for m,_,_ in R.values()) for r in rs)==19
assert 359 not in R
print('PASS inherited 8059-row panel')
``

Run python3 -B rect85.py for the standalone controls, and with the pinned frozen dependencies from #398 on PYTHONPATH run python3 -B verify_panel.py.

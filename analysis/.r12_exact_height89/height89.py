from collections import Counter
from functools import cache
from itertools import product
from math import isqrt, prod

N, H = 16105990, 531446
VISIBLE = (7,11,19,23,31,43,79,131,151,239,251,283,307,379,431,547,
           599,607,1427,1783,3331,11471,201451,366031)
PANEL = (11,43,7,31)


def powers(p,H):
    R = [1]
    while R[-1]*p <= H:
        R.append(R[-1]*p)
    return R


def factor(t):
    assert t > 0
    D = {}
    p = 2
    while p*p <= t:
        while t%p==0:
            D[p] = D.get(p,0)+1
            t //= p
        p += 1
    if t>1:
        D[t] = 1
    return D


def direct_norm(t):
    for a in range(isqrt(t)+1):
        b = isqrt(t-a*a)
        if a*a+b*b==t:
            return a,b


def plan(rank, edges, budget):
    full = (1<<len(rank))-1
    f = [[0]*(full+1) for _ in range(2)]
    for j,row in enumerate(edges):
        for e in row:
            if e:
                f[j][e] += 1
        for k in range(len(rank)):
            b = 1<<k
            for s in range(full+1):
                if s&b:
                    f[j][s] += f[j][s^b]

    def cost(C):
        if not (f[0][C] and f[1][C]):
            return 0
        return prod(r for j,r in enumerate(rank) if C>>j&1)

    @cache
    def solve(s,b):
        if not s:
            return 0,0,()
        best = (cost(s),0,(s,))
        U = s^(s&-s)
        t = U
        while t:
            t = (t-1)&U
            C = t|(s&-s)
            R = s^C
            d = sum(z[s]-z[C]-z[R] for z in f)
            if d<=b:
                x,y,B = solve(R,b-d)
                best = min(best,(cost(C)+x,d+y,(C,*B)))
        return best

    return solve(full,budget)


def menus(A,B,Q):
    M = []
    for C in Q:
        L = sorted(C.values(),key=len,reverse=True)
        for k in range(1,len(L)+1):
            if k>sum(max(sum(bool(T&S) for S in L[:k]) for T in R.values())
                     for R in (A,B)):
                break
        M.append(L[:k])
    U = [set().union(*L) for L in M]
    E = tuple(tuple(sum(1<<j for j,S in enumerate(U) if T&S)
                    for T in R.values()) for R in (A,B))
    return tuple(map(len,M)),E,M


def row(p,F,D):
    budget = Counter()
    A = {None:set()}
    for i,z in enumerate(F):
        s,c,d = z
        budget[d] += D[z].get(p,0)
        A.setdefault(s%p,set()).add(i)
    return {r:S for r,S in A.items()
            if all(v<=budget[d] for d,v in Counter(F[i][2] for i in S).items())}


def score(A,B,a,b,Q):
    S = A[a]|B[b]
    return len(S)+sum(max(len(T-S) for T in L) for L in Q)


def verify():
    xs,ys = powers(3,H),powers(5,H)
    all_z = sorted((a+b,c,d) for (c,a),(d,b) in product(enumerate(xs),enumerate(ys))
                   if a+b<=H)
    assert H<N and all_z[-1]==(H,12,1) and all(p%4==3 for p in VISIBLE)
    L = [z for z in all_z if z[0]<H]
    assert len(L)==108 and len({z[0] for z in L})==107
    assert len({(c%2,d%18) for _,c,d in L})==18
    D = {z:factor(N-z[0]) for z in L}
    assert all(prod(p**e for p,e in D[z].items())==N-z[0] for z in L)
    S = [z for z in L if ((N-z[0])>>D[z].get(2,0))%4==1]
    assert len(S)==54

    def odd(z,p):
        return D[z].get(p,0)%2==1

    F = [z for z in S if not any(odd(z,p) for p in VISIBLE if p not in PANEL)]
    assert len(F)==31
    A,B,*Q = [row(p,F,D) for p in PANEL]
    assert not (set().union(*Q[0].values()) & set().union(*Q[1].values()))
    for p,R in zip(PANEL,(A,B,*Q)):
        assert R.get(N%p,set())=={i for i,z in enumerate(F) if (N-z[0])%p==0}
    rank,E,M = menus(A,B,Q)
    assert rank==(4,3) and plan(rank,E,0)==(12,0,(3,))
    assert plan(rank,E,1)==(0,1,(1,2))
    T = {(a,b):score(A,B,a,b,M) for a,b in product(A,B)}
    assert T=={(a,b):score(A,B,a,b,[C.values() for C in Q])
               for a,b in product(A,B)}
    ca,cb = (dict(zip(R,U)) for R,U in zip((A,B),E))
    assert [a for a in A if ca[a]==3]==[10] and 3 not in cb.values()
    assert {ca[a] for a in A if ca[a]!=3}=={0}
    peak = sum(max(map(len,U)) for U in M)
    cross = { (a,b):T[a,None]+T[None,b]-peak-len(A[a]&B[b])
              for a,b in product(A,B) if a!=10 }
    assert all(T[k]==v for k,v in cross.items()) and max(cross.values())==8
    assert max(T[10,b] for b in B)==max(T.values())==10
    hard = {i for i,z in enumerate(F) if any(odd(z,p) for p in PANEL)}
    assert len(hard)==10
    z = (82,4,0)
    assert D[z][7]==4 and D[z][43]==1
    misses = [z for i,z in enumerate(F) if i not in hard]
    assert len(misses)==21
    holes = [z for z in misses if not odd(z,3)]
    assert holes==[(15628,1,6),(78206,4,7)]
    assert odd(holes[0],59) and odd(holes[1],383)
    three = ((4,1,0),*holes)
    candidates = [{p for p,e in D[z].items() if p%4==3 and e%2}
                  for z in three]
    assert all(z in misses for z in three)
    assert candidates==[{3,22943},{59,139},{383,5231}]
    assert D[three[0]][3]==3

    a,b = 1340,3712
    assert a*a+b*b==N-H
    assert all(direct_norm(N-z[0]) is None for z in L)
    r = N-3**13-5**10
    assert r==651**2+2079**2 and factor(r)[7]==2

    power2 = max(D[z].get(2,0)+2 for z in L if z not in S)
    power3 = max(D[z][3]+1 for z in S if odd(z,3))
    assert (power2,power3)==(11,4)
    Z = [z for z in S if not odd(z,3)]
    assert len(Z)==13
    masks = {}
    for i,z in enumerate(Z):
        for p,e in D[z].items():
            if p%4==3 and e%2:
                assert e==1
                masks[p] = masks.get(p,0)|(1<<i)

    @cache
    def lock(f,k):
        if not f:
            return 1,()
        opts = []
        b = f&-f
        for p,M in masks.items():
            c = int(p not in VISIBLE)
            if c<=k and M&b:
                result = lock(f&~M,k-c)
                if result is not None:
                    value,ps = result
                    opts.append((p*p*value,tuple(sorted((p,*ps)))))
        return min(opts,default=None)

    full = (1<<len(Z))-1
    assert lock(full,1) is None
    print('minimum shift',H,'labels excluded',len(L),'coordinates',(a,b))
    print('cover: 2-adic 54, other visible 23, planned 10, omitted 19+1+1')
    print('planner profiles 12 -> 0, one fixed label, exact cap 10')
    for k,expected in (
        (2,(7,11,31,43,59,79,239,251,283,379,383)),
        (len(Z),(7,11,31,43,59,79,83,239,251,283,383)),
    ):
        m,ps = lock(full,k)
        U = 2**power2*3**power3*m
        assert ps==expected and m==prod(p*p for p in ps)
        for z in L:
            if z not in S:
                assert U%2**(D[z].get(2,0)+2)==0
            elif odd(z,3):
                assert U%3**(D[z][3]+1)==0
            else:
                assert any(D[z].get(p,0)==1 and U%(p*p)==0 for p in ps)
        assert (H+(a+U)**2+b*b-N)%U==0
        print('lock',U,'additional',ps)
    return L,S,D,F,(A,B,Q),VISIBLE


if __name__=='__main__':
    verify()

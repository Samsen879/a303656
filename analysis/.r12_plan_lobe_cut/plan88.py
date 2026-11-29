from collections import Counter
from functools import cache
from itertools import combinations, product
from math import isqrt, prod


def tables(rank, edges):
    k = len(rank)
    end = 1 << k
    assert all(r>=1 for r in rank)
    f = [[0]*end for _ in range(2)]
    for side, row in enumerate(edges):
        for e in row:
            assert 0<=e<end
            if e:
                f[side][e] += 1
        for j in range(k):
            bit = 1 << j
            for s in range(end):
                if s & bit:
                    f[side][s] += f[side][s^bit]
    count = [a+b for a,b in zip(*f)]
    cost, size = [0]*end, [1]*end
    for s in range(1,end):
        bit = s & -s
        size[s] = size[s^bit]*rank[bit.bit_length()-1]
        if f[0][s] and f[1][s]:
            cost[s] = size[s]
    return end-1,count,cost


def optimize(rank, edges, budget):
    full,f,g = tables(rank,edges)
    assert budget>=0

    @cache
    def solve(s,b):
        if not s:
            return 0,0,0
        bit = s & -s
        free = s^bit
        t = free
        best = (g[s],0,s)
        while t:
            t = (t-1)&free
            C = t|bit
            R = s^C
            cut = f[s]-f[C]-f[R]
            if cut<=b:
                c,u,_ = solve(R,b-cut)
                best = min(best,(g[C]+c,cut+u,C))
        return best

    cost,used,_ = solve(full,budget)
    s,b,P = full,budget,[]
    while s:
        C = solve(s,b)[2]
        b -= f[s]-f[C]-f[s^C]
        s ^= C
        P.append(C)
    return cost,used,tuple(P)


def evaluate(rank, edges, P):
    have = [[any(e and e & ~C == 0 for e in R) for C in P] for R in edges]
    cost = sum(prod(r for j,r in enumerate(rank) if C>>j&1)
               for C,a,b in zip(P,*have) if a and b)
    cut = sum(e!=0 and not any(e & ~C == 0 for C in P) for R in edges for e in R)
    return cost,cut


def partitions(k):
    if not k:
        yield ()
        return
    b = 1 << (k-1)
    for P in partitions(k-1):
        yield (*P,b)
        for j,C in enumerate(P):
            yield (*P[:j],C|b,*P[j+1:])


def by_deletion(rank, edges, budget):
    full = (1<<len(rank))-1
    if not full:
        return 0,0,()
    small = sum(1<<j for j,r in enumerate(rank) if r==1)
    weight = Counter(e for R in edges for e in R if e.bit_count()>1)
    assert all(not (e & small) for R in edges for e in R)
    eligible = [e for e,m in weight.items() if m<=budget]
    best = None
    for n in range(min(budget,len(eligible))+1):
        for drop in combinations(eligible,n):
            if sum(weight[e] for e in drop)>budget:
                continue
            P = [1<<j for j in range(len(rank))]
            for e in weight.keys()-set(drop):
                hit = [C for C in P if e&C]
                P = [C for C in P if not e&C]+[sum(hit)]
            P = tuple(sorted(P,key=lambda C:C&-C))
            score = (*evaluate(rank,edges,P),P)
            assert score[1]<=budget and sum(P)==full
            best = score if best is None else min(best,score)
    return best


def greedy(rank, edges, budget):
    P = ((1<<len(rank))-1,)
    while True:
        old = evaluate(rank,edges,P)[0]
        best = (old,evaluate(rank,edges,P)[1],P)
        for i,C in enumerate(P):
            t = (C-1)&C
            while t:
                if t & (C & -C):
                    Z = (*P[:i],t,C^t,*P[i+1:])
                    a,b = evaluate(rank,edges,Z)
                    if b<=budget:
                        best = min(best,(a,b,Z))
                t = (t-1)&C
        if best[0]==old:
            return best
        P = best[2]


def extract(A, B, Q, w):
    # Literal R86 prefix rule, using sets independently of R87's incidence table.
    sides = A,B
    positive = {i for i,t in enumerate(w) if t>0}
    W = lambda S:sum(w[i] for i in S)
    menu = []
    for C in Q:
        T = sorted(C.values(),key=W,reverse=True)
        for k in range(1,len(T)+1):
            M = [S & positive for S in T[:k]]
            if k>sum(max(sum(bool(S & U) for U in M) for S in P.values())
                     for P in sides):
                break
        menu.append(T[:k])
    support = [set().union(*T)&positive for T in menu]
    edges = tuple(tuple(sum(1<<j for j,U in enumerate(support) if S&U)
                        for S in P.values()) for P in sides)
    return tuple(map(len,menu)),edges,menu


def literal(A,B,Q,w):
    W = lambda S:sum(w[i] for i in S)
    return {(a,b): W(U|V)+sum(max(W(S-(U|V)) for S in C.values()) for C in Q)
            for a,U in A.items() for b,V in B.items()}


def path():
    readers = ((83,167),(103,619),(19,2851),(23,47),
               (31,683),(43,431),(47,1223),(59,3187))
    guards = (7,19,11,151,163,31,271,251,2251,131,491,25,841)
    N0 = 55511151231259980715144679934730566837
    step = 4114860750

    def prime(p):
        return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

    def crt(R,M):
        P = prod(M)
        return sum(r*(P//m)*pow(P//m,-1,m) for r,m in zip(R,M,strict=True))%P

    def label(x,m):
        return (3*pow(9,x,m)+pow(5,18,m))%m

    for l,p in readers:
        assert prime(l) and prime(p) and p%4==3 and step%l
        assert pow(9,l,p)==1 and 9%p!=1
    assert step%9==0 and all(pow(9,step,g)==1 for g in guards)
    order, P = zip(*readers)
    xs = []
    for i in range(36):
        j,t = divmod(i,6)
        a = i-3 if j and t==0 else i+1
        z = crt((a,i+1,*(t//2+1 if u==j else 0 for u in range(6))),order)
        xs.append(14+step*z)
    assert len(set(xs))==36
    mods = (*guards,*(p*p for p in P))
    rs = [N0%g for g in guards]
    k = (2,1,2,2,2,2,2,2)
    for p,i in zip(P,(2,0,0,6,12,18,24,30),strict=True):
        r = label(xs[i],p)
        bad = {label(x,p*p) for x in xs}
        rs.append(next(r+p*a for a in range(p) if r+p*a not in bad))
    M = prod(mods)
    X = max(xs)
    d = 1+(crt(rs,mods)-label(X,M)-1)%M
    # Actual target is 3**(1+2*X)+5**18+d.
    assert 1<=d<=M and [(label(X,m)+d)%m for m in mods]==rs
    assert (N0%133,N0%25,N0%841)==(130,12,592)
    assert all(x%9==5 and all(label(x,g)!=N0%g for g in guards) for x in xs)
    rows = []
    for p,r,b in zip(P,rs[len(guards):],k,strict=True):
        occupied = {}
        for i,x in enumerate(xs):
            occupied.setdefault(label(x,p),set()).add(i)
        assert len(occupied[r%p])==b and all(label(x,p*p)!=r for x in xs)
        rows.append({None:set(),**{a:S for a,S in occupied.items() if len(S)<=b}})
    A,B,*Q = rows
    w = (8,1,8,1,4,4)*6
    rank,edges,menu = extract(A,B,Q,w)
    assert rank==(3,)*6 and sorted(e for e in edges[0] if e.bit_count()>1)==[3,6,12,24,48]
    assert all(e.bit_count()<=1 for e in edges[1])
    assert all(1<<j in R for R in edges for j in range(6))
    assert all(len(S)==2 for T in menu for S in T)
    L = literal(A,B,Q,w)
    assert L==literal(A,B,[dict(enumerate(T)) for T in menu],w)
    assert max(L.values())==78
    results = [optimize(rank,edges,b) for b in range(6)]
    assert [r[0] for r in results]==[729,54,27,24,21,18]
    for b,R in enumerate(results):
        brute = min(evaluate(rank,edges,T) for T in partitions(6)
                    if evaluate(rank,edges,T)[1]<=b)
        assert R[:2]==brute==by_deletion(rank,edges,b)[:2]
    assert results[2]==(27,2,(3,12,48))
    bad = greedy(rank,edges,2)
    assert bad[:2]==(39,2)
    print('literal path',results[2],'greedy',bad,'cap',78)
    return A,B,Q,w


if __name__=='__main__':
    path()
